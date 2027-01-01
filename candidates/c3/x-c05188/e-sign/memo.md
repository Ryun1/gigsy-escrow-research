# The poster's signature on the escrow (c05188 / e-sign, 31 December 2026)

**No find.** The signature stays at 24 bits and 229.7 of run; nothing tried on it alone comes within 57. The search for "one comparison for two proofs" gave one new exact frame, **`pick.src`, 1,462 bits, 10,209.74**: a bit less than the live 10,173.78 and 36 dearer to run. It wins with 7 bits less at up to 7 more to run (1,455), or with 37 less to run at 1,462 or 1,463.

"Measured" is check.sh, 0 wrong of 14,046 unless named UNSAFE. "Counted" is by hand, not built. `frames.py` and `more.py` write the files, `prof.py` prints steps and builtins a path. A win means 10,173.0 or less, so at 1,463 bits it takes 0.78 off the run.

## 1. Where the 229.7 goes
In both scored transactions the poster is the **only** signer, so each search is one round and a hit. Same cost on both paths.

| Part of `(case g [W [#equalsData cre]])` | Steps | Lovelace |
|---|---|---|
| reach and call: case, g, app, W, app, #equalsData, cre, `\ raw` | 8 | 55.4 |
| open the list: case, app, #unListData, raw | 4 | 27.7 + 3.7 |
| tie the loop: app, `\ p`, `\ s`, app, p, p | 6 | 41.5 |
| the round: `\ h`, `\ t`, case, app, test, h | 6 | 41.5 |
| #equalsData on two keys | | 80.6 |
| the hit, `#headList` | 2 | 13.8 |
| **all** | 26 | 264.3 |
| less `(case g (\ _ #headList))`, needed anyway for the map | 5 | 34.6 |
| **the proof** | 21 | **229.7** |

Agrees with e-cuts (361.66 - 132). A miss (poster not first) adds a round: 11 steps and 80.6, counted.
Bits: `[W [#equalsData cre]]` is 43, the `(\ _ #headList)` it replaces 19.

## 2. Ideas
Bits and run against 1,463 and 2,033.8. Award and refund are the change in run on each path.

| Idea, file | Bits | Award | Refund | Price | Why it lost |
|---|---|---|---|---|---|
| look at the head first, W on a miss, both end in one waiting #headList: `head-first` | +119 | -61.4 | -61.4 | 10,772.39 measured | the test and W's call both written out: 158 bits for 43. 61 is all a perfect first look saves, 11 bits' worth |
| a second loop for signers only, test inside: `own-loop` | +153 | -20.8 | -20.8 | 11,033.01 measured | saves 3 steps |
| second entry to W past #unListData | +16 or more | - | - | counted | all three lists arrive as Data, so nobody would use it |
| the test named, for the signer and the winner: `test-named` | +5 | +6.9 | +20.8 | 10,231.63 measured | two uses save 30 bits, the name costs 35. **A third use of the test would make it 10 bits less**; I found none |
| keys compared as bytes, test named: `bytes` | +75 | -22.3 | +18.2 | 10,611.75 measured | two #unBData, a lambda, a name |
| only the signer as bytes: `bytes-sign` | +50 | -23.3 | -23.3 | 10,458.45 measured | the same; it also takes the poster's key out again every round |
| signature before the range, from tx: `sign-early` | +41 | +44.3 | +44.3 | 10,482.03 measured | a second #dropList for one variable |
| each path proves it, the refund's proven #headList takes the start: `per-path` | +59 | 0 | -6.9 | 10,522.32 measured | the search twice; only `\ _` and a call go |
| the proven #headList gives the map or the deadline, by the tag: `proof-is-head` | +52 | +55.4 | +26.8 | 10,522.86 measured | signers and rest need names, the tag is asked twice |
| the hit hands back the test, or the signer | +17 or more | - | - | counted; 9ee18e's `fb` built it at +64 | every hit serves three searches, and the map then needs its own way in |
| one walk for signature and "winner isn't the poster": winner's key put in front of the signers, first must miss, then hit | +50 or more | - | - | counted | hit at the front and hit behind leave the same thing; telling them apart needs a mark |
| W compares by itself and is given the key, not a test | -15, then +50 or more | - | - | counted | the search for our own input can't use it and needs its own loop |
| deadline and poster from one place, `[#headList [#dropList tag DATUM]]`: tag 0 gives the poster, 1 the deadline, more fails | +114 on `pick` | - | - | counted | pretty, but the datum's list needs a name, the poster is dug out for the search, and #equalsData takes a deadline for a stranger, so bytes are needed |
| the test held so that no lambda is made | 0 | - | - | - | already so: `[#equalsData cre]` waits by itself |
| list first, test later | +8 or more | - | - | counted | `case g` hands over list and rest together, so the test would come after the rest |

## 3. "Winner isn't the poster" as the ending: `pick.src`
    [(case fs (\ w ex m [#equalsData cre KEY]) [#lessThanEqualsInteger START]) [(case tag #unMapData (\ _ DEADLINE)) SIGNATURE]]
in `(case .. unit)`. **False is the good answer on both paths**, so the ending needs one branch. One redeemer is proven by picking: the winner's address is opened with `[O (case m (\ _ #chooseList)) w]`, which gives the credential if the map has one entry and a list if not, and #unConstrData refuses a list.

| Against the live one | Bits |
|---|---|
| `(case .. #tailList)` round the comparison, and the `error` branch | -26 |
| `\ m` | +4 |
| address opened by O and the pick, 73 for 52 | +21 |
| **all** | **-1** |

Run: award +72.0 (11 steps, #chooseList), refund -0.1.

**Why it's exact:** signature, payment, winner's key, value and other purposes are the live program's text. What changed:
- Tag 1 or more with a field: `m` is the deadline, a number. `case` with one branch takes only 0, and then #chooseList waits for a third argument and #unConstrData refuses it. No branch for tag 2 and up.
- Tag 0 without a field: #lessThanEqualsInteger gets a list and fails.
- `start <= deadline` false is `deadline < start`; no start fails when it's read.
- Two or more redeemers on an award: refused by the pick. On a refund not looked at, as in ours.ak.
- Signers are walked as in the live program, nothing is reopened in a round.

| Neighbour | Price | Bits | |
|---|---|---|---|
| `pick-test-named` | 10,267.59 | 1,467 | |
| `pick-open`: `case` opens the map and hands its tail to #chooseList; a refund gives a bool there | 10,297.74 | 1,476 | |
| `false-plain`: one redeemer by its own test | 10,316.11 | 1,483 | same price as 9ee18e's `fc` |
| `nested`: payment inside the input's test | 10,326.50 | 1,485 | |
| `pick-made`: tag 0 hands over the picker | 10,352.12 | 1,482 | |
| **`UNSAFE-pick-no-tag`** | 10,107.89 | 1,447 | 40 wrong, all let out: the redeemer's tag isn't proven on either path. **Room for the repair: 8 bits and 21 of run.** UNSAFE-1448-T has 7 bits |
| `UNSAFE-pick-key`: pick on the hash, payment's tags from the redeemer | 10,209.74 | 1,462 | 76 wrong, let out: script winners. The payment then proves the redeemer's tag, not the key's |

Repairs of `UNSAFE-pick-no-tag`, counted: the tag asked by a choice of its own is the 15 bits of `pick`. Returned or tested by path it's 18 and 23. In the payment it takes the slot of the key's tag or of "nothing after the winner".

## 4. What would have to change
- A third use for `[#equalsData cre]`: -10 bits with the name.
- `pick`: 7 bits. Any saving in W or O that wins 7 here and not the 8 needed on the live one, at up to 7 of run.
- `UNSAFE-pick-no-tag`: both paths' tag for 8 bits. It and `pick` are new starts for coord-f46f26/repair. I ran no search.

## Not checked
- verify.sh, batch.py, the full check and the judge, on any file.
- The rows marked counted.
- W and O in other forms with `pick`: e-wo has those.
- That the signature can't go under 24 bits is what these ideas suggest, not a proof.
