# Escrow, frames round FIND-10174 (agent escrow2, session 9ee18e, 31 December 2026)

**No find.** Ten other frames built, nine right on the 14,046 cases and one (fd) that refuses three datums outside the promised shape. The nearest are `fc.src`, 10,316.11, and `fe2.src`, 10,323.09, against 10,173.78.
**verify.sh was not run on anything:** no right program came within 100. No full check, no search.
Sections 1 to 3 are for c05188's solver: only the first table is measured, every number in the exchange table is by hand unless it names an agent proofs file. Sections 4 to 6 are steps 3 and 4; their prices are check.sh's.

## 1. Where the price is (measured; run in lovelace, averaged over both paths)
| Part | Paths | Bits | Run |
|---|---|---|---|
| W, the search | both | 185 | 464 (3 calls on the award, 1 on the refund) |
| O, the opener | both | 79 | 594 (9 calls, 7) |
| ctx to datum (opened, named, leftovers), O's calls included | both | 223 by hand | in the tree |
| time range and the rest of tx, `[#dropList 6 tx] [O [O (\ bnd closed _ g` | both | 107 by hand | in the tree |
| signature and map | both | 61 | 56 |
| the award's branch | award | 558 | 378 |
| - payment, own value included | award | 349 | 219 |
| - own value `[O N [W ..]]` | award | 182 | 125 |
| - winner's credential | award | 67 | 39 |
| deadline, waiting | refund | 61 | 33 |
| start, under tag 1 | refund | 71 | 42 |
| last case | both | 21 | 14 |
parts.py: 712 bits both paths, 558 award, 132 refund, 61 never run. Against the programs alone the award has 356 of slack and the refund 862 (best-10289: 570 and 1,282).

## 2. Exchanges on this layout (BY HAND, none built; bits against 1,463, or 1,462 where N is named)
N = `(\ _ #headList)`, F = `(\ x (case [#unConstrData x] N))`, D = `(\ k [O [O k]])`.
| Exchange | Bits | Why |
|---|---|---|
| N named (n9, built by agent proofs) | -1, +20.8 run | a fifth use at no bits would win; the cheapest I found costs +5 (r5) |
| F named, uses: credential, start | +16 | 64 to define, 24 saved a use; a third existing use would give -8 |
| F for `Some datum` as the third use | +25 | F's 52-bit form replaces a 16-bit O call |
| `[#equalsData cre]` named | +5, +13.9 run | two uses |
| `[#constrData kt]` named | +5 | two uses |
| `#headList` named | +5, -6.9 run | six uses (n8, built by agent proofs) |
| D named | +8 | three uses, four would give -8 |
| opener by #dropList | -5, then +20 to +24 in all | the info's tag is 1, so our own reference is lost and needs 45 to 71 bits |
| range kept closed, both paths open it | +60 | r1 (built by agent proofs) |
| range kept closed, F named | +52 to +64 | |
| range kept closed, constant payment tail | +85 | the start needs two more openings |
| K by #dropList | +15 | `kt` then goes unused |
| list opener in place of O | +63 to +67 | the start of the program |
| second-as-a-record helper in place of O | about +160 | own value, tests and signers |

## 3. Leftovers (by hand)
Four lambdas only throw away `[]` or the upper bound: 16 bits, 4 steps. Two of them gone would win. No builtin found that eats them: #chooseList or #chooseData as the last step cost 12 bits or more.

## 4. The other tests, by the principle (step 3; "count" is by hand)
| Test | What it costs above its operands | Could another choice prove it? | Bits against now |
|---|---|---|---|
| poster isn't the winner | 6, and the comparison waits for nothing | the comparison itself as the award's consumer, waiting for the poster's key: `fc` | the 6 and `#tailList` go, but the map has to be judged elsewhere: +20, built |
| | | the same, waiting for the signer the search found: `fb` | +64, built |
| one redeemer | `#unMapData`, `#tailList`, the `error` branch | an empty tail as the hit of the input search: `fl` | +58, built |
| last case | 21 | the signature search's own case does it (true and [] are both its second branch): `fk` | +86, built: signers, rest and test get names, and unit still has to be made |
| | | one branch, both paths ending in false: `fc` | included above |
| input test's `false` and `constr 1` | 11 and 26 | `#nullList` on what's left of the input is false: 15 for `false` and its share of the lambda | +4 (count); no builtin found that hands on the output as a second branch |
| | | work inside the hit, then `true`: `fe2` | +24, built |
| redeemer's tag | 15: UNSAFE-1448-T without it is 1,448 bits | the refund returns its tag, the award's tag is the empty datum's: `UNSAFE-fi0` | +3 and the known hole; closed by the end of the payment's list, `fi`, +57 |
| key's tag, nothing after the winner, no field in a refund | 0 | - | - |
Kinds a search could return (count): the found element instead of `#headList` saves 3 in W and 12 in own value, and costs 43 at the payment's key and 17 to 47 at the signature. `#tailList` would end the award for nothing in `fe2` (23 bits), but the signature needs the map and the payment the key, both heads.

## 5. Frames (step 4, all built, check.sh)
Run = price less 44 a byte.
| File | Price | Bits | Run | Wrong | The frame | Part to blame |
|---|---|---|---|---|---|---|
| ctl | 10,173.78 | 1,463 | 2,033.8 | 0 | control, FIND-10174 rebuilt | |
| **fc** | 10,316.11 | 1,483 | 2,044.1 | 0 | both paths end in a comparison waiting for a value, and false is right for both: the award `[#equalsData KEY]`, the refund `[#lessThanEqualsInteger START]`. Tag 0 gives the poster's key, tag 1 the deadline. Last case has one branch | tag 0's branch, `(\ m (case [#tailList [#unMapData m]] error cre))`, 73 bits for 11 |
| **fe2** | 10,323.09 | 1,487 | 2,051.1 | 0 | payment and key test inside the input's test, so nothing is handed out of it | `(\ _ #tailList)` round the search, 23, and `true`, 11; the search's `#headList` isn't used |
| fa | 10,349.59 | 1,482 | 2,077.6 | 0 | the tag picks a record (winner or bound), one shared opening, the fields pick its reader | the refund needs names for both arguments, 28 bits and `#unIData` again |
| fe | 10,366.63 | 1,494 | 2,050.6 | 0 | fe2, the output opened by O | 7 bits |
| fd | 10,386.57 | 1,487 | 2,114.6 | 3 | opener by #dropList, info reached twice, N named | our own reference opened again by the award, 51 bits. The 3 are honest cases with a datum of tag 1 or 3, outside the promised shape |
| fg | 10,515.94 | 1,513 | 2,067.9 | 0 | the signature leaves a proven `#headList`, which each path uses on its own list | names for it, signers and rest |
| fl | 10,556.88 | 1,521 | 2,064.9 | 0 | fe2, the map's empty tail is the input's hit; each path makes its own unit | the refund's own ending, 36 |
| fi | 10,562.69 | 1,520 | 2,070.7 | 0 | no choice by tag (above) | `[#mkCons [#headList closed] ex]`, 54 |
| fb | 10,646.76 | 1,527 | 2,154.8 | 0 | searches return the element, the payment found is opened for its key, N named | the map and the key each need their own way in |
| fk | 10,723.10 | 1,549 | 2,099.1 | 0 | everything inside the signature's test | names, 48, and `(\ _ unit)` |
| UNSAFE-fi0 | 10,219.54 | 1,466 | 2,035.5 | 2 | lets out tag 1 with a hash and tag 2 with a datum | |
`frames.py` writes them all. fd, fi, fk and fl take more than one step away from FIND-10174, so they aren't one-exchange numbers.

By count only: datum taken from our own output instead of the info, on both paths: +27 bits and about 130 more to run, and it refuses a lock whose datum is given by hash with the datum in the witnesses, which ours.ak accepts. Not built.

## 6. What it would take
- fc: 28 bits less at its run (1,455 allows 2,077), or 20 less and 10.4 of run. Open part: tag 0's branch, map to the poster's key only when it has one entry; it has room for 45 to 53 bits, 73 now.
- fe2: 32 bits less (1,455), or 24 and 17.4 of run. Open part: what the input's hit returns together with the award's ending, `(\ _ #tailList) [..] true`, 34 bits.
- Why I think the frame is near its end (an argument, not a proof): on FIND-10174 the tag costs 15 bits, one redeemer about 37 and the poster test about 37; the other proofs are free. Everything else is fetching data and the two helpers. A win of 8 bits has to come from fetching, W or O.

## Not checked
verify.sh, the full check, batch budgets and other purposes for every file here. The counts in sections 2 to 4. Whether fc's and fe2's open parts have a shorter form: no search was run.
