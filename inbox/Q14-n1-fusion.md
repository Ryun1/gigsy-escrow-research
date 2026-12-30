# Q14 (n1-fusion): one final comparison for self-award and too-early

Verdict: refuted, for the hash-only form and for the exact form. The fusion saves 24 bits but leaves one hole, and the cheapest
closing found costs the same 24 bits. The tie is at 12,856 (hash-only). In the exact form one `f0` less is shared.
Prices are from `candidates/n1-tools/check.py`. "diffs" are quick-test differences out of 2,896. Files are in `candidates/n1-fusion/`,
written by `gen.py` to `gen4.py`.

## Shape
`(case [(case tag #equalsData R) [f0 [f0 SEL]] SIG] unit)`, R = `(\ x _ [LE [unI [f0 x]] [unI [f1 datum]]])`,
SEL = `(case fields (case OUTPUTS [find K]) range)`, with find's arguments as `k raw _ v c`.
Hole: redeemer `Constr 0 []` gives equalsData(range piece, key) = false, which is accepted. That skips the deadline and the payment.

## Hash-only variants (record 12,856 / 1719 bits)
| file | award | bits | diffs | note |
|---|---|---|---|---|
| UNSAFE-a2-hole | 12,724 | 1695 | 11 | the fusion with the hole open |
| a3-error | 12,856 | 1719 | 0 | hole closed by `(case tag error range)`; --full clean |
| c1-lead-safe | 12,914 | 1727 | 0 | tag picks list or unit, then fields |
| h1-op-needs-field | 12,928 | 1727 | 0 | tag 0's operator needs a field |
| g1-equal-fallback | 12,989 | 1743 | 0 | fallback `[f1 purpose]`: both sides equal; refund rebuilds its chain |
| d2-bytes | 13,117 | 1767 | 0 | closed by type: equalsByteString on unBData |
| e1-signer-arg | 13,141 | 1767 | 0 | operators take the unfinished signer search; refund ends it with c = fields |
| UNSAFE-f1-op-by-fields | 12,928 | 1727 | 24 | operator by fields, data by tag: hole moves to Refund with a field |
| UNSAFE-b5-h-red-hole | 12,770 | 1680 | 15 | search returns the whole element, hole open |
| UNSAFE-b4-h-red | 12,902 | 1704 | 9 | same, hole closed, but an award with an extra field passes |
| b7-h-check-in-return | 13,075 | 1735 | 0 | b4 with the field check restored (+31 bits) |

UNSAFE-b6, -c2, -d1 and -x1 also return the whole element and have the same 9 extra-field differences.
UNSAFE-b3: with whole elements returned, `datum` is an unsafe "underpaid" marker (21 diffs); `red` removes that one.

## Why it cannot win in this shape
- Sharing two `f0` saves 32 bits. The operator case costs 19, `\ x _` 8, `x` 12, and dropping the second tag case pays part of that back: -24.
- Award/refund and field count are two independent facts. The record learns both from one tag case and one fields case, because every
  mismatch is a type error. Here equalsData accepts any Data, so (tag 0, no field) needs its own test: `(case tag error _)` is 23 bits.
- Whole element returned: the third `f0` is shared (-15 bits, +90 lovelace of run time), but the return's `case c` was also the
  "no extra award field" check.
- One builtin for both tests: not found. Award needs "not equal", refund needs an order on integers.

## Exact variants (best known 13,166 / 1758 bits, `candidates/n1-object/v12-exact-lov-first.src`)
| file | award | bits | diffs | note |
|---|---|---|---|---|
| y1-exact-taghead | 13,197 | 1766 | 0 | v12 with a tag-sensitive head instead of the rebuilt credential |
| y3-exact-fused-taghead | 13,197 | 1766 | 0 | y1 plus the closed fusion: the same price |
| y2-exact-fused-wrap | 13,254 | 1774 | 0 | v12 plus the closed fusion; only one `f0` shared, +16 bits |
| x2-exact | 13,265 | 1791 | 0 | y2 without the shared lovelace reader |
| y5-exact-droplist | 13,357 | 1790 | 0 | script winner takes the empty branch of dropList |
| UNSAFE-y4-exact-tagged-f0 | 13,673 | 1828 | 384 | broken: every `f0` tag-sensitive, refuses good refunds |

New trick (y1): `(case [#unConstrData cred] (\ t (case t #headList #listData)))` gives the key for a key winner and a List for a script
winner, so it never equals the poster's key. No `zero`, no `nil`, no rebuilt credential. Against `[#constrData zero [#mkCons SIG nil]]`
it is +8 bits and -13 lovelace of run time, so +31 here. It would win where `zero` or `nil` is not in scope.

## Not done
`--full` was run only on a3. The exact files have the quick test only. No sweep of let orders around y1 or y3.
