/cheaper time-lock in Rust
5859010100323001229357440033003300330032222299375400f2357b090072601060104445266e20dd6c9baa00492ba11bad3574201132937586ae8400a600200222293375e00401990019801801a930114c9baa001abd840081

Zero-dep Rust -> PV11 UPLC/Flat compiler. Uses `op_dl_raw` fused projections across `ctx -> info -> opt -> datum` and `c_drop(7, tx) -> vr -> lb`, `c_hd(lbt)` to require `Finite(start)`, 1-branch `case (start < opens)` for `>=`, and `has_unit` on `extra_signatories`. Official local judge: **5,182 lovelace** (91 B, 14,410 mem, 4,797,641 cpu, 20,002/20,002).

<details>
<summary>Rust source</summary>

```rust
// Compiled with our custom zero-dependency Rust -> Plutus V3 (PV11) UPLC/Flat compiler (uplc.rs + cardano.rs).
// Key PV11 primitives used:
// - c_dl_raw(x) = case (unConstrData x) [force dropList] (0 on Constr 0; drops field 0 on SpendingScript, rejects Mint/Reward/Cert/Vote/Prop)
// - op_dl_raw() = \k x. case (c_dl_raw x) [k]
// - op_case_def() = \k x. case (unConstrData x) [\_ fs. case fs [k]]
// - c_drop(n, x) = case (unConstrData x) [\_ . force dropList n]
// - c_hd(x) = case (unConstrData x) [\_ . force headList]
// - c_tl(x) = case (unConstrData x) [\_ . force tailList]
// - snd_elem(xs) = case xs [\_ . force headList]
// - assert_len1(xs, ok) = case (force tailList xs) [error, ok]

fn has_unit(list_expr: T, target: T) -> T {
    app(
        lam("s", case(list_expr, vec![app(var("s"), var("s"))])),
        lams(
            &["s", "h", "t"],
            case(
                eq_data(var("h"), target),
                vec![case(var("t"), vec![app(var("s"), var("s"))]), unit()],
            ),
        ),
    )
}

fn c3_crown() -> T {
    let_in(
        "op",
        op_dl_raw(),
        app(
            var("op"),
            lams(
                &["tx", "ct"],
                case(
                    app(tl(), var("ct")),
                    vec![app(
                        var("op"),
                        app(
                            var("op"),
                            app(
                                var("op"),
                                lams(
                                    &["ow", "dt", "_a", "_b", "_c"],
                                    case(
                                        c_drop(7, var("tx")),
                                        vec![app(
                                            var("op"),
                                            app(
                                                var("op"),
                                                lams(
                                                    &["lbt", "_li", "_ub", "tx8"],
                                                    assert_ge(
                                                        uni(c_hd(var("lbt"))),
                                                        uni(app(hd(), var("dt"))),
                                                        has_unit(
                                                            unl(app(hd(), var("tx8"))),
                                                            var("ow"),
                                                        ),
                                                    ),
                                                ),
                                            ),
                                        )],
                                    ),
                                ),
                            ),
                        ),
                    )],
                ),
            ),
        ),
    )
}
```

</details>
