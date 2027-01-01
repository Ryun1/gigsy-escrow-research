# Escrow: award and refund as one expression (session c05188, e-one, 31 December 2026)

**No find, and nothing for early.md.** Eleven shapes that share more than d6b does were built. Two are right: `range-arg.src`, 10,311.09, 1,472 bits, and `one-search.src`, 10,924.37, 1,559. The nearest wrong one is `UNSAFE-open-fs.src`, 10,345.16.
**What's worth having:** `joins.cpp`, a program that tries every last expression up to a size, for a stated set of parts. It finds d6b and two-a by itself, and nothing smaller. So with those parts d6b's last step can't be made shorter; a win has to change the parts.

Measured = fractions/price.py and check.sh (17,418 cases). Counted = by hand.

## 1. The shapes
A win needs 1,455 bits and run under 2,077, 1,447 and under 2,121, or 1,463 and at most 2,033.0. Run is award, refund.
| Shape | File | Bits | Run | Price | Wrong |
|---|---|---|---|---|---|
| The branch is what the range's opener runs, `[O [O (case fs A R)] range V]` | **range-arg** | 1,472 | 2,683.4, 1,482.8 | 10,311.09 | 0 |
| One opener for the winner's credential and the start's bound, first field of both is the operand; path by fields | UNSAFE-open-fs | 1,482 | 2,690.3, 1,456.0 | 10,345.16 | 38 |
| the same, path by tag | UNSAFE-open-tag | 1,500 | 2,704.1, 1,456.0 | 10,440.08 | 1 |
| One #equalsData: winner's key against `cre`, or the redeemer against `cre`, which the date test hands out | UNSAFE-one-equal | 1,492 | 2,734.6, 1,519.1 | 10,442.88 | 67 |
| One #lessThanEqualsInteger: an award compares 1 with its tag | UNSAFE-one-number | 1,498 | 2,779.4, 1,404.9 | 10,452.15 | 113 |
| Path by `redeemer == True` (the True that closes the bound) | UNSAFE-whole-red | 1,511 | 2,863.6, 1,520.0 | 10,595.80 | 2 |
| The tag drops from [poster, deadline], one operand for both | UNSAFE-drop-pick | 1,517 | 2,834.3, 1,496.9 | 10,613.60 | 4 |
| One walk over the outputs; a refund's test ignores the output and looks at the date | UNSAFE-one-walk | 1,523 | 2,784.8, 1,732.4 | 10,750.65 | 4 |
| The signature's own #headList takes redeemers or deadline | UNSAFE-sign-drops | 1,555 | 2,738.8, 1,452.4 | 10,763.58 | 6 |
| One search for both: the payment in the outputs, or the redeemer itself in `closed` | **one-search** | 1,559 | 2,798.7, 1,714.0 | 10,924.37 | 0 |
| (floor: tag and "one redeemer" not proved) | UNSAFE-base | 1,407 | 2,609.7, 1,391.0 | 9,832.36 | 1,000 |

Not built:
| Shape | Why |
|---|---|
| A list of tests [award's, refund's] that the tag drops from | a builtin list holds Data, so both tests are worked out first, and a refund's start isn't there for every award |
| Tag as a factor of the date | tag 2 doubles it; and one mention of the tag is 16 bits, a choice by it 15 |
| Branch chosen by the signature search's result | a search only hits or fails, so its result can't differ by path. sign-drops is the nearest |
| Branch at the redeemer, the rest as a shared body with a name | counted, +40 or more: name, two uses, and `bnd`, `closed` and the second value handed over |
| Branch in O for a record without fields | O drops the tag, and the refund's code would be the same for every call |
| A refund as an award that pays nobody | the payment holds the winner, so it fails before it's compared. one-walk and one-search are the two ways round that |

**No choice at all isn't cheaper.** A choice is 15 bits with its scrutinee and replaces an application (4). Every shape that saves one needs the winner a second time (19 to 26 bits), a value turned into another type (15 to 24) or a name (20).

## 2. By redeemer
yes = right answer, open = let out, else refused by what is named. "Many" = more than one redeemer.
| Shape | tag 0: none; one; more | tag 1: none; one; more | tag 2 and up |
|---|---|---|---|
| range-arg | number compared with a key; yes, many: number from a pair; no such output | yes, many too; key compared with a number; the same | no branch |
| open-fs | **open** (poster's key against the start); yes, many: number from a pair; no such output | yes, many too; number from a key; the same | no branch |
| open-tag | no branch; yes, many: number from a pair; no such output | yes, many too; number from a key, **open if the credential holds a number**; the same | no branch |
| one-equal | poster's key equals itself; yes, many: list for the credential; no such output | yes, many too; **open** (the redeemer never equals a key); no such output | no branch |
| one-number | **open** (start against 0); yes, many: list; no such output | yes, many too; **open if the deadline is under 1**; no such output | no branch |
| whole-red | taken as an award, no field; yes, many: list; no such output | yes, many too; payment's datum is Constr 1 []; **open with a hash** | none: no field; one: no such datum; **open with a datum** |
| drop-pick | number from a key; yes, many: list; no such output | yes, many too; no such datum; **open with a hash** | nothing left to take |
| one-walk | no field to open; yes, many: list; no such output | yes, many too, **but refused when there are no outputs**; payment asks for tag 1; the same | no branch |
| sign-drops | number from a key; yes, many: `error`; no such output | yes, many too; no such datum; **open with a hash** | no branch |
| one-search | redeemer isn't in the outputs; yes, many: list; no such output | yes, many too; payment asks for tag 1 and isn't in `closed`; the same | no branch |

## 3. Bits and run of each fact by itself (`cells.py`)
Bits; award, refund. Every term is given to one fact, and O's and W's run to whoever calls them. The sums are the measured totals to the bit and 0.1.
| Fact | d6b | range-arg | UNSAFE-open-fs | UNSAFE-open-tag | UNSAFE-one-equal |
|---|---|---|---|---|---|
| shared | 272; 0, 0 | 272; 0, 0 | 272; 0, 0 | 272; 0, 0 | 272; 0, 0 |
| opening | 338; 924, 924 | 354; 937, 983 | 338; 924, 924 | 338; 924, 924 | 338; 924, 924 |
| signature | 65; 279, 279 | 65; 279, 279 | 65; 279, 279 | 65; 279, 279 | 65; 279, 279 |
| tag_fields | 46; 42, 28 | 50; 48, 35 | 77; 76, 48 | 95; 90, 48 | 66; 55, 48 |
| one_redeemer | 41; 53, 31 | 41; 53, 31 | 37; 46, 24 | 37; 46, 24 | 64; 84, 7 |
| not_the_poster | 23; 94, 0 | 23; 94, 0 | 27; 101, 0 | 27; 101, 0 | 23; 94, 80 |
| deadline_start | 133; 0, 146 | 125; 0, 141 | 128; 0, 135 | 128; 0, 135 | 150; 0, 168 |
| payment | 502; 1257, 0 | 502; 1257, 0 | 498; 1250, 31 | 498; 1250, 31 | 474; 1284, 0 |
| end | 16; 14, 14 | 16; 14, 14 | 16; 14, 14 | 16; 14, 14 | 16; 14, 14 |
| sum (with 24 of version) | 1460; 2662.6, 1421.4 | 1472; 2683.4, 1482.8 | 1482; 2690.3, 1456.0 | 1500; 2704.1, 1456.0 | 1492; 2734.6, 1519.1 |

**Where the extra bits sit, and what can move to d6b**
- range-arg: opening +16 (the range and the rest need names, because the second value has to come after the range on the stack), tag and fields +4, **deadline and start -8**. The -8 is a refund that takes the bound off the stack. It only exists while the branch runs inside the opener, and that costs the +16. It doesn't move.
- open-fs: one redeemer -4, deadline -5 and payment -4, against tag and fields +31 and poster +4. The three savings are one shared opening of a record. It needs the fields read twice, 23 of the +31.
- one-equal: payment -28 is only the winner's address counted under "one redeemer" (two-a's pick), +23 there.
- **No cell is cheaper than d6b's for a reason that holds in d6b's frame.**

## 4. Every last expression up to a size (`joins.cpp`)
**Parts it has:** the signature's result, `tag`, `fs`, `cre`, `dl`, the start as a number, the payment that returns the winner's key (tags kt/kt, tag/kt or kt/tag), one #equalsData, one comparison of numbers, #unIData, #unMapData, #headList, #tailList, #chooseList, #ifThenElse, #nullList, #dropList, `error`, true or false, `constr 0`, one-argument lambdas and idle ones, `case` with one or two branches, a repeated name at 16 bits. The map can have a name. In "pick" runs the winner's address is opened inside the payment by any function.
**How:** smallest first, over 44 made-up transactions (7 that must pass, 37 that mustn't). Two terms with the same table are one, and the smaller stays.
| Run | Up to | Result |
|---|---|---|
| false is good, map used once | 1,463 bits, complete | **d6b, 1,460, and its tie with the redeemer's tag in the datum slot. Nothing smaller** |
| true or [] is good, map used once | 1,463, complete | 1,463: the live program's tie with the two choices swapped. Nothing smaller |
| false is good, map named, pick | 1,459, complete | **two-a, 1,458. Nothing smaller** |
| true or [] is good, map named, pick | 1,459, complete | nothing |
| false is good, map used once, up to 4 of the 37 bad ones let out | 1,454, complete | nothing |
| true or [] is good, the same | 1,454, complete | one, 1,426 bits, and it has no deadline check |
| false is good, map named, pick, the same | 1,452 | not valid: that run had the pick broken |
| start's bound as a record or pair (oneredeemer's sb) | 1,455 | **stopped at its memory limit about half way, nothing so far: says little** |
d6b, the live program's tie and two-a are the controls: nobody told it about them. d6b was missed at first, because terms with a lambda's own variable were cut too early; I raised that limit and ran it again.

**What it doesn't say**
- It counts bits only. A program with more bits and less run than d6b (at most 1,463 and 2,033.0) would be hidden behind d6b.
- Not in its set: two different lambda variables in one term, a lambda that ignores two values, the fields opened other than by `(case fs (\ w ex ..) ..)`, a branch before the range is open, #constrData, #mkCons, arithmetic, `closed`, `own`, a signature inside one branch.
- Its cuts are arguments, not proofs: each half of a choice has to be used on its own path, a comparison has to come out both ways.

## 5. What would have to change
- With these parts, 1,460 is the least. For 1,455 a part has to get 5 bits shorter: signature 65, start 71, the payment, or the opening's 338 bits.
- Or a value that's there already has to prove one redeemer. It costs 38 in d6b and 36 in two-a.

## 6. Checks on the right programs
| File | check.sh | extra_field.py (8,640) | sweep.py (4,496) |
|---|---|---|---|
| range-arg | 0 of 17,418 | 0 out, 0 refused | 0 |
| one-search | 0 of 17,418 | 0 out, 0 refused | 0 |

**Why range-arg should be exact:** the second value and the payment are d6b's text. Only the start's reading differs: O on the bound, so no start and an infinite start have no branch, and an award never opens the bound.

## Not checked
verify.sh, full check, batch budgets, other purposes run as programs. polish.sh wasn't run: the coordinator searched range-arg already, and one-search is 751 over.

## A slip
I stopped my own queue once with a pattern (`pkill -f "^/bin/bash ./all.sh"`) that would also match another session's script called `all.sh` (x-398a15, x-9f68e4 and x-f4d10f have one). I don't know that it hit one. After that I stopped mine by process number.

## Files
`shapes.py` (all shapes), `cells.py` (section 3), `joins.cpp` and `run-q.sh NAME JOINS MODE SECONDS [plain|pick] [x|bnd]` (bits = 1,416 + joins), `real.py` (turns its lines into programs), `runs.txt`, `sol-*.txt`, `log-*.txt`. Runs in runs.txt named `le0-45`, `le1-pick*` and `lt1-pick2` had faults; use `le0-45b` and `q-*`. d6b.src here is a copy.
The tie run of the live program's family (`q-lt0-47t`) was taken out of the queue; `lt0-47` keeps one program per table.
