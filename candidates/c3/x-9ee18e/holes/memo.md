# Programs with one fact missing, for the repair (9ee18e, KEY holes, 31 December 2026)

**No find.** Best drafts for the repair: the two-of-three without strangers (three forms) and without the second match. The escrow has no draft with real room beyond the check it lacks.
**A fault in the repair tool that's still open:** it never adds a second branch to a `case` inside a loop if that branch isn't taken on the first visit ("what to do at the end of the list"). Our copy `tool/` has it fixed.
Prices, bits and wrong answers are measured (`facts.py what`, all ordinary cases). Room is counted from them: run = price - 44 x (whole bytes + 2).

## Two-of-three (to beat 5,000.38)
Room = extra bits & extra run allowed, for each size a repair could end at.
| File (d/) | Price | Bits | Run | What's wrong | Room | Known repair |
|---|---|---|---|---|---|---|
| **UNSAFE-t-nostr-once** | 4,585.74 | 593 | 1,197.7 | refuses 1,297 good ones, lets nothing out: a signer who isn't a key stops it | **70 & 62**, or 78 & 18 | 75 bits, 21 run (gives g668) |
| **UNSAFE-t-nostr-byte** | 4,541.33 | 623 | 1,021.3 | the same, comparing bytes | 80 & 19 (that's the live 5001c), **72 & 63, 64 & 107, 56 & 151, 48 & 195, 40 & 239** | 80 bits, 19 run |
| **UNSAFE-t-nostr** | 4,694.51 | 613 | 1,218.5 | the same, key loop K named and ready to be started again | **50 & 41** | 55 bits, 0 run: `(\ _ m (case m [K p]))` |
| UNSAFE-t-nostr-b | 4,707.2 | 577 | 1,407.2 | the same, keys dug out for each signer | 54 & 29 | |
| **UNSAFE-t-one** | 4,293.08 | 630 | 729 | lets out 630: one match is enough | **33 & 531**, 41 & 487 | 38 bits, 489 run: `(\ S (case (case SIGNERS S) S))` |
| climb/t-distinct | 4,262.9 | 623 | 743 | the same 630, machine-made, K takes the signers' list; a hit answers #equalsData | 40 & 517 | |
| UNSAFE-t-listK-one | 4,313.9 | 628 | | the same 630, K takes the signers' list, main is `[K body SIGNERS]` | 35 | t-listK.src: 36 bits, right, 664 bits, but 5,274.3: every start digs the keys out |
Pieces in hand: signers' list, keys' list (KEYS), S (search with the keys dug out once), K (starts a search at the first key), m (rest of the signers).
Tokens: in t-nostr `[K p]` is `a v 3 v 4`. KEYS, in all of them after the context is open: `a b unListData c 1 a b unConstrData a b headList c 1 a b unConstrData c 1 v 2 l b headList b dropList l b headList`.
Strangers never occur in the scored transactions, so **their branch may be as slow as it likes; only bits count there.** In nostr-once and nostr-byte the start has to get a name AND the nil branch has to use it: two places, so one-place repairs can't be expected to do it. nostr has the name already.
Exactness of a repair: the signers are a set (sorted, no repeats, by the ledger), and a hit must hand on only the signers after it. Any repair that keeps that is exact on "two different"; it must also pass over any number of strangers before and between.

## Escrow (to beat 10,173.78)
| File | Price | Bits | Run | Lets out | Room | What a repair can't go under |
|---|---|---|---|---|---|---|
| climb/e-signed | 9,788.9 | 1,431 | 1,824.9 | 559: the poster didn't sign | 32 & 209, 24 & 253 | `[W [#equalsData cre]]`: 43 bits, a comparison a signer. Dead by count |
| climb/e-notposter | 9,990.7 | 1,438 | 1,982.7 | 72: the poster as winner | 25 & 51, 17 & 95 | `[#equalsData cre KEY]`: 27 bits beside KEY. Dead by count |
| d/UNSAFE-e-notposter | 9,991.1 | 1,434 | 1,983.1 | the same 72 | 29 & 51, 21 & 95 | the same |
| d/UNSAFE-e-later | 9,925.8 | 1,417 | 2,005.8 | 113: start there, never compared (88), and with it tag 0 without fields (14) and 11 mixed | 46 & 28, 38 & 72 | the deadline as a number and `#lessThanInteger` |
| d/UNSAFE-e-deadline | 9,582.7 | 1,360 | 1,970.7 | 287: no start needed at all | 103 & 63, 95 & 107 | START (61 bits) as well |
| ../proofs/UNSAFE-1448-T | 10,155.4 | 1,448 | 2,059.4 | 32: the redeemer's tag | 7 & 18 | the tag costs 15 bits now |
| climb/e-strict | 10,173.7 | 1,463 | | 46: equal to the deadline | none | |
| d/UNSAFE-e-own | 9,784.5 | 1,412 | 1,908.5 | 4, and refuses 559 good ones: takes the first input | 51 & 125, 43 & 169 | `[#equalsData r own]`: 43 bits and a loop. Dead by count |
**Free already:** one field, wallet, one redeemer, exact value, no datum or script, winner's address, no field in a refund. With each of these dropped the machine found nothing cheaper near FIND-10174 (moves 5 s, whole parts and one kept piece to 44 bits, 10 s each, with the tool as it was before its faults were mended, so weak). My one hand try on the redeemers check is by count: it needs `(\ _ true)`, 4 bits more than `#tailList`.
So in the new layout each fact costs what its own pieces cost and there's little glue left. A win has to come from the pieces, not from moving a proof.
Not built: value, plain and winner dropped on purpose. Without them the whole-output comparison goes, and putting it back is the whole payment.

## Repair runs finished (tool/, `rep.sh`, limits in search bits: a kept piece counts 4)
Nothing right under the live price in any of them.
| Draft | Range | Finished |
|---|---|---|
| nostr, nil branch place only, `[K p]` given | to 54, under 5,011 | complete, 42 s. **It gives back 5,002.515 and nothing else**: at that place the live branch can't be beaten within 54 |
| nostr, one kept, `[K p]` given | parts 4 to 36, to 46 | 40 of 52 |
| nostr-once, whole, KEYS given | 4 to 44, to 48 | 44 of 44 |
| nostr-once, one kept | 4 to 36, to 46 | 43 of 46 |
| nostr-byte, whole, KEYS given | 4 to 44, to 48 | 47 of 47 |
| t-one, main place only, two kept | to 58, under 5,011 (before the last two mends) | complete; gives back 5,002.515, nothing cheaper |
| t-one, two kept | 4 to 34, to 50 | 37 of 44 |
| e-signed, whole | 4 to 44, to 48 | 101 of 102 |
| e-notposter, whole | 4 to 44, to 46 | 105 of 105 |
| e-later, whole | 4 to 44, to 48 | 104 of 104 |
Escrow repairs were run without a given piece, and the known repairs of e-signed (61) and e-later lie beyond 48, so those only show there's no short one.
Ordinary searches from the live programs with the mended tool, under their own prices:
| | whole, 4 to 56, +8 | one kept, 4 to 40, +8 | two kept, 4 to 32, +4 |
|---|---|---|---|
| escrow 10,174 | 112 of 112 | 176 of 177 | 107 of 107 |
| two-of-three g668 | 53 of 53 | 62 of 62 | 57 of 57 |
| two-of-three 5001c | 57 of 58 | 66 of 66 | 59 of 59 |
| own/u1 (+6) | 50 of 50, to 52 | 71 of 74 | |
| own/u3 | 48 of 49, to 52, +12 | 71 of 73 | 52 of 56 |
Nothing cheaper. (5001c also gives a 698-bit form at 5,002.10.)

**Stopped or not run:** the wide nostr run (old build, stopped unfinished), `b3.sh`, `b4.sh`, and `pair.py`, which looks for two places at once: drop a fact by one change, then repair each of those programs by another. Only a first try of it ran, on the counter (6 of 99 frames).

## The tool's faults, mended in `tool/` (`merge.py` lists each change against f46f26's version of 14:15 UTC)
1. **A two-branch `case` was skipped if no first visit reaches its second branch.** `--late N` (16) allows it when what's looked at has at most N bits. Control: UNSAFE-ctl-t2, the live program with a wrong end branch. f46f26's binary on that place (two kept, to 53): complete, 0 solutions. Ours with `--late 0`: complete and nothing; with 16: 5,002.515.
2. Second branches were cut to the 12 shortest: `--br` (400). It lost the right answer once; with the newer sharp cases the control passes at 12 too.
3. A kept piece couldn't be given a name and used twice, because the name was thrown out as equal to the piece.
4. Parts of 19 to 33 bits were tried without single words of 19 bits and more (#chooseList, #fstPair, #sndPair); `constr` round something new was missing.
5. A known function on a new `\ x KEPT`.
New options: `--max B` (search bits), `--jobs` (list the parts), `--dump FILE`, `--many N`, `--late`, `--br`. `back.sh NAME FILE KEPT HI SECS` is the control: does every part give its own program back?
| Came back | two-of-three | counter | escrow |
|---|---|---|---|
| whole, to 50 | 51 of 51 | 76 of 76 | 109 of 109 |
| one kept, to 40 | 62 of 62 | 113 of 116 | 178 of 183 |
| two kept, to 40 | 56 of 70 | 92 of 109 | 117 of 133 |
So two-kept "complete, nothing" is still weaker than it says, mostly for rearranged names.

## Counter (stopped on the coordinator's word)
| File | Price | Bits | Lets out |
|---|---|---|---|
| d/UNSAFE-c-second-b | 7,216.6 | 951 | 367: a second output at our address |
| d/UNSAFE-c-value | 7,297.0 | 922 | 357: another value |
| climb/c-alone; d/UNSAFE-ctl-c-alone | 7,069.7; 7,070.6 | 879; 872 | 370: a second contract |
| climb/c-next | 7,411.0 | 926 | 190: the number |
Finished: second-b, whole 4 to 30 (60 of 62) and one kept to 16 (68 of 70), before the tool was mended; UNSAFE-p1 with the map given, whole 4 to 50, to 54 (67 of 67, partly mended). Nothing. Control: the pick cut out of the live one comes back at 7,720.39.
**The counter's ordinary cases don't test that the input is ours.** `cases/counter-plus.cases` (`plus.py`) adds 402 refused ones, 230 of which only that rule refuses. The live 7,721 passes them.

## Files
`facts.py make NAME` writes `cases/NAME-FACT.cases` (refused transactions that only FACT refuses are left out; its own rules agree with the organiser's contract on all cases). `good2.py` does the same for kinds of good transactions. `climb.sh` looks for the cheapest program without a fact. `gen_*.py` write the drafts.

## Not checked
No verify.sh or full check: nothing was right and cheaper. "Dead by count" rests on the shortest form of each piece I know. The table of known repairs is counted from file sizes.
