# The law: what the encoding, the machine and the ledger give away (session f4d10f, agent `law`, 30 December)

Short answer: the encoder leaves **no bits behind**, and the judge's machine and the real node's agree to the unit. What pays is knowing which *machine* work is free, and
that a price in whole bytes hides 1 to 7 bit gains.

**Read first:** none of my files is a new best. All owner and two-of-three files here are marked UNSAFE: they give the right answers but can run out of budget where the organiser's doesn't (section 5). No file went through the full check: `keep.sh` was still queued when I stopped it. They passed `--check` (about 10,000 transactions), and those I name passed the scored ones on the node. Every number below was measured unless it says otherwise.

## Tools here
- `node.py NAME FILE..`: builds real transactions like the scored ones and runs them through **cardano-cli 11's own Haskell Plutus machine**, offline, protocol 11, the judge's 350 cost numbers. An independent check on scalus and on our engine.
- `probes.py`: 50 tiny programs, one per rule, on both machines, side by side.
- `decode.py FILE.hex`: every bit of a posted program, named. Written from the node's source, not from tohex.py.
- `waste.py FILE.src`: bits, spare bits, and what each bytestring constant wastes on reaching a byte. `cmp.sh NAME FILE..`: prices only, best first. `p.sh`: closes brackets, then --check.

## 1. What a byte is
`price = ceil(44 * bytes + 0.0577 * mem + 0.0000721 * cpu)`, mem and cpu averaged and rounded first (`round2/judge.mjs` price, average). `bytes` is the program wrapped **once** in CBOR: 2 bytes of header from 24 to 255 bytes, 3 above. Wrapped twice is unwrapped to once by `clean`. On chain it's wrapped twice in a witness set; the judge doesn't count the second header.
secret/best-2234: 42 bytes = 2 header + 40 flat = 24 version, 20 lam, 20 case, 40 app, 132 builtin, 36 var, 11 list bits, 20 force, 4 error, 10 constant, 3 padding = 320 bits (`decode.py`).
Padding is 1 to 8 bits (`0..01`) and can't be left out: a program that ends exactly on a byte pays a whole byte. Tried: no padding, early padding, trailing bytes. Both machines refuse all of them.
The bot reads the longest run of 100+ hex characters (`words.mjs`). The least that can be reached is 47 counted bytes, with a 3-byte outer header (59 00 2f), 45 of flat, 359 bits. Only `secret` is that small.

## 2. Exact bits
| Thing | Bits | | Thing | Bits |
|---|---|---|---|---|
| program header 1.1.0 | 24 | | `error` | 4 |
| var (index 1 to 127) | 12 | | `unit` | 10 |
| lam, delay, force, app | 4 | | true, false | 11 |
| builtin | 11, + 4 a force | | integer -64..63 / to 8191 | 18 / 26 |
| case | 4 + 1 a branch + 1 | | `nil` (list of Data) | 21 |
| constr (tag up to 127) | 12 + 1 a field + 1 | | empty Value | 11 |
| | | | `$` | 19 to 26: 10, then 1 to 8 to reach a byte, then 8 |
| | | | n bytes, or Data of n bytes of CBOR (n < 256) | 10 + (1 to 8) + 16 + 8n |

Checked by both decoders: version 1.0.0 is the same size and forbids case and constr; 0.0.0 and 1.2.0 are refused. Longer spellings are legal (a two-byte variable) and never help. Variable 0 is refused. Tag 100 is the last builtin at protocol 11.
**tohex.py and uplc.py already emit the shortest form of every node.** What they don't know (empty Value, empty array, arrays) nothing here needs.

## 3. Success and failure
V3 succeeds only with the constant `()`: `processLogsAndErrors` in Eval.hs, and both machines refuse true, `constr 0`, a lambda, a delay, a bare builtin. So `unit` (10 bits, one step) is the cheapest success and `error` (4 bits, no step) the cheapest written failure. Cheaper still is **a branch that isn't there**:
| scrutinee | branches allowed | what fails by itself |
|---|---|---|
| bool | 1 or 2 | True with one branch |
| integer n | any | n < 0 or n >= branches |
| list | 1 or 2 | empty with one branch |
| pair, unit | exactly 1 | |
| Data, bytes | none | always |
Hence `(case [#subtractInteger a b] error X)` says a = b + 1, and `(case [#subtractInteger a b] X)` says a = b, with no `error`.
A partial builtin is a value and costs only its own steps. Nothing is checked until the last argument.

## 4. What's charged
100 mem and 100 cpu to start; 100 mem and 16,000 cpu for each var, constant, lam, delay, force, app, builtin, constr, case *evaluated*; a builtin's own cost once, when its last argument arrives. No rounding between steps.
**Free**: `error`; returning a value; choosing a branch; and **every application `case` does itself**: two for a list (head, tail), two for a pair, n for `constr`. `[f a b]` costs 8 bits and 2 steps for what `(case pair f)` does for nothing. `(case (constr 0 a b ..) f)` beats `[f a b ..]` from 6 arguments (computed).

## 5. Judge against the real node
50 probes: one difference. **The judge accepts a program with an unbound variable in code that never runs; the node refuses it** (`Free index: 9`). Useless to us (`error` is 4 bits, a variable 12), and our tools can't write one. Case on Data is refused by both (it needs 1.2.0 and protocol 12).
All seven contracts' programs, ours and two of the organiser's, give the same mem and cpu on the node as in the judge. Not run on the node: escrow, and refusals.
**The budget is a rule too, and the judge doesn't test it.** A transaction has 16.5M mem and 10G cpu for all its scripts. With many locks and cosigners, a loop that costs more for each signer than the organiser's (3,130 mem, 903,053 cpu) refuses batches theirs allows. 0d26ba found this. Their tools on my files: owner-h fails 472 batches (e.g. 72 locks, 68 signers), two-of-three-k 1,086. Shop, swap and counter allow one redeemer, so no other script shares their budget.

## 6. What it was worth
| | then | mine | what did it |
|---|---|---|---|
| shop | 6,601 | 6,000 (`shop-m.src`) | from inversion/sh7 (6,044); 0d26ba's shop-5990 has since beaten it |
| counter | 10,497 | 8,244 (`counter-k.src`) | from inversion/ct3 (8,287); atlas/cnt6 has since reached 8,046 |
| counter, my own line | 10,497 | 9,225 (`e-111.src`) | the three tricks marked * |
| two-of-three | 5,446 | 5,160 (`UNSAFE-two-of-three-k.src`) | not exact, budget; same as inversion/tt11; 0d26ba's n5kb is 5,116 |
| swap | 6,822 | 6,321 (`swap-n.src`) | ties 0d26ba's swap-6321 |
| owner | 3,370 | 3,307 (`UNSAFE-owner-h.src`) | not exact, budget; 0d26ba's fix is 3,350 |
| time-lock | 5,168 | 5,105 (`time-lock-h.src`) | loses to 4,996; batch budget not checked |
| secret, escrow | | nothing | no slack in the encoding. secret is paid by steps now. escrow already had the loop, and I didn't redesign it |

## 7. Worth passing on
1. **Place `$`.** The first bytestring constant wastes 0 to 7 bits. Swap equal-cost forms until `waste.py` says 0. `[(\ s (case L [s s])) F]` and `(case L [(\ s [s s]) F])` cost the same 42 bits and steps but put one bit less before L's loop: shop won 7 bits, a byte (6,044 to 6,000).
2. **Look at bits, not price.** `(case (case U #dropList) K)` is 5 bits under `(case U (\ _ f (case f K)))` with tag 0, and `(case [#tailList t] K)` 7 under `(case t (\ _ u (case u K)))`. Neither shows in the price until a byte falls. A search on price alone walks past them.
3. * **The datum needs no tag test.** Constr 0 has no field, Constr 1 holds bytes, so `#headList` then `#unIData` already refuse both; with subtractInteger as the case, "inline, and one more" is 67 bits less (counted) than building the datum and comparing.
4. * **State in the type.** A loop's state starts as a non-empty list and becomes an integer after a hit. `(case k (\ _ t X))` accepts only the list, `(case k error unit)` at the end only 1. A second hit gives a function or a missing branch, and fails. One loop instead of two.
5. * **Let the state be the redeemers.** That list is non-empty anyway, and its tail is looked at in the hit: 19 bits less than a check of its own.
6. A loop whose hit returns the rest of its list is also the loop for "find two": `(case (case L S) S)`.

## 8. What didn't work
- two-of-three, the last bit (680 bits, 679 needed). Swapped the loops (5,177 to 5,311), shared self-application (5,269 to 5,352: `[W s]` is 28 bits, as is `[s s]`), re-read the signers in the inner loop (660 bits, but 5,311). Every neutral rewrite I counted changes the total by 0 or more. That isn't a proof.
- counter: sharing the "first field" and "second element" helpers: 4 bits more, and 8 bits less for 9 more steps (counted, not run).
- No search was run: the machine was on hold or overloaded throughout.

## Not perfect
For about two minutes at 18:31 to 18:33 `p.sh`, which appends missing closing brackets, was run over other agents' `.src` files. It only adds brackets at the end of a file that lacks them. I found no file it had visibly changed but can't rule it out. It now refuses files outside this folder.
