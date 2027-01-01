/cheaper 3 in Rust
585a01010032299375400357b0914c980249802000c801557b0914c9baa00491abd848039229337106eb64c020c020dd5001495d08dd69aba1003c9bac3574200332300100122293375e00400f90019801801a930046eaa40064ae85

The signer loop shares a single tail binding. The V3 context projections require a spending datum with both owner and opening time, a finite lower bound at or after opening, and the owner signature. I also checked certificate and proposal contexts. Local judge result was 5,105 lovelace. Built with Codex, drawing on ramosn’s SPARK and Ryun1’s UPLC entries in this thread.

<details><summary>Rust source</summary>

Use Rust edition 2024 with `uplc = "=1.1.24"` in Cargo dependencies. Save as `examples/time-lock.rs` and run `cargo run --quiet --example time-lock`.

```rust
// Rust + uplc 1.1.24. Run cargo run --example time-lock.
// Projection and signer traversal inspired by ramosn and Ryun1 on Ennyw/Gigsy#78.
// Protocol 11 passes pair members and list head/tail directly to branch 0.
// A missing list branch rejects an absent datum or an infinite lower bound.
use std::error::Error;
use uplc::{
    ast::{Name, Program, Term},
    builtins::DefaultFunction,
    optimize::interner::CodeGenInterner,
};
type Expr = Term<Name>;

fn v(name: &str) -> Expr {
    Expr::var(name)
}
fn split(value: Expr, first: &str, rest: &str, body: Expr) -> Expr {
    value.case(vec![body.lambda(rest).lambda(first)])
}
fn unpack(value: Expr) -> Expr {
    Expr::unconstr_data().apply(value)
}
fn head(name: &str) -> Expr {
    Expr::head_list().apply(v(name))
}
fn drop_list() -> Expr {
    Expr::Builtin(DefaultFunction::DropList).force()
}

// Search the entire signer set, succeeding on the first match.
// Self-application keeps recursion under the mismatch branch.
fn owner_signed() -> Expr {
    let again = v("self").apply(v("self"));
    let step = Expr::equals_data()
        .apply(v("signer"))
        .apply(v("owner"))
        .case(vec![v("tail").case(vec![again]), Expr::unit()])
        .lambda("tail")
        .lambda("signer")
        .lambda("self");
    let loop_fn = v("f").apply(v("f")).lambda("f").apply(step);
    Expr::unlist_data()
        .apply(head("after_range"))
        .case(vec![loop_fn])
}

fn time_lock() -> Expr {
    // 'descend' follows the first field of a constructor pair or the second
    // item of a list and returns the unpacked child.
    let descend = unpack(v("parent").case(vec![Expr::head_list().lambda("_")])).lambda("parent");
    let lower = v("descend").apply(unpack(v("range")));
    let bound = v("descend").apply(lower);
    let start = Expr::un_i_data().apply(bound.case(vec![Expr::head_list().lambda("_")]));
    let opens = Expr::un_i_data().apply(head("opening"));
    let on_time = Expr::less_than_integer()
        .apply(start)
        .apply(opens)
        .case(vec![owner_signed()]);
    let from_range =
        unpack(v("tx")).case(vec![drop_list().apply(Expr::integer(7.into())).lambda("_")]);
    let check_time = split(from_range, "range", "after_range", on_time);

    // The spending guard is structural on ledger-created V3 ScriptInfo.
    // Mint, withdraw and vote lack a second field. A proposal begins with
    // a deposit integer, and a pool certificate begins with bytes, neither
    // of which unpacks as Later. All remaining certificates start with a
    // one-field credential, which cannot supply both owner and opening.
    // Spending without a datum also fails because None has no first field.
    let purpose = v("descend").apply(v("args"));
    let option = purpose.case(vec![v("descend").lambda("_purpose")]);
    let datum = v("descend").apply(option);
    let check = split(
        datum.case(vec![drop_list()]),
        "owner",
        "opening",
        check_time,
    );
    split(
        unpack(v("context")).case(vec![drop_list()]),
        "tx",
        "args",
        check,
    )
    .lambda("context")
    .lambda("descend")
    .apply(descend)
}

fn main() -> Result<(), Box<dyn Error>> {
    let mut program = Program {
        version: (1, 1, 0),
        term: time_lock(),
    };
    CodeGenInterner::new().program(&mut program);
    println!("{}", program.to_debruijn()?.to_hex()?);
    Ok(())
}
```
</details>
