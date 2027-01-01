# owner, looking for something different in kind (f4d10f / owner-new, 30 December 2026)

**Nothing beats 3,349.59.** No exact program was found between 3,307 and 3,349 either. Prices are measured with `moves.sh --check` (every file here: 0 wrong of 10,002), budgets with `batch.py`; `t.sh NAME` runs both. keep.sh and any.sh were not run, since nothing was under the best. No machine search.

## The budget limit (`limit.py`, batch.py's own size model)
The organiser's pays 19,027 mem and 6,048,007 cpu a lock, plus 3,130 and 903,053 for each signer before the owner. A program with 3,307's start (6,401 mem, 2,901,111 cpu) may spend per such signer **at most 3,252 mem and 1,980,467 cpu**. The transaction that sets both: 48 locks, 104 other signers, 4,979 places.

| | mem a signer | cpu a signer |
|---|---|---|
| limit | 3,252 | 1,980,467 |
| 3,307 | 3,265 (13 over) | 2,029,674 (49,207 over) |
| 3,350 | 1,965 | 1,528,118 |

A dearer start hardly moves it (6 steps more: 3,246 and 1,979,542). A step is 100 mem and 16,000 cpu, so 3,307 needs 4 steps less per miss, or a step and a dear builtin. Three steps miss by 1,207 cpu. 3,350 has 12 steps a miss to spare, and nothing found turns those into bits.

What a program may be: 479 bits for 3,307's bytes. There, up to 6 steps more on the scored path still beats 3,349.59; the crown needs 0.51 less than 3,306.51. From 3,350 that is 6 bits less.

## Layouts
| File | Bits | Price | batch.py | Idea, and why it lost |
|---|---|---|---|---|
| `ref3307` | 478 | 3,306.51 | 472 mismatches | the known one |
| `ref3350` | 485 | 3,349.59 | none | the known best |
| `j-datum-in-self` | 485 | 3,349.59 | none | tie: the datum's option is opened in the argument that becomes the loop, `(case OPTL (\ d n s x r ..))` |
| `n-nil-eaten-by-hit` | 485 | 3,349.59 | none | tie: the leftover [] is eaten by the hit, `(\ n unit)`, not by a lambda at the opening |
| `m-tail-handed-on` | 487 | 3,370.36 | none | loop takes a list, the miss is only `[s s]`: 2 bits, 3 steps more |
| `h-named-headlist` | 489 | 3,394.51 | 1 mismatch | 3,307 with #headList named: 3 steps less a miss, 11 bits more |
| `f-info-fields-named` | 489 | 3,399.57 | none | names info's fields, not the option. See the note below |
| `p1` | 479 | 3,405.20 | 7,665 mismatches | one helper, `(\ l [#unConstrData (case l (\ _ #headList))])`, opens transaction, info and option. Fits the bytes, but about 14 steps more |
| `k-state-in-self` | 498 | 3,459.28 | none | key's list held in the loop's closure |
| `o1` | 483 | 3,475.02 | none | one opener `(\ k x (case (case [#unConstrData x] #dropList) k))` for context, info and option. **Key fully outside the loop** |
| `o2` | 482 | 3,545.84 | none | the same opener for the transaction too: 1 bit less, about 10 steps more |
| `v-fields-helper` | 495 | 3,542.43 | none | `(\ x (case [#unConstrData x] #dropList))` for all four |

Note: `p1` and `f-info-fields-named` have no purpose check by tag. They take info's second field, which certificates and proposals also have. I think a credential or a number is never equal to a signer's hash, but I didn't work through it, so don't use them without that.

**`o1` corrects an earlier claim**: "a key outside the loop costs 498 bits or more" is false. It can be done in 482. The trick: `[o [o K]]` hands K the key plus two leftover []s; giving info directly instead of through its list leaves one less, and `(case LIST [o [o K] INFO])` puts the list's cell after them. It still loses, by 18 steps.

## Ideas rejected on paper (not run)
- **Helpers in general**: binding is 3 steps, a use about 3 more. Six steps are allowed, so even two uses (9 steps) are too many, unless they also save a byte or two.
- **Comparing without unwrapping**: unwrapping the option costs 40 bits; wrapping a signer to match it (constrData, mkCons, an empty list) about 100. A credential does hold a key as `Constr 0 [key]`, but the owner needn't have one in the transaction.
- **Bytes instead of Data**: 1.09M cpu less a signer, but 464 mem more, over the limit, and 30 bits.
- **A builtin that finds an element**: the Value builtins need a map, signers are a list. None found.
- **Key as loop state**: 20 to 36 bits. The cheapest binding is still the option by `case`, 7 bits.
- **`#tailList` for `#dropList`**: 21,005 cpu less a miss, but 128 mem and 4 bits more.
- **Failing as the "no"** is used already: the empty list fails by itself. A failure can't mean "try the next signer".
This is an argument over the shapes I thought of, not a proof.

## Why 3,350's layout is exact (all files here except the two in the note share it)
Info's tag is the number of fields dropped. Only a spend (tag 1, two fields) leaves the option. A mint leaves its policy, which is bytes, so #unConstrData fails. Withdrawal, certificate, vote and proposal drop everything, and the empty list fails. A missing datum is an option with no fields, which fails. The redeemer is never read. The loop looks at every signer in turn, compares whole Data, and at the end of the list `case` on [] fails, so the owner is found in any position and nobody else passes.
