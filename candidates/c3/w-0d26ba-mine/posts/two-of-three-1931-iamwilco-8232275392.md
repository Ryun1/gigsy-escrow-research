/cheaper two-of-three in Rust
58560101002937540032290019119191924d326eb0d5d0c9baa00491abd84804130010014c00400444465200b3001001111499baf005002c800cc00c00f200930060062008375926ea8d5d0c9baa900192ba155ec24ae841

Zero-dep Rust -> PV11 UPLC/Flat compiler. Uses an eta-reduced two-pass tail finder (`case (case sigs [o o]) [o o]`): pass 1 finds the first matching signer and returns the remaining tail; pass 2 must match a second distinct signer in that tail. Zero `Bool`/`Int`/`addInteger`/hit closures. Official local judge: **5,159 lovelace** (88 B, 13,232 mem, 7,247,473 cpu, 20,003/20,003).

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

fn c4_next_eta_fast() -> T {
    lam(
        "ctx",
        unpack_constr_fields(
            var("ctx"),
            "cfs",
            unpack_cons(
                var("cfs"),
                "tx",
                "ct",
                let_in(
                    "ks",
                    unl(c_hd(app(hd(), c_dl_raw(snd_elem(var("ct")))))),
                    app(
                        lam(
                            "o",
                            let_in(
                                "_done",
                                case(
                                    case(
                                        unl(app(hd(), c_drop(8, var("tx")))),
                                        vec![app(var("o"), var("o"))],
                                    ),
                                    vec![app(var("o"), var("o"))],
                                ),
                                unit(),
                            ),
                        ),
                        lams(
                            &["o", "s", "st"],
                            app(
                                lam("i", case(var("ks"), vec![app(var("i"), var("i"))])),
                                lams(
                                    &["i", "k", "kt"],
                                    case(
                                        eq_data(var("s"), var("k")),
                                        vec![
                                            case(
                                                var("kt"),
                                                vec![
                                                    app(var("i"), var("i")),
                                                    case(var("st"), vec![app(var("o"), var("o"))]),
                                                ],
                                            ),
                                            var("st"),
                                        ],
                                    ),
                                ),
                            ),
                        ),
                    ),
                ),
            ),
        ),
    )
}
```

</details>
