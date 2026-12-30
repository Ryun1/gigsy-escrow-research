# Q64 (r2-bits): fewer bits

**I found no program cheaper than the bases I was given, and nothing under 11,000.** `candidates/r2-bits/best.src` is a copy of
`r3-orch/snap6-built.src` (11,091; 187 bytes, 1,472 bits, 313 steps; refund 9,719), not my design. `r3-orch/snap5.src` is cheaper (11,038; 191 bytes, 1,511 bits, 282 steps;
refund 9,895). No `ar measure` run was made.
Verdicts, the same for snap6 and snap5: kit `--full` "EXACT on everything the chain can produce" (8 differences of 440,544, all refunds with an empty redeemers map),
full judge SAFE on 50,789, `y1/trap2.py` clean. The judge ran with its default random count, not `--random 3000`.

Price needs whole bytes: at most 1,479 bits for 187 bytes, 1,503 for 190. "Real" leaves out the constant's avoidable padding.

## Where the bits go (snap5; 24 of the 1,511 are the header and 1 is avoidable padding)
`table.py FILE.src [MIN]` prints this tree for any program. Parts overlap where one contains another.

| Expression | Bits |
|---|---|
| `search`, with its binding | 193 |
| `open`, with its binding | 87, plus 16 at each use |
| Locked value: `[open S [search T ins]]` | 182 |
| of which the input test T | 111 |
| Payment around the value: equality, constructor, winner, two mkCons, constant | 202 |
| of which NoDatum and None (`unListData` and the constant) | 104 |
| Refund branch | 178 |
| of which comparison 19, two `unIData` 30, `headList dl` 31, `s` 12 | 92 |
| of which three opens 48, dropped arguments 16, `case .. fields` 18, `s` binder 4 | 86 |
| Winner's credential, `case (unConstrData w) S` | 52 |
| Redeemers map with the signature search | 76 |
| Range and what follows it, `dropList 6 txr` | 53 |
| Outputs, `(case txr S)` | 37 |
| Ending, `case .. error unit` | 21 |

S is `(\ _ #headList)`, 19 bits, used 3 times here and 4 times in s1.

## Built and priced
| File | Price | Bits (real) | Steps | Change |
|---|---|---|---|---|
| `t1` | 11,202 | 1480 | 322 | s1; the credential comes from opening the redeemer's field, winner = `headList fields`: 1 bit less, 10 steps more |
| `h-s5-cred` | 11,108 | 1511 (1509) | 292 | the same on snap5 |
| `h-c10-cred` | 11,116 | 1509 (1506) | 292 | the same on c10 |
| `h-c10-late` | 11,047 | 1511 (1507) | 282 | c10; the payment search's `headList` takes the credential instead of the key. Exact tie |
| `h-c10-head` | 11,121 | 1520 (1515) | 280 | c10 with `headList` named: 8 bits more, 2 steps less |
| `g-swap` | 11,091 | 1472 | 313 | `r3-orch/snap6-built`, credential's tag in the NoDatum and redeemer's in the payment. Exact tie |
| `g-cred` | 11,116 | 1471 | 323 | snap6 with t1's change: 186 bytes, but the 10 steps cost more than the byte |
| `g-head` | 11,121 | 1480 | 311 | snap6 with `headList` named: one bit too many for 187 bytes |

All of these were only priced, not checked for exactness.

## On paper only (bits against the base named)
- Refund ending in `#chooseList`, fed the empty tail of the bound, then the redeemer's fields, then the map: 1 less than s2, so 1,483. Still 188 bytes.
- `open` built on `dropList`: 5 less, but wrong. The purpose and a finite bound have tag 1, and the reference accepts a datum with any tag.
- "Open twice" helper: 8 more (three uses save 48, it costs 56).
- Refund fetches the range itself, awards go straight to `dropList 7`: about 41 more.
- One shared opening for the winner's credential and the time bound, using that both tags equal the redeemer's: about 38 more, and it needs a new check that a refund has no fields.
- Hit returns the found element: the value gets 8 cheaper, the other two searches about 86 dearer.
- Signature search named and used wherever `headList` is: more than 40 dearer.
- `#ifThenElse` for the poster check: 6 less, but the extra-field check is lost.
- X9's `case (unMapData ..) (ifThenElse BAD)` in c10: the ending gets 6 cheaper, but the leftover redeemer fields then need their own proof, at 27 or more. In the s1 family it is 4 dearer.
- ramosn's list as a search answer: `[]` means found, but it can't carry the locked output, so the input test still needs its `constr`.
- Rebuilding the credential from the poster to compare: 23 dearer, and doesn't prove the tag.

## On snap6 (1,472 bits; 186 bytes needs 1,471, 185 needs 1,463)
- The missing bit: I found no change that saves it for less than a byte's worth of steps.
- A cheaper [None]: opening the lower bound costs 52 bits in the main path but saves the refund 40, so [None] costs only about 12 bits net (and some 25 steps).
  Built from the free []: `mkCons (constrData 1 nil) nil` is 84 bits. As a constant: 73 plus padding. Opened only by the award: 72, with no step saved.
- That built [None] could prove the leftover fields empty (`constrData 1 extra`: a script field is `Constr 0 [hash]` or `Constr 1 []`). With X9's ending the program comes to about 1,542 bits, so it loses.
- X9's ending with a choice on the redeemer's tag: about 12 more than snap6.
- `#nullList` eating the refund's leftover [] saves 1 bit but drops the proof that the tag is 1, so it is unsafe.

- A change across the opening and the ending (`UNSAFE-nil-third.src`, 11,047, 1,471 bits): put `case .. error unit` around `case more ..`, so a leftover [] becomes
  `chooseList`'s third argument, and read the start time as `case (unConstrData bnd) S`, a fourth use of a named `S = (\ _ #headList)`.
  **NOT EXACT** (243 of 20,416): with an extra redeemer field `chooseList` returns that [], and the ending accepts []. The third argument must be refused by the ending.
  Repairs, on paper: an explicit third argument +16; `extra` in the NoDatum with the redeemer's tag proved by `case tag ..` about +18; the credential's tag through `dropList` +15;
  choosing the branch by `case tag` about +17.

- Two more near misses, both **NOT EXACT**: `UNSAFE-tag.src` and `UNSAFE-kt.src` (11,050, 1,471 bits) put `extra` in the NoDatum and end in `#nullList`. The first pays
  `Constr 2 [w, datum]` with that datum attached; the second leaves the redeemer's tag unproven.
- `opt/UNSAFE-11022-1469.src` binds `rest` and returns it. It lacks only the proof that the tag is 0. The cheapest I found is `(case tag rest)`, 18 more: 188 bytes.

## Traps
- The optimiser reported **11,022 at 1,469 bits. It is unsafe** (kept as `opt/UNSAFE-11022-1469.src` and `UNSAFE-cand.src`). It is x6's `z2-notag` again: redeemer `Constr 2 [w, datum]`
  is paid with that datum attached. My first case set sampled the trap suite too thinly and called it safe. `opt/trap.py` now writes that suite in full.
- Using the credential's tag as the `false` of the input test costs 1 bit, but if our lock is the first input there is no miss, and a script winner passes.
- `dropList tag [the bound's closure]` as proof of a refund's tag also accepts tags 2 and up.

## Optimiser
r2-cross's `superopt`, in short runs on a busy machine: about 3 minutes each on s1, s2, snap5 and c10, then about 5 on snap6. `opt2/` is a copy with added moves for a `constr` with several
fields, which the original's random edits never make. It ran 34 minutes on snap6 and relatives, with four near misses to repair, until it was stopped early on request.
No run found anything exact and cheaper than its seeds. That is weak evidence: the runs were short. The `exh` mode crashed on a missing file.

## Next
- Repair the near misses: 1,469 bits plus a proof that the redeemer's tag is 0. The proof may cost 10 bits for 187 bytes (about 11,066), but only 2 for 186. The cheapest I know is 18.
- snap6 with `headList` named is 1,480 bits and 2 steps less. One bit less there gives about 11,077.
- Run `opt2` for an hour when the machine is quiet, from `opt2/`: `SR=2 REPAIR=repair.tok ./target/release/superopt search seeds4.tok END_UNIX 4 12 0.5 SEED TAG`. Quick-check whatever it finds.
