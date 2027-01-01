# secret: hand design (Q121, session c3-secret-0d26ba, 30 December 2026)

**No improvement. 2,234 stands (`l1-best.src`, the same program as `../best-2234.src`), and I argue below that it's the floor for programs built the usual way.** Exact price 2,233.33: 1,848 for 42 bytes, 385.33 to run.

## Correction: two bits are free, not three
`price` prints "3 spare", but the encoding always ends with at least one bit of padding. The proof is in the numbers: the reference has 952 bits, exactly 119 bytes, and is charged 120 (plus the 2-byte header); `UNSAFE-hash-not-less` has 312, exactly 39, and is charged 40. So free bits = spare - 1, for every contract. Here 319 bits is the most for this price, and a byte less needs 311 or fewer, 6 bits off.

## Where the money goes
Both scored transactions run the same 43 steps (the tool prints 44: it counts the start).

| Part | Bits | Steps | Builtins run | Lovelace | For |
|---|---|---|---|---|---|
| version, header, start | 24 + 16 | 0 | | 226 | fixed |
| `\ c`, applied to the context | 4 | 3 | | 43 | fixed |
| open the context, drop tx | 52 | 7 | uc, tail | 346 | [redeemer, info] |
| split that list | 14 | 3 | | 98 | names both |
| `#equalsByteString` | 19 | 3 | 2 | 127 | the check |
| sha of the redeemer | 42 | 5 | unB, sha (22) | 291 | |
| info out of its list | 31 | 4 | head | 206 | |
| open info, drop by its tag | 36 | 5 | uc, drop | 245 | datum option, and spend only |
| head | 19 | 3 | head | 133 | the option |
| open the option, head | 40 | 6 | uc, head | 273 | the datum, and Some only |
| `#unBData` on it | 15 | 2 | unB | 100 | |
| `case .. error unit` | 21 | 2 | | 129 | |
| | 317 | 43 | | | the rest is 2 padding bits and the one that's compulsory |

## Layouts, all priced
| File | Bits | Price | Idea | Why it lost |
|---|---|---|---|---|
| l1-best | 317 | 2,234 | the present best | |
| l7-case-info | 324 | 2,277 | `case r (\ i _` for the head | a head as a case is 7 bits more, 1 step more, 7.8 less to run: 0.9 saved, a byte lost |
| l8-late-unit | 324 | 2,277 | end inside, `(\ _ unit)` eats the leftover [] | the same trade |
| l12-tailList-purpose | 321 | 2,284 | second field by `(\ _ #tailList)` | `#dropList` by the tag is 4 bits and a step less |
| l2-equalsData | 317 | 2,312 | compare as Data | bData costs the bits unBData did; equalsData runs 78 dearer |
| l11-option-dropList | 332 | 2,344 | open the option by its tag too | 15 bits more |
| l9-ctx-dropList | 339 | 2,388 | open the context by its tag | 4 bits less there, then 26 to get past tx |
| l4-opener-list | 333 | 2,407 | shared opener on lists, used twice | binding costs more than the 55-bit body saves |
| l6-case-lists | 353 | 2,474 | no headList | |
| l10-fields-twice | 358 | 2,497 | redeemer and info each from the three fields | |
| l3-build-option | 356 | 2,558 | build `Constr 0 [hash]`, with the leftover [] as nil | building is dearer than opening one record |
| l5-opener-data | 354 | 2,581 | one opener for context, info and option | three uses of a 36-bit body only break even, before the misfits |
| UNSAFE-hash-not-less | 312 | 2,234 | one branch: passes when hash >= datum | **wrong**, and the same price anyway |

Not written out because they lose on paper: the hash through `#serialiseData` (193 to run alone), whole info compared (needs our reference), the datum from our own input (a loop), the redeemer from the redeemers map (a search), hashes as integers with `case n unit` (two conversions with a bool each).

## Why I don't expect 311 bits
Not a machine proof: an argument over programs that open the records in order.
- **Can't be left out, 170 bits:** version 24, `\ c` 4, one mention of c 12, three unConstrData 45, unBData and sha on the redeemer 30, the comparison 19, unBData or bData on the other side 15, the ending 21.
- **The ending.** Version 3 scripts must return unit. No builtin makes one, and the context holds none, so the constant is there: 10 bits. The rest is `case` 7 and `error` 4. Leaving out `error` needs a test that's false (or 0) exactly when the hashes are equal. No builtin gives that for bytes, and none fails on unequal bytes. Even if one did, 312 bits is still 42 bytes.
- **The other 147** = 25 (context to its last two fields) + 57 (split, one mention of the redeemer, info out of the leftover list) + 40 (info to option) + 25 (option to datum).
  - Opening a record gives (tag, fields). A closed branch under 19 bits that accepts those can only be `#dropList` (15), `#constrData` (11, undoes it) or a dropped tag and an unforced builtin (`#listData`, 15, a list as Data). fst/snd cost 23. So context: 25, or 21 and then 14 or more past tx. Option: 25, or 40 with dropList. Info: 21 + 19 = 40, or 44 with tailList.
  - Split: two binders and two mentions. A let is 76 + 8 against 57. Leaving `r` unnamed needs one builtin that takes [info] last and leads to the answer: only headList, tailList, nullList, listData, dropList n, mkCons x and constrData n take a list last, and none ends in a comparison.
- **Sharing.** A body of s bits used k times saves s(k-1) - 24 - 16k. Two uses need more than 56 bits, three more than 36. The largest part used twice is 55 before misfits, three times 36. A builtin without forces (11) is shorter than a variable (12).
- **Paying a byte for steps** needs 6.4 steps. The only trades found are worth 0.9 lovelace each.

**What this doesn't exclude:** a program that isn't "open in order", such as one built on recursion or a builtin used in a way I didn't think of. No exhaustive search was run (battery).

## Exact
| ours.ak | In l1-best |
|---|---|
| spend only | `#dropList` by info's tag, then headList, unConstrData, headList, unBData |
| the datum is there | None is `Constr 1 []`, and headList of [] fails |
| the redeemer is bytes | `#unBData`; anything else fails, as in the reference |
| hash equal | `#equalsByteString`, any length of datum |

Each purpose, by its fields after dropping as many as its tag:
- mint, 0 [policy]: leaves the policy, which is bytes, and unConstrData fails.
- withdrawal, 2 [credential], and vote, 4 [voter]: nothing left, headList fails.
- certificate, 3 [index, certificate], and proposal, 5 [index, proposal]: two fields, so nothing left. What the certificate or proposal holds is never read.

So nothing rests on the shape of a certificate. Long redeemers: Data bytes over 64 are only cut up in CBOR, and the builtin sees the whole; the work is one sha, as in the reference. The other fields of tx are never read, so staking parts, reference scripts, several locks and long lists can't matter; each lock costs 4,697 mem.

**Tests run:** `any.sh` exits 0 on l1-best (100,002 judge transactions, 20,000 of them the tougher kind, and 9,006 other uses) and on l12. `attack.py` compares with the reference: 4,608 contexts built by hand (redeemers of 0 to 16,000 bytes and every Data kind, hashes one byte off, no datum, a datum of another shape, mints, withdrawals, votes, proposals, all 11 certificate kinds): no difference for l1-best. On 3,000 random infos of impossible shape it differs on 95, all with more fields than the ledger gives (a mint with a record first, a certificate with four fields). The control works: any.sh rejects UNSAFE-hash-not-less.

## For other contracts
- **`(\ _ #tailList)` on info opens for something `#dropList` doesn't.** l12 opened for certificates 7 and 8 (pool registration and retirement), whose first field is bytes, when I put a 32-byte hash there. The ledger never runs a script for those two (a pool is witnessed by keys) and a pool id is 28 bytes, so it isn't a hole, but any.sh doesn't try them, and the reason "a certificate's first field is a credential" is false for them. time-lock, shop and swap argue that way: give the ledger rule too.
- `[#mkCons x]` applied to a leftover [] builds a one-element list without a nil.
- Free bits = spare - 1.

## Worth a machine search
Only `l1-best.src`, `l2-equalsData.src` and `l8-late-unit.src`, as starts of different shape. I expect nothing.

---
# Second job: 47 bytes are paid anyway, so only the run cost counts

**Result: `f2-filled.src`, 2,452, against 2,454 for the 317-bit program filled up to 47 bytes.** 354 bits, 45 steps, run cost 383.50 (4,833 mem, 1,451,218 cpu). `f2-post.hex` is what would be pasted. `l1-best.src` stays as the short version (42 bytes, 2,234 if the bot ever takes it).

## The 47 bytes, checked
- `findHex` (words.mjs, used by round3/bot.mjs) wants a run of 100 hex characters, so 50 bytes.
- `clean` (round2/judge.mjs) takes off at most one outer byte string and charges what's inside, with its own header. Its largest outer header is 0x59 and two length bytes, 3 bytes. 50 - 3 = 47.
- So the outer header has to be `59 00 2f`, longer than it needs to be (`58 2f` is the normal form). With the normal form 48 bytes are charged, 2,496. `clean` allows it, and it's only wrapping: the program inside is ordinary.
- `wrap.mjs` runs findHex, clean and the organiser's round 3 judge on a file: l1-best.hex (84 characters) and f2-filled.hex (94) aren't found, f2-post.hex (100) is found, charged 47 bytes and passes at 2,452.

## Run cost of each way to do each job (a step is 6.92)
| Job | Way | Steps | Builtins | Total |
|---|---|---|---|---|
| **first of a list held under a name** | `(case r (\ i _ ..i..))` | 5 | | **34.6** |
| | `[#headList r]` | 4 | 7.84 | 35.5 |
| | `(case r (\ i ..(\ _ unit)))`, the [] taken at the end | 5 | | 34.6 |
| **first of a list just made** | `(case X (\ o _ ..o..))` | 4 | | **27.7** |
| | `[#headList X]` | 3 | 7.84 | 28.6 |
| **pair to its fields without the first** | `(case P (\ _ #tailList))` | 4 | 7.73 | **35.4** |
| | `(case P (\ _ f (case f (\ _ l ..l..))))` | 8 | | 55.4 |
| | `(case P #dropList)`, tag 1 only | 3 | 8.79 | **29.6** |
| | `[#tailList [#sndPair P]]` | 7 | 19.8 | 68.3 |
| **pair to its first field** | `(case P (\ _ #headList))` | 4 | 7.84 | **35.5** |
| | `(case P (\ _ l (case l (\ h _ ..h..))))` | 8 | | 55.4 |
| | `(case (case P #dropList) (\ h _ ..h..))`, tag 0 | 7 | 8.65 | 57.1 |
| **compare** | `#equalsByteString` + unBData | 5 | 5.45 | **40.1** |
| | `#equalsData` + bData | 5 | 83.2 | 117.8 |
| **end** | `(case b error unit)` | 2 | | **13.8** |
| | `#ifThenElse`, with delays and a force | 9 or so | 5.5 | 68 |

So a head becomes a `case` when the list is used once and nothing else is needed: 0.92 saved, 7 bits more. It pays twice here (the info, the option). The third head sits behind `\ _` in a pair's branch, where a case would need two more names. Dearer bits would undo it: at the ordinary price it loses a byte.

## It's the cheapest there is of its kind
`floor.py 0` works out the cheapest program exactly, in 5 seconds, by dynamic programming on: names held, values waiting as arguments, value wanted. It knows case on pairs, lists and the bool, lambdas, naming, partly applied builtins, headList, tailList, dropList 0 to 3, fstPair, sndPair, unConstrData, unBData, sha2_256, equalsByteString.
- **Run cost alone: 45 steps, this program (331 bits before filling).** It prints 384.31 because it charges the hash for two 8-byte words, and the two scored words average one and a half (0.81).
- With bits at 5.5: **43 steps and 317 bits, the present short best**, so that one is the floor of its kind too. That replaces "not a machine proof" above.
- Allowing three waiting values instead of two (`floor-deep3-copy.py`) changes nothing.
- **Helpers and loops** are left out on purpose for run cost: writing a helper out, or unrolling a loop, only removes steps. (For the bits run they're left out by the arithmetic in the first part, not by the program.)
- **Left out by argument:** equalsData runs 78.4 dearer than equalsByteString, and the most it could save is not opening the option, 70 at most, before paying to build one. serialiseData is 193 or more. `constr` with a case costs what two applications do, and three values are never named at once.
- **Still not covered:** builtins outside that list, used in some way I haven't thought of.

## The filling
The 331 bits need 352 to 359 to make 45 bytes. The three lists opened by `case` get a second branch for [], which never costs a step: `error`, `error` and `[error error]`, 23 bits. Without that branch an empty list fails; with it, it still fails. So the meaning is the same everywhere, including for other purposes.

## Exact
The same checks as l1-best in the same order: `#dropList` by the tag, then the list it leaves is opened.
- withdrawal, certificate, vote, proposal: nothing left, so the [] branch, which is error.
- mint: leaves the policy, and unConstrData on bytes fails.
- no datum: headList of [] fails. A redeemer that isn't bytes: unBData fails.

Tests: `attack.py` gives the same table as for l1-best, no difference on the 4,608 contexts. `any.sh` exits 0 (100,002 judge transactions and 9,006 other uses).
