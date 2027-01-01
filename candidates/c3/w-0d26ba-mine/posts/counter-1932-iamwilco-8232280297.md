/cheaper counter in Rust
588f01010032323002300222293574400330052229002980411149aba237566ae84cd5ec240200116c998050031bac0099148014c03488a4cc03c00cdd64806c95d0a4520052293375e0046ae8401ad9001980a111499b81375a0066eb403ed93301600a006b5260004646002002452003300422293375e00600d33005005001c00400a002600422937540032290018021

Zero-dep Rust -> PV11 UPLC/Flat compiler. Uses one shared `op_case`-eta-reduced finder for both `inputs` (by `own_ref`) and `outputs` (by `own_addr`), enforces singleton redeemers and unique continuing output, preserves exact value, unpacks `OutputDatum` via `op` (`NoDatum` has no field; `DatumHash` holds `BData` so `unIData` rejects it), and checks `next - count == 1` via PV11 `case` on `Integer`. Official local judge: **8,848 lovelace** (145 B, 28,718 mem, 11,240,632 cpu, 20,002/20,002).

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

fn assert_len1(xs: T, ok: T) -> T {
    case(app(tl(), xs), vec![err(), ok])
}

fn c7_op_o2(op_fn: fn() -> T, mode: u8, hoist_fa: bool) -> T {
    let find_def = match mode {
        0 => lams(
            &["tg", "raw"],
            apps(
                lam("s", apps(var("s"), &[var("s"), unl(var("raw"))])),
                &[lams(
                    &["s", "l"],
                    case(
                        var("l"),
                        vec![
                            app(
                                var("op"),
                                lams(
                                    &["x0", "x1", "xt"],
                                    case(
                                        eq_data(var("x0"), var("tg")),
                                        vec![
                                            apps(var("s"), &[var("s"), var("xt")]),
                                            constr(
                                                0,
                                                vec![
                                                    var("x1"),
                                                    delay(apps(var("s"), &[var("s"), var("xt")])),
                                                ],
                                            ),
                                        ],
                                    ),
                                ),
                            ),
                            constr(1, vec![]),
                        ],
                    ),
                )],
            ),
        ),
        _ => lam(
            "tg",
            apps(
                lam("s", app(var("s"), var("s"))),
                &[lams(
                    &["s", "l"],
                    case(
                        var("l"),
                        vec![
                            app(
                                var("op"),
                                lams(
                                    &["x0", "x1", "xt"],
                                    case(
                                        eq_data(var("x0"), var("tg")),
                                        vec![
                                            apps(var("s"), &[var("s"), var("xt")]),
                                            constr(0, vec![var("x1"), var("xt")]),
                                        ],
                                    ),
                                ),
                            ),
                            constr(1, vec![]),
                        ],
                    ),
                )],
            ),
        ),
    };

    let ins_arg = if mode == 0 { var("ins") } else { unl(var("ins")) };
    let outs_arg = if mode == 0 {
        snd_elem(var("tx1"))
    } else {
        unl(snd_elem(var("tx1")))
    };
    let rem_check = if mode == 0 {
        case(force(var("rem")), vec![err(), unit()])
    } else if hoist_fa {
        case(app(var("fa"), var("rem")), vec![err(), unit()])
    } else {
        case(apps(var("fd"), &[var("own_addr"), var("rem")]), vec![err(), unit()])
    };
    let od_check = case(
        var("o2"),
        vec![app(
            var("op"),
            lams(
                &["next_d", "_dt", "_ors"],
                case(
                    sub_int(uni(var("next_d")), uni(var("cnt"))),
                    vec![err(), rem_check],
                ),
            ),
        )],
    );
    let outs_body = {
        let first_call = if mode != 0 && hoist_fa {
            app(var("fa"), outs_arg)
        } else {
            apps(var("fd"), &[var("own_addr"), outs_arg])
        };
        let core = case(
            first_call,
            vec![lams(
                &["o1", "rem"],
                unpack_cons(
                    var("o1"),
                    "ov",
                    "o2",
                    assert_eq_data(var("ov"), app(hd(), var("ov_t")), od_check),
                ),
            )],
        );
        if mode != 0 && hoist_fa {
            let_in("fa", app(var("fd"), var("own_addr")), core)
        } else {
            core
        }
    };

    let_in(
        "op",
        op_fn(),
        let_in(
            "fd",
            find_def,
            app(
                var("op"),
                app(
                    var("op"),
                    lams(
                        &["ins", "tx1", "ct"],
                        case(
                            app(tl(), var("ct")),
                            vec![app(
                                var("op"),
                                lams(
                                    &["own_ref", "ol", "_it"],
                                    case(
                                        var("ol"),
                                        vec![app(
                                            var("op"),
                                            lams(
                                                &["cnt", "_ot", "_olt"],
                                                assert_len1(
                                                    unm(app(hd(), drop_n(8, var("tx1")))),
                                                    case(
                                                        apps(var("fd"), &[var("own_ref"), ins_arg]),
                                                        vec![lams(
                                                            &["ir", "_ir_rem"],
                                                            case(
                                                                var("ir"),
                                                                vec![app(
                                                                    var("op"),
                                                                    lams(
                                                                        &["own_addr", "ov_t", "_irt"],
                                                                        outs_body,
                                                                    ),
                                                                )],
                                                            ),
                                                        )],
                                                    ),
                                                ),
                                            ),
                                        )],
                                    ),
                                ),
                            )],
                        ),
                    ),
                ),
            ),
        ),
    )
}

fn c7_opo2_tail() -> T { c7_op_o2(op_case_def, 1, false) }
fn c7_opo2_tail_fa() -> T { c7_op_o2(op_case_def, 1, true) }
fn c7_opo2_delay() -> T { c7_op_o2(op_case_def, 0, false) }
fn c7_opo2_tail_sp() -> T { c7_op_o2(op_sp_def, 1, false) }
fn c7_opo2_tail_fa_sp() -> T { c7_op_o2(op_sp_def, 1, true) }
fn c7_opo2_delay_sp() -> T { c7_op_o2(op_sp_def, 0, false) }

/// 7z4: BREAKTHROUGH `counter` — `uf` unique-find combinator (`ok = False -> Constr 1 [x1]`)!
/// Both `inputs` (by `own_ref`) and `outputs` (by `own_addr`) have EXACTLY ONE match!
/// Eliminates `rem`, `rem_check`, 2nd `fd` call, `Constr 0` alloc, and both `unl`s at call sites!
fn c7_uf(op_fn: fn() -> T) -> T {
    let uf_def = lams(
        &["tg", "raw"],
        apps(
            lam("s", apps(var("s"), &[var("s"), boolean(false), unl(var("raw"))])),
            &[lams(
                &["s", "ok", "l"],
                case(
                    var("l"),
                    vec![
                        app(
                            var("op"),
                            lams(
                                &["x0", "x1", "xt"],
                                apps(
                                    var("s"),
                                    &[
                                        var("s"),
                                        case(
                                            eq_data(var("x0"), var("tg")),
                                            vec![
                                                var("ok"),
                                                case(var("ok"), vec![constr(1, vec![var("x1")])]),
                                            ],
                                        ),
                                        var("xt"),
                                    ],
                                ),
                            ),
                        ),
                        case(var("ok"), vec![err(), id_fn()]),
                    ],
                ),
            )],
        ),
    );

    let_in(
        "op",
        op_fn(),
        let_in(
            "uf",
            uf_def,
            app(
                var("op"),
                app(
                    var("op"),
                    lams(
                        &["ins", "tx1", "ct"],
                        case(
                            app(tl(), var("ct")),
                            vec![app(
                                var("op"),
                                lams(
                                    &["own_ref", "ol", "_it"],
                                    case(
                                        var("ol"),
                                        vec![app(
                                            var("op"),
                                            lams(
                                                &["cnt", "_ot", "_olt"],
                                                assert_len1(
                                                    unm(app(hd(), drop_n(8, var("tx1")))),
                                                    case(
                                                        apps(var("uf"), &[var("own_ref"), var("ins")]),
                                                        vec![app(
                                                            var("op"),
                                                            lams(
                                                                &["own_addr", "ov_t", "_irt"],
                                                                unpack_cons(
                                                                    apps(var("uf"), &[var("own_addr"), snd_elem(var("tx1"))]),
                                                                    "ov",
                                                                    "o2",
                                                                    assert_eq_data(
                                                                        var("ov"),
                                                                        app(hd(), var("ov_t")),
                                                                        case(
                                                                            var("o2"),
                                                                            vec![app(
                                                                                var("op"),
                                                                                lams(
                                                                                    &["next_d", "_dt", "_ors"],
                                                                                    case(
                                                                                        sub_int(uni(var("next_d")), uni(var("cnt"))),
                                                                                        vec![err(), unit()],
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
                                        )],
                                    ),
                                ),
                            )],
                        ),
                    ),
                ),
            ),
        ),
    )
}
```

</details>
