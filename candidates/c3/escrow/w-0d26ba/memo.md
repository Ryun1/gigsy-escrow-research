# Escrow in Challenge 3 (Q127, 30 December 2026)

**Nothing under 10,301.** `best-10301.src` (Round 2's v2-e1-wopen: 186 bytes, 1,471 bits, 250 steps) is still the cheapest exact program.

## Price
Both rounds: 44 a byte + 0.0577 a mem + 0.0000721 a cpu. The transactions averaged differ.
| Worth, in lovelace | Round 2 | Challenge 3 |
|---|---|---|
| averaged over | 12 awards (6, each also with the inputs reversed) | 1 award, 1 refund; lock first, payment first |
| a bit | 5.5 | 5.5 |
| a step on the award only | 6.93 | 3.47 |
| a step on the refund only | 0 (refunds only had a cap) | 3.47 |
| a step on both | 6.93 | 6.93 |
| award steps that pay for a bit | 0.8 | 1.6 |
So smaller and slower on the award wins now: 11,038 (1,511 bits) falls to 10,372, and 11,091 (1,472 bits) rises to first with 10,310; g-cred's one bit for 10 award steps takes it to 10,301. A refund 10 steps shorter is worth 35 (the a layouts: 1,422 against 1,491).
Usable sizes: 184 bytes 1,455 bits, 185 1,463, 186 1,471, 187 1,479, 188 1,487.

## Rules
The Aiken source and compiled code are the same as Round 2's. `allowed` (escrowAllows) is the same text. Around it: locks bring their own datum, stored datum hashes are new in the world, and only running inputs' datums are listed.
New fact: the datum is always `Constr 0 [28-byte key, whole number]`, negative numbers included. So `dl` is never empty and tag 2 can't index into the datum. Both were holes in Round 2.

## Where 10,301 goes
8,184 is size. The award runs 2,742 and the refund 1,491, half of each counts. Per part: `prof.py FILE`.
| Part | Bits | Cost of the bits | Steps on the award, refund |
|---|---|---|---|
| version, `search` (193), `open` (87) | 304 | 1,672 | in the callers' work |
| opening context, purpose, datum | 182 | 1,001 | shared |
| range, signers, redeemers map | 193 | 1,062 | shared |
| redeemer, branch, last case, pushing `bnd` | 97 | 534 | shared |
| award: key, poster, ending | 117 | 644 | 67 with the next row, 0 |
| award: payment and both searches | 440 | 2,420 | |
| refund | 138 | 759 | 0, 18 |
Bits are exact (prof-10301.txt) and add up to 1,471. The steps leave out what runs inside `search` and `open`; those two take 55 and 101 of the award's 292 steps, and 19 and 81 of the refund's 187.
equalsData is the dearest builtin: 464 on an award (payment, poster, own reference), 80 on a refund.

## Repricing
`all.txt`: 5,987 files, 5,126 programs. `table.tsv`: 603 different prices under 10,700 with bits, both runs, wrong answers on 14,046 stored transactions, and the memo that names each. 534 have 0 wrong. The verdict column is a text match on memo lines, so read the memo before relying on it. No file marked UNSAFE under 10,301 has 0 wrong.
**The stored transactions miss a proven hole:** `x18/UNSAFE-c2` has 0 wrong. `verify.sh` has to decide.
| Layout | Price | Bits | Award | Refund |
|---|---|---|---|---|
| best-10301 | 10,301 | 1,471 | 2,742 | 1,491 |
| snap6 (e1) | 10,310 | 1,472 | 2,673 | 1,491 |
| r2-steps/a2 | 10,315 | 1,484 | 2,663 | 1,422 |
| y0/mix/hd/s1-hd (angerman's) | 10,316 | 1,486 | 2,657 | 1,429 |
| a4 (our 11,124) | 10,318 | 1,487 | 2,662 | 1,429 |
| r2-steps/a1 | 10,319 | 1,481 | 2,671 | 1,422 |
| r2-steps/v1 | 10,340 | 1,480 | 2,692 | 1,443 |
| snap5 (our 11,038) | 10,372 | 1,511 | 2,445 | 1,491 |
| x18/c3 (shared descent) | 10,375 | 1,490 | 2,607 | 1,510 |
| kenerik 11,206 | 10,400 | 1,483 | 2,744 | 1,511 |

## Layouts tried
| File | Price | Idea | Outcome |
|---|---|---|---|
| UNSAFE by Round 2's checks: dl-third.src | 10,413 | the datum opened by itself, so `dl` waits as chooseList's refused third value instead of a pushed `bnd` | 0 wrong; new in Challenge 3, but the refund pays 20 bits to name both |
| drop-opener.src | 10,521 | `open` by `#dropList` of the tag: 5 bits less, and proves the winner's a key | the purpose has tag 1 and loses our reference, about +34; 3 honest transactions refused, not looked into |
| e1-snd.src | 10,410 | `(\ _ #headList)` named in best-10301 | two uses don't pay |
| n1, n1d | - | that helper also as `search`'s hit | refuses awards: an input's hit hands over the output first |
| loop-owner.src | 10,301 | owner's `[(\ g (case L [g g])) loop]` | the same 42 bits and the same steps as our `[p p]` |
| share.py | 10,316 | every repeated part of 541 programs named, one at a time (9,851 rewrites) | nothing new |
Counted, not built: `open` taking a list and handing the tail on, about +30; the tag as an index into the datum, +17 or more; `fields` as the refused third value without the shared descent, +28; range opened inside each branch, +47; [None] for the shared descent from the lower bound, +18; three double opens as a helper, +8.
Handing tails on unnamed is already done for the key's fields, extra, rest, bnd and the signers' tail.

## Many cosigners (signers.py, slopes.py)
| One lock (mem, cpu) | Theirs | best-10301 and r2-11038 | r2-11124 |
|---|---|---|---|
| refund | 48,465, 17,279,623 | 19,786, 4,840,406 | 18,818, 4,763,556 |
| each signer before the poster | 2,166, 1,693,242 | 1,101, 1,292,380 | the same |
18,657 shapes of locks and signers fit 16,384 bytes. In 5,508 theirs can't pay when every poster comes last. None that theirs can pay for misses ours: ours needs at most 47% of mem and 72% of cpu. Ours is cheaper in both for any number of signers, so other scripts beside it can't use up the difference. More inputs cost a refund nothing. On an award each extra signer, input or output is cheaper than theirs too.

## Why 10,301 is exact
| Check | Enforced by |
|---|---|
| poster signed | signer search; an empty list fails at its `case` |
| award or refund | `case fields`; a refund returns its tag, and only 1 passes the last case |
| redeemer tag 0 on an award | `constrData tag nil` must be the payment's NoDatum; tag 1 with no fields is no valid output datum |
| no more redeemer fields, one redeemer only | `chooseList extra rest bnd` returns [] only when both are empty |
| winner is a key | `constrData kt` is the payment's constructor, and outputs have tag 0 |
| winner isn't the poster | `case [equalsData ..]` has one branch, so true fails |
| exact value, no datum, no script | the payment compared whole; `closed` is [None], as the ledger's lower bound is always closed |
| our own input | found by its reference, which is unique |
| start after the deadline | integer comparison; no start leaves [] and fails |
Other uses: a mint, withdrawal or vote has one field, so `opt` is [] and fails. A certificate leaves `dl` empty and its index matches no input reference. A proposal's first field is a number, which can't be opened as a datum. This is Round 2's argument.

## Near misses and their room under 10,301
| File | Price | Hole | A repair may cost |
|---|---|---|---|
| x18/UNSAFE-d1 | 10,188 | winner may be a script | 9 bits and 68 lovelace of steps, or 17 bits and 24 |
| r2-steps/UNSAFE-o1-trap | 10,220 | tag 1 or 2 with a datum in the redeemer | 5 bits and 80, or 13 bits and 36. Known: 15 bits (a1) |
| w16/UNSAFE-a4-ktslot | 10,251 | script winner with a datum hash as extra field | 5 bits and 49, or 13 bits and 5 |
| r2-bits/UNSAFE-nil-third | 10,246 | extra redeemer field | 8 bits and 10 |

## Worth a machine search
1. `r2-steps/a1.src`: 2 bits less gives 10,275, with 25 lovelace of steps to spend.
2. `r2-steps/v1.src`: 1 bit less gives 10,296.
3. `r2-bits/snap6.src`: 1 bit less for under 10 award steps.
4. `r2-steps/a2.src`: 5 bits less gives 10,271.
5. Repairs of UNSAFE-o1-trap and UNSAFE-d1 within the room above.

## Not checked
No machine search was run. The count-only layouts weren't built. The node's own evaluator wasn't used. `any.sh` wasn't run here.

`verify.sh` (verify.txt): best-10301, a1 and v1 pass all eight Round 2 checks. dl-third fails fast.sh, letting out 6 of 143,416. I'd expect those to be one-field datums, which Challenge 3 rules out, but I didn't look at the six, so don't call it exact. (Later, why.py: an award with a one-field datum and an extra redeemer field gets out where the organiser's refuses. I didn't match that to the six.) ctx-drop.src is a copy of best-10301, left from a test.

## Different skeletons (second round, 30 December evening)
All built by hand (`early.py`, `ronly.py`), 0 wrong on the 14,046 stored transactions. "verify" means all eight checks of verify.sh pass. any.sh and the judge weren't run on any.

| File | Price | Bits | Award, refund run | What's different | verify |
|---|---|---|---|---|---|
| skelA.src | 10,301 | 1,471 | 2,742, 1,491 | redeemer opened before the purpose and datum, best-10301's ending | yes |
| early-w.src | 10,310 | 1,472 | 2,673, 1,491 | the same, winner named (snap6's ending). 1 bit above a byte: 1 bit less gives 10,266 | yes |
| early-w2.src | 10,341 | 1,472 | 2,735, 1,491 | the same, winner opened by `open` | not run |
| early-a1.src | 10,385 | 1,480 | 2,740, 1,484 | redeemer first, a1's ending | yes |
| early-first.src | 10,413 | 1,491 | 2,742, 1,450 | redeemer first, finite bound read without `open` | not run |
| early-lazy.src | 10,474 | 1,500 | 2,761, 1,466 | redeemer first, refund never opens the map | yes |
| skelC.src | 10,409 | 1,501 | 2,692, 1,405 | refund never opens the redeemers map (a1's ending). 20 bits (110) to save 17 on the refund | yes |
| skelA2.src | 10,404 | 1,493 | 2,692, 1,484 | the path is chosen before the range is opened | yes |
| ronly.src | 10,640 | 1,543 | 2,628, 1,491 | only the refund opens the range: the award saves 114 but must build [None] itself, 72 bits (396) | yes |
| skelB.src | 10,799 | 1,565 | 2,748, 1,426 | outputs first, one signer search at the end for both paths | yes |

Why they don't win: redeemer first costs the same bits and steps, because every variable is the same size however deep it is. Outputs before the signer is already what a1 does (the function is worked out before its argument), and a separate signer search at the end needs its own map reading, about 84 bits. `closed` is [None], not an empty list, so UNSAFE-ronly*.src with `nil` in its place refuse every award.
drop-two.src: one helper for the double opens over drop-opener, 10,570. drop-opener's 3 refusals are among the added Round 2 transactions, not the judge's rows; cause still not looked into.

## m1's ideas (best-10289, from f4d10f) on these skeletons
**Cosigner budget of best-10289 (signers.py):** 18,657 shapes under 16,384 bytes, no batch fits theirs and not ours; ours needs at most 47.1% of mem and 71.9% of cpu. Refund 20,218 mem and 5,037,400 cpu, each signer before the poster 1,101 and 1,292,380 (theirs 48,465, 17,279,623, 2,166 and 1,693,242).

`m1x.py` changes best-10289's text, `rconst.py` puts its constant payment tail on ronly. 0 wrong of 14,046 for all in the table; verify.sh passes on m1-early, m1-range, m1-late-map and rc-a, not run on rc-b, rc-c, rc-d.
| File | Price | Bits | Award, refund run | Idea | Why it loses |
|---|---|---|---|---|---|
| m1-range | 10,385 | 1,495 | 2,586, 1,551 | only the refund opens the range | the refund needs its own last opening: 24 bits (132) for 93 of award steps, 21 more on the refund |
| m1-late-map | 10,399 | 1,485 | 2,701, 1,551 | outputs before the signer: the map is the argument | 14 bits and 43 of steps, nothing saved |
| m1-early | 10,442 | 1,491 | 2,700, 1,551 | redeemer before the datum | the fields must wait under a name: 20 bits and 42 of steps |
| rc-b | 10,416 | 1,515 | 2,445, 1,491 | refund-only range, constant tail, `case tag` proves the tag | constant and proof cost 44 bits; award run is 234 under m1's |
| rc-c | 10,416 | 1,519 | 2,445, 1,491 | same, the fields are the refund's answer | |
| rc-a | 10,420 | 1,513 | 2,453, 1,491 | same, tag in the payment and #dropList for the key. 2 bits less gives 10,376 | |
| rc-d | 10,815 | 1,583 | 2,516, 1,512 | same, map after the payment | |
Counted only: ending m1's refund before the map. The refund has no code of its own after the shared descent, so it would need a branch there; the same change cost skelC 20 bits to save 17 lovelace.
Not exact, don't use: UNSAFE-ronly-const (10,356), UNSAFE-ronly-const-w (10,321), UNSAFE-const-10301 (10,449): the constant tail leaves the redeemer's tag unproved, 10 let out. UNSAFE-early-tagcase refuses honest transactions (wrong arguments).
