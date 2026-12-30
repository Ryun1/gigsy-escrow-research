# Q19: point-free rewrites (n1-pointfree) - refuted within the shapes measured

Idea: let `case` push arguments and eta-reduce, so values are consumed without a lambda (4 bits) and variables (12 bits a use).

Best EXACT: 13,163 (1773 bits, 224 bytes, 351 steps), `candidates/n1-pointfree/place-exact2.src`, quick 0 diffs of 2,896.
Best hash-only: none under the 12,856 base. `--full` was not run on anything (nothing at 12,856 or less); no `ar measure` rows.

## New piece: key or script told apart by the tag, 54 bits, no extra run time
`(case [#unConstrData CRED] (\ t (case t #headList #listData)))` against SIG. A key gives its hash, a script gives a list that never
equals a hash. The field list goes straight into a bare builtin. constrData/mkCons costs 50 bits but about 14 more run time.
At equal byte count (224) the tag case wins by 14; with the shared lovelace reader it is 1762 bits, 3 over the 222-byte limit.

## Parameter orders (`orders.py`: 120 orders of find x 6 of its step, call sites adjusted and eta-reduced, on three exact bases)
`k v c raw _` with `s h t` is the best on all three. Next best is +109 to +153 (v k c raw _). Reason: every call site is already
fully eta-reduced. v,c come from `case fields`, raw,_ from the list, h,t from `case t`; only k is free, and it must come first.
What blocks the other lambdas: the variable is used once but not last, or is a `case` subject, which always needs a name.

## Variants on the 217-byte base (hash-only, all quick 0 diffs of 2,896)
| file | award | bits | what |
|---|---|---|---|
| sq1 | 12,880 | 1711 | f0 of f0 as one helper; datum inlined. -12 bits before padding, +9 steps |
| eqs | 12,996 | 1735 | partial `[#equalsData [f0 [f0 x]]]` shared by both credential tests |
| pushkey | 13,054 | 1767 | target and flag pushed from the purpose's field list; -9 steps |
| jmode | 13,197 | 1732 | find returns the item; one strict mode function replaces both flag tests |
| op | 13,294 | 1754 | opener taking the consumer, `f0 = [op #headList]` |
| chk | 13,440 | 1755 | one credential test for one-lock and self-award |
| two1 | 14,013 | 1712 | two plain searches, no flag; -7 bits but +103 steps and more equalsData |

`gen.py`: sets of up to 3 shared accessor paths x headList let x lovelace helper x shared identity x 3 forms of the unwinding x 3 datum
forms x let order, for hash-only and both exact forms. Files over a bit limit were skipped. Best hash-only is the base itself.
`place.py`: every legal scope for each helper let, chosen by fewest bits. No byte gained.

## Why it does not win
A bit is worth 0.8 steps. Sharing a path saves 16 bits a use, costs 56 to define and about 3 steps a run-time use, so it ties.
The target needs 24 bits or 19 steps removed outright; no rewrite here removes a job, only renames.

## Safety note
With an exact self-award test the "underpaid" marker must be `red`, not `datum`: winner = the datum itself would match an underpaid
output and then pass the credential test (argued by hand; the generator uses `red`).

## Open
`place-exact2.src` needs 6 bits less for 223 bytes (about 13,119). `--full` still to run on it.
