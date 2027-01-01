/cheaper 4 in Rust
585c010100299375400357b09149bac937546ae864dd54800c95d0aaf6125742914800c88c8cc004c00492637586ae864dd5003c8d5ec24020232300100122900191949800804e64c00401e60026ae8401a9453004004802a00a375e0021

The second and third comparisons now share a success branch. The first matching signer passes the remaining signer set to a second search. Required signers are unique on the ledger, so each success counts a different key. Local judge result was 5,349 lovelace. Built with Codex, drawing on ramosn’s SPARK and Ryun1’s UPLC entries in this thread.

<details><summary>Rust source</summary>

Use Rust edition 2024 with `uplc = "=1.1.24"` in Cargo dependencies. Save as `examples/two-of-three.rs` and run `cargo run --quiet --example two-of-three`.

```rust
// Rust + uplc 1.1.24. Run cargo run --example two-of-three.
// Tail-passing majority inspired by ramosn and Ryun1 on Ennyw/Gigsy#78.
// Protocol 11 passes pair members and list head/tail directly to branch 0.
// A missing list branch rejects an absent datum or an insufficient signer set.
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

// Find a matching key and pass the unconsumed tail to the continuation.
// Cardano required signers form a set, so two matches are distinct.
fn seek() -> Expr {
    let retry = v("self").apply(v("self"));
    // Return the continuation immediately for A. For B and C, use a single
    // shared success branch and let the final equality supply the Boolean.
    let second_or_third = v("matches")
        .apply(v("b"))
        .case(vec![v("matches").apply(head("third")), Expr::bool(true)]);
    let second = second_or_third.case(vec![retry, v("hit")]);
    let first = v("matches").apply(v("a")).case(vec![second, v("hit")]);
    let step = first
        .lambda("matches")
        .apply(Expr::equals_data().apply(v("signer")))
        .lambda("signer");
    let walk = v("remaining")
        .case(vec![step])
        .lambda("remaining")
        .lambda("self");
    v("f").apply(v("f")).lambda("f").apply(walk).lambda("hit")
}

fn two_of_three() -> Expr {
    let tx_signers =
        unpack(v("tx")).case(vec![drop_list().apply(Expr::integer(8.into())).lambda("_")]);
    let signers = Expr::unlist_data().apply(Expr::head_list().apply(tx_signers));
    let after_first = v("seek").apply(Expr::unit().lambda("_"));
    let check = v("seek")
        .apply(after_first)
        .apply(signers)
        .lambda("seek")
        .apply(seek());
    let purpose = unpack(v("args").case(vec![Expr::head_list().lambda("_")]));
    // In the six V3 purposes only Spending (tag 1) has a constructor
    // at its tag index. Minting has bytes at 0, all other indices are
    // past the list end. Missing datum also fails the head projection.
    let option = Expr::head_list().apply(purpose.case(vec![drop_list()]));
    let keys = Expr::unlist_data().apply(unpack(option).case(vec![Expr::head_list().lambda("_")]));
    let with_keys = split(keys, "a", "others", split(v("others"), "b", "third", check));
    // The V3 context constructor tag is zero, so dropList keeps all fields.
    split(
        unpack(v("context")).case(vec![drop_list()]),
        "tx",
        "args",
        with_keys,
    )
    .lambda("context")
}

fn main() -> Result<(), Box<dyn Error>> {
    let mut program = Program {
        version: (1, 1, 0),
        term: two_of_three(),
    };
    CodeGenInterner::new().program(&mut program);
    println!("{}", program.to_debruijn()?.to_hex()?);
    Ok(())
}
```
</details>
