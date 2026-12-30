# Q21: smallest term per sub-job, by example-driven enumeration (n1-synth): refuted

Nothing at 12,727. No sub-term smaller than the ones in use was found. Best EXACT file of mine: `t-tag-datum.src`, 13,159 (1773 bits, exec 3303),
24 worse than `lead-b/zero-best.src` (13,135, 1767 bits, exec 3323) but 20 cheaper to run. It needs 6 bits less to become 13,115.

## Tool
`candidates/n1-synth/src/main.rs` (Rust, one core), jobs from `mk.py`. Bottom-up by exact bits, terms merged when equal on every example.
Grammar: variables, 36 builtins, unit/true/false/0/1/`$`/empty Value, `error`, application, `let` of any value, and `case` on pairs, lists,
booleans, unit and integers 0-3 with missing or `error` branches and 0-2 lambdas a branch. Not covered: a lambda passed as an argument,
a let-bound lambda, `constr`, constants above 1. "Minimal" means within this grammar, with the examples in `jobs/`.
`$` is really 19-26 bits; counted as 19 in the later runs, 27 in the earlier ones where stated.

## Minimal alone (bits; the search was complete to the size shown, which is the term's own size)
| Sub-job | Bits | Term |
|---|---|---|
| f0 body / f1 body | 52 / 71 | as in the record (f1 is not smaller with f0 in scope) |
| lovelace of an output, `ada` given / not given | 59 / 120 (`$` counted as 27) | as in the record |
| ADA cut from a value | 124 (97 over plain unValueData) | `[#unValueData [#mapData [#mkCons [#headList [#unMapData lv]] [#mkNilPairData unit]]]]` |
| ADA(out) >= ADA(lock), both raw values | none to 135 (138 with `$` counted as 27) | record form with a shared `ada` is about 177 |
| same credential / with its branch | 123 / 141 | as in the record |
| output test, `funded` given | 122 | as in the record; `[f0 (case .. datum o)]` ties |
| refund time | 137 | as in the record |
| key test, datum, outputs list, match branch | 59, 44, 37, 59 | as in the record |
| hash-only self-award | 91 | as in the record |
| exact self-award, key, `nil`, `zero`, datum and its fields in scope | 109 | `[#equalsData cred [#constrData zero [#mkCons key nil]]]` (hash-only 59, so +50) |
| ctx opened to its field list | 48 | `(case [#unConstrData ctx] #dropList)` |

Weighted by bits x 5.5 + run time, hash-only self-award, the lovelace reader and the outputs list keep the same terms.
Not settled: the glue of the search step (only to 92 of about 209), its
mismatch branch (to 97 of 131), and the binder chain. The binder beam ran out of time and did not even rediscover the record's chain.

## Two jobs in one equality (`[equalsData A B]`, meet in the middle, long tests given as variables)
- Payout + signer + exact self-award: every pair with A and B up to 101 bits each (reduced builtin set). One solution, today's (64 + 96).
- Signer + refund time: 76 bits, today's shape. Full builtin set, 100 a side.
- All of it with the award/refund dispatch: none with both sides up to 91 bits. Today's form has a side of about 124, so this is open.

## Tried in the full contract (EXACT, quick 0 of 2,896)
| File | Award | Bits | Exec | Idea |
|---|---|---|---|---|
| t-tag-datum | 13,159 | 1773 | 3303 | tag split, and `datum` as the underpaid marker |
| x-tagsplit-datum | 13,166 | 1771 | 3310 | `(case [#unConstrData C] (\ t (case t #headList #listData)))` against the bare key |
| x-both-mid | 13,174 | 1766 | 3362 | tag split and skip-tx |
| x-skiptx-mid | 13,187 | 1766 | 3375 | open ctx with `(\ _ #tailList)`, read tx as `[f0 ctx]`: 6 bits less, 6 steps more |
| t-ff-tagd-pre, t-ff-base-pre | 13,245, 13,221 | 1781, 1775 | 3345, 3365 | shared `[f0 [f0 x]]` |

`place.py` tries every position of the `ada` let. Tag split: a script winner becomes `List [hash]`, never equal to a key. It no longer needs
`nil` or the tx's 0, and makes `datum` a safe marker again: naming the datum as winner yields bytes, and unConstrData fails.
t-tag-datum also has 0 differences in redeem (147,200) and marker (567). Also 0 in grid (97,740) and
tokens.py (15,000). fuzz.py, ledger.py, vm.mjs and the official judge were not run.
WARNING: `candidates/n2-below/found/ZERO-13133--1767.src` is UNSAFE: its marker is `range`; marker.py shows 3 differences.

## Bound (exact base, 1767 bits, exec 3323)
- Pieces above that are minimal alone total 993 bits, header 24. The other 750 are glue: binders, fixpoint, calls, dispatch.
- 12,727 needs 408 lovelace: about 74 bits at equal run time, 10% of the glue. The bound does not exclude it; no term here supplies it.
- Counting only glue I see no way round (fixpoint 81, six lets 48, five openings 201; an estimate, not a proof) gives 1,347 bits, 171 bytes,
  about 10,850 exact at today's run time (about 10,650 hash-only). So 10,000 is out of reach for this architecture without also
  cutting run time by about 850, a quarter.
