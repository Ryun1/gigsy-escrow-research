# x15, part 2: the award's ending E, the shared ending S and the refund's result R, searched together

For W26's whole-map form (inbox/Q112-w26.md), which lacks a proof that the redeemer's leftover fields (`extra`) are empty.
**Answer: nothing within budget. The least proof of `extra` is +26 bits on snap5 and +27 on c10, both already known. No joint proof of tag and `extra` up to +29.** Bits are over E = `#tailList` (15), S = `case X error unit` (21), R = a variable (12), 48 in all.

| Question | Budget asked | Searched to | Answers |
|---|---|---|---|
| c10, `extra` waiting | +14 | +21 | none |
| c10, `extra` named (binder 4 bits included) | +14 | +27 | least +27: `case extra error #tailList` |
| snap5, waiting / named | +11 | +21 / +27 | none / the same +27 |
| snap5, a gate round the award: `G[case fields (\ w (case BAD E))]` | +11 | +26 | least +26: `case .. error #tailList` with E = `#nullList` |
| Map waiting as Data, c10 / snap5 (15 bits more to spend) | +14 / +11 | the same | none |
| c10 without its tag proof, E proves tag = 0 and `extra` = [] | +29 | +29 | none; least known in this form is +45, by hand |

## Method (`candidates/x15/step2.py`, `gate.py`, terms from `triple.py`)
1. All shared endings S to 35 bits (793,784 terms with one hole) come down to 48 behaviours on 90 or so sample values. With R (all terms to 36 bits) only 4 fit +10 and 11 or 12 fit the wider budgets. The least S + R is 33 bits, two ways: today's, and S = nothing with R = `case tag error unit`.
2. E: every term, run on 80 combinations of extra fields, map and range (480 with the tags). It must never give the same value for a good and a bad award, whatever S is. The survivors are run against every S and R that fit.
3. 0 to 3 spare [] behind the map in every run.
**Controls:** the +27 and +26 answers are W26's and W27's, and the search finds both, with nothing below them. In the joint and unopened-map runs the least known answers (+45 and +62) are beyond the budget. I only checked that the test accepts both and refuses the +27 one when the tag is open.

## Where it stops being exhaustive
- E: 36 bits waiting and 38 + 4 named (44 and 40 + 4 in the joint and unopened-map runs). Variables: fields, tag, w, range, more, cr, and `extra` when named. Not dl, poster, own or txr.
- S over 35 bits (only with an E of 11 to 29 bits, by budget), R over 36. S is sorted by sample values, so one that differs only on an unusual partial function could be missed.
- The joint, unopened-map and +26 gate runs leave out builtins that take only bytes, text or tokens. The unopened map puts `#unMapData` right at S's hole, or on a variable inside E, or anywhere as an ordinary builtin.
- Constants: unit, booleans, 0, 1, 2, 6. `case` with one or two branches, `constr` 0 or 1 with at most one field.
- Only code in these three places. A proof inside the payment, the signer search or `red`'s opening is W27's ground (inbox/Q113), by hand.

## A fault found on the way
The kit's step counter was never reset between runs in my first scripts, so after 60,000 steps any term with an application was called failing. Fixed, with a limit of 1,000 steps a run. Part 1 (inbox/x15-endings.md) was rerun at all its limits: the same answers.

Commands and controls: inbox/r2-handover-92df5d.md. The next question (the redeemer's opening, the payment, the key check) was started but has no results.
