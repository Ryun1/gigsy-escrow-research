# Time-lock at 695 bits (f4d10f, arch/tl695, 30 December 2026)

**Nothing wins: 4,995.64 stands.** `synth/` finds nothing cheaper in its class. Of what that class leaves out, I built 11 kinds and counted the rest by hand. Nearest new program: `head-D.src`, 5,011.95. Nothing went to keep.sh.
This is measurement and counting, not a proof.

## What a winner needs (at most 4,995.0)
| Bits at most | Run cost at most | Nearest program | Its run cost | Too much by |
|---|---|---|---|---|
| 687 | 1,123.0 | time-lock/w-0d26ba/p3 | 1,156.70 | 33.70 |
| 695 | 1,079.0 | tl-fA (693 bits) | 1,087.74 | 8.74 |
| 703 | 1,035.0 | the best (699 bits) | 1,035.64 | 0.64 |
| 711 | 991.0 | `fields`, #headList named (711 bits, `head.py`) | 1,007.15 | 16.15 |

For the best, 0.64 is enough if it costs at most 4 bits. The nearest trade I know opens one field list by two `case`s in place of #dropList: 1.72 less for 5 bits, so one bit too many.

## tl-fA part by part
Both scored transactions run the same steps: one signer, found at once, no miss. Every node is in `fA-nodes.txt` (made by `nodes.py`).
| Part | Bits | Steps | Builtins, lovelace |
|---|---|---|---|
| version, c, binding g | 36 | 3 | 0 |
| g, six calls of 7 steps | 56 | 43 | 68.77 |
| purpose (first opening of the context) | 68 | 9 | 11.35 |
| option and datum | 38 | 5 | 0 |
| datum into owner and rest | 35 | 6 | 8.65 |
| transaction fields from 7 on (second opening) | 90 | 11 | 13.25 |
| range named, refusal, signers handed on | 31 | 5 | 7.84 |
| start | 99 | 13 | 14.80 |
| opens | 46 | 6 | 11.18 |
| less than | 19 | 3 | 3.32 |
| signers as a list | 15 | 2 | 3.72 |
| start of the loop | 42 | 6 | 0 |
| the loop's function | 118 | 10 | 80.55 |
| **total** | **693** | **122** (+3 to start the machine and hand over the context) | **223.43** |

An opening through g is 9 steps: two to call, one to skip, three to take the head, one for the list, two to open. I know no form with 8 except by naming #headList (below).

## Built, one kind at a time (`gen.py`; each 0 wrong of 10,002 on --check)
A: context opened twice, as tl-fA. D: transaction and rest named, as the best.
| Idea | File | Price | Bits | Run | Against its base (A or D) |
|---|---|---|---|---|---|
| the loop carries the owner | carry-A | 5,091.74 | 709 | 1,087.74 | +16 bits to hand it on, no step saved |
| | carry-D | 5,083.64 | 715 | 1,035.64 | same |
| start and miss are one function | knot-A | 5,089.28 | 699 | 1,129.28 | +6 bits, +6 steps: a hit must drop two waiting values |
| | knot-D | 5,081.19 | 705 | 1,077.19 | same |
| **#headList named once** | head-D | 5,011.95 | 710 | 1,007.95 | +11 bits, -4 steps |
| | head-A | 5,057.12 | 704 | 1,053.12 | +11 bits, -5 steps |
| helpers that call each other | mutual-A | 5,345.90 | 724 | 1,253.90 | +31 bits, +24 steps |
| helper with a builtin as parameter | param-A | 5,262.82 | 724 | 1,170.82 | +31 bits, +12 steps |
| helper with a number as parameter | number | 6,698.48 | 855 | 1,902.48 | each field costs 38 bits, against 16 for a g call |
| a second helper that reads a waiting list's first number | reader-A, -D | 5,198.05, 5,189.96 | 715, 721 | 1,150.05, 1,097.96 | +22 bits, +9 steps |
| waiting rest goes to an opener | rest-to-opener | 5,449.04 | 759 | 1,181.04 | +60 bits: purpose to option is a second field, option to datum a first, so the opener must pass on the whole pair |
| three bindings in one constr | constr-D | 5,183.04 | 722 | 1,091.04 | +23 bits, +7 steps |
| ifThenElse picks the signers or a wrong type | pick-A | 5,372.67 | 746 | 1,148.67 | +53 bits: a refusal by `case` is only 6 bits and a step |
| difference of the times as the number to drop | minus-A | 263,490.46 | 730 | | dropList is charged for the size of the number |

`head.py`: the 120 layouts of stack/orders.py, each with #headList written out and named. Cheapest in each form: 4,995.64 and 5,011.15 (711 bits).
`moves.sh` on head-D for 45 s ended at 4,995.64. `batch.py` is clean on head-A, head-D and carry-D; not run on the others.

## Counted, not built
| Idea | Why not |
|---|---|
| one recursion for records and signers | saves at most the loop's binding and start, 42 bits; choosing the mode costs 23 or more, and handing it over at 7 calls about 14 each |
| the first round written out | about 74 bits more for some 7 steps |
| chooseList or chooseUnit in place of a refusal | 15 bits or more, against 6 bits and a step |
| arrays | fields 7 and 8 by index: about 55 bits more |
| building the expected Data | there's one equality to test, so nothing to join |
| the times without unIData | no builtin orders Data; serialiseData alone runs 193 |

## For other contracts
**Naming #headList once** costs 23 bits and 4 steps, then saves 3 bits at each place and a step each time it runs. It pays in bits from 8 places, in steps from 5 runs. Here there are 4 places and 8 runs.
None of our eight best programs has more than 4 places, so it saves bits in none of them. It can only pay where some 11 more bits stay within the same byte.
