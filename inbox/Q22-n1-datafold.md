# Q22: one descent over Data instead of accessors (refuted within the range measured)

Nothing beat 12,856. 224 generated designs (`candidates/n1-datafold/gen.py`), a let-order sweep (`order.py`) and 8 by hand (`hand.py`).
"Quick" is `n1-tools/check.py` without `--full`. No `--full`, judge or `ar measure` run was made: nothing was cheap enough.

## Depth of every access
| place | path | must refuse odd shapes |
|---|---|---|
| own reference | f0 purpose | no (ledger built) |
| datum, poster, deadline | f0 f1 purpose, then f0 / f1 | locker controls the shape |
| input key / its output | f0 / f1 of an input | no |
| credential, twice | f0 f0 of an output (f0 f0 f1 of an input) | no |
| output address / value | f0 / f1 of an output | no |
| range start | f0 f0 f0 range | yes: an infinite bound must fail |
| winner's hash | f0 f0 address; exact form f0 address against Constr 0 [poster] | winner is chosen by the poster |

Only 5 accessor calls are repeats on a longer path (two credentials 1 each, hash 1, range 2): 80 bits, the most any free descent
could save. A shared double step costs 56 bits with its let and saves 64. A leaf or counter recursion costs over 150.

## Variants
| variant | kind | award | bits | steps | quick |
|---|---|---|---|---|---|
| record | hash | 12,856 | 1719 | 352 | 0 |
| double step shared by 4 places (`order-hash-g-lov0`) | hash | 12,874 | 1711 | 361 | 0 |
| `ada` takes the output (`order-hash-plain-lov1`) | hash | 12,889 | 1710 | 364 | 0 |
| both (`order-hash-g-lov1`), fewest bits | hash | 12,908 | 1702 | 372 | 0 |
| equality with the double step inside (`hash-E`) | hash | 12,985 | 1718 | 371 | 0 |
| one "must differ" test for lock and winner (`neq`) | hash | 13,166 | 1755 | 365 | 0 |
| both accessors from one generator (`pick`) | hash | 13,252 | 1754 | 378 | 0 |
| no f1, tail helper plus headList (`hash-S`) | hash | 13,329 | 1790 | 364 | 0 |
| find opens the searched value itself (`uniform-v`) | hash | 13,373 | 1759 | 388 | 0 |
| counter descent (`counter`) | hash | 14,904 | 1987 | 428 | not run |
| leftmost leaf with chooseData (`leaf-*`) | hash | not priced | 1869-1901 | - | not run |
| credential level, `ada` takes the output (`order-exact-plain-lov1`) | exact | **13,166** | 1758 | 364 | 0 |
| credential level as in `exact-red` | exact | 13,177 | 1771 | 352 | 0 |
| script winner replaced by `red` after dropList (`exact-drop`) | exact | 13,215 | 1783 | 352 | 0 |
| UNSAFE: search returns the element everywhere (`UNSAFE-hash-fff`) | hash | 13,064 | 1718 | 378 | 9 |

The leaf forms could not be run: `lab/uplc.py` has no chooseData, so they have a size only.

## Why it loses
- Sharing a path saves 8 bits (44 lovelace) and adds 9 steps (62). The accessors are already cheap to call: 16 bits.
- f1 costs 83 bits once; taking a second field without it costs 19 more bits at each of 6 places.
- Uniform depth by returning the element removes `(case c [f1 h] v)`, 47 bits, but adds three 16-bit steps and loses the
  exactly-one-field check on the redeemer. That accepts an award with an extra field, which the real contract refuses.
- When the search returns the output, `datum` is no longer a safe "underpaid" marker (by reasoning, not tested): a poster could name
  the datum as winner. `red` is safe. Neighbours' files of that shape (`r2-internals/noflag.src`, `r2-recur/return-h.src`) use `datum`.
- Exactness costs about 50 bits: `constrData`, `mkCons` and nil, less one f0. Uniform depth did not make it cheaper; the 11 lovelace
  gained over `exact-red` come from `ada` taking the output.

## Open
- The -8 and -9 bit rewrites are independent and safe on the quick test. They pay only if they cross a byte edge that a different
  design leaves near.
