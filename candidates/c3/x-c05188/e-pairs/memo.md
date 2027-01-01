# Escrow: "the winner isn't the poster", and facts in pairs (session c05188, e-pairs, 31 December 2026)

**No find.** New nearest right layout: **`d6b.src`, 10,182.00, 1,460 bits, run 2,042.0, 0 wrong of 14,046**, 8.2 over the live 10,173.78 (1,463 bits, 2,033.8). It has 3 bits fewer and 8.2 more to run, all of that on the refund (award 2,662.6 as live, refund 1,421.4 against 1,405.0).
It wins with **5 bits less and at most 35.0 more run**, or with **9.0 less run at up to 3 bits more**. The live program needs 8 bits at 43.
Measured = check.sh or fractions/price.py. Counted = by hand. No verify.sh, no full check, no blind attack.

## Exact limits (a win is 10,173.00 or less before rounding)
From UNSAFE-no-poster (1,434 bits, run 1,983.1) the check may cost: 5 bits and 181.9 of run, 13 and 137.9, 21 and 93.9, 29 and 49.9.
**A comparison of its own can't fit in 21.** `[#equalsData cre KEY]` is 31 bits beside KEY; the `(\ _ ..)` round the search that it replaces gives back 8. So 23 before anybody uses the answer. Under that only if the comparison, or the poster's key, or the place where the answer goes, is already there for something else.

## d6b: one list picks between the deadline and the poster's key
    (case [(case fs (\ w ex [#equalsData KEY]) [#lessThanEqualsInteger START])
           (case [(case tag #tailList (\ _ dl)) REDEEMERS] (\ d _ [#unIData d]) cre)]
      unit)
Both paths end in a comparison that waits for its second value, and false is right for both (fc's idea). New is how the value is handed over. The tag makes a list: the redeemers' tail (tag 0) or the datum's rest, `[deadline]` (tag 1). One `case` on that list gives the deadline from a full one and the poster's key from an empty one. So "one redeemer" costs no `error` branch: a second redeemer is opened as a number and refused.
23 bits less than fc (1,483), 19 less than e-relax/fc4 (1,479).

**Why I think it's exact (by hand).** Signature, payment, winner's key, value, purposes: the live program's text.
| Redeemer | |
|---|---|
| tag 0, one field | tail empty: gets `cre`, needs `cre == KEY` false. A second redeemer: `#unIData` on a pair, refused |
| tag 0, no field | the number comparison gets `cre`, or fails on a pair: refused |
| tag 0, more fields | `Constr 0 [x ..]` is no output datum: payment not found |
| tag 1, no field | gets the deadline, needs `start <= deadline` false. Redeemers not looked at. No start: START's `case` on [] has no branch; an infinite start the same |
| tag 1, one field or more | `#equalsData` gets a number: refused, whatever the payment |
| tag 2 and up | no branch |
Script winner: `kt` is 1, no such output. The signature is in the argument, so it's evaluated on both paths. A datum outside the described shape can differ from ours.ak.

## Ways to prove two keys differ (task 1)
| Way | Bits against live | |
|---|---|---|
| test's missing branch, today | 0 | |
| comparison is the function the next step feeds, `fc` / `fc4` / **`d6b`** | +20 / +16 / **-3** | measured |
| `[#equalsData cre]` named, signer and winner | +5 (e-rows, e-sign) | a third use would give -10; none found |
| the answer picks the path: a refund compares the poster with the poster, `p-eq` | +13, run +61 | measured; still lets out 2 (tag 1 with a field) |
| the answer in place of the input test's `false` | +101 | counted. KEY has to be had before the payment is found, and nothing is proved if our input comes first |
| the answer as the payment's tag, `(case EQ kt)` | +40 or more | counted, the same: KEY before the search |
| winner's key in front of the signers | +50 or more | counted, agrees with e-sign: hit in front and hit behind leave the same |
| search returns its test, applied to KEY | +28 or more | counted: signers and rest need names |
| sorted Value, insertCoin, division by zero, drop count, #lessThanByteString twice | +25 or more | counted: each still needs `cre` and a builtin, and most only refuse one order |
What already compares either key: only the signature (`cre`) and the payment (the whole address). An equality that must hold can't prove a difference, so the payment can't do it.

## Facts by facts (task 2)
S signature, T tag, F exactly one field or none, K winner is a key, P not the poster, R one redeemer, V payment exact, D deadline, B start exists, U a spend with a datum. Bits against the live 1,463.
| Pair | One value for both | Bits | |
|---|---|---|---|
| S P | the test, named | +5 | built by others |
| S T | tag picks what the search's #headList opens | +52 | e-sign |
| S D, S B | the same #headList reads the date | +57 | e-refund |
| S R | the search hands over the map | 0 | live |
| T F | fields pick the path, tag what it gets | 0 | live, 15 bits |
| T F | `redeemer == Constr 1 []`, the flag in `closed` as constant | +69 | counted |
| T K, T V | payment's tags are the redeemer's, credential's tag by a drop: `t-live` / `t-ret` / `t-d6b` | +15 / +18 / +12 | measured. My count said 0 for the drop; it's 15, as e-rows has |
| T P | `p-eq` | +13 | measured, 2 wrong |
| T R | tag 0 gives the map | 0 | live |
| T R | tag 0 gives the map's tail, tag 1 another list | -3 | d6b |
| T D | deadline is field `tag` of [poster, deadline] | +35 or more | counted |
| T B | tag gives the start | 0 | live |
| F K, F V | payment's datum slot | 0 | live |
| F R | tag picks the path, both lists must be empty: `p-tag` | +21 | measured |
| F R | the list picks the path: `UNSAFE-p-list` | 0, 10,175.08 | measured, lets out 212: refunds with fields. Closed: `p-list-fs`, +23 |
| F D, F B | no fields picks the refund | 0 | live |
| K V | payment's own tag | 0 | live |
| K R | pick opens the winner's address: e-sign's `pick`; on the map's tail, `pk1` | -1 / +12 | measured |
| P R | poster's key only from a map with one entry | -3 | d6b |
| P D | false right on both | in d6b | |
| R D | full list gives the deadline, empty one the key | in d6b | |
| R B | the same with the start in the list | +13 | counted: the start needs a list made for it |
| R V | `(case tail error tag)` as the payment's tag | +8 or more on d6b | counted; the empty tail itself is a list of pairs, #constrData refuses it |
| V B | "no datum" from the time bound | -8 to -31 | wrong for awards with a start |
| V U, S U, P U, D B, D U | the shared openings | 0 | live |
Impossible or empty: S F, S K, S V (different lists, and a signer is a bare key), F P, F U, K P (an unequal credential isn't yet a key), K D, K B, K U, P V, P B, R U, T U, V D, B U.
**The one good group is T P R D, d6b.** T F R is the next, `UNSAFE-p-list`, and only lacks "a refund has no field": it needs that for nothing.

## "No datum" (9ee18e's lead)
- On d6b the same swap gives `UNSAFE-d6b-n4`, 10,129.36, 1,452 bits, and `UNSAFE-d6b-n3`, 9,990.44, 1,429 bits (131 and 182 wrong). The value that is always `Constr 0 []`, with the proof that nothing follows the winner, may then cost **38 bits** and 50 more run, not 35.
- I know no such value. `[#constrData A B]` with two names is 43, and a name for `[#constrData kt]` costs 5. Proving "nothing follows" by its own `case` is 23, which leaves 15, a bare name.
- Payment compared without building it: each half then needs its own test (9ee18e's g1, +96). Nothing better found.

## Other forms of d6b (measured, all right unless UNSAFE)
| File | Price | Bits | Run | |
|---|---|---|---|---|
| d6a | 10,185.06 | 1,463 | 2,045.1 | tail by `case` on the map |
| d6b-n | 10,202.78 | 1,459 | 2,062.8 | `(\ _ #headList)` named |
| d6i | 10,233.47 | 1,457 | 2,093.5 | `(\ d _ [#unIData d])` named, for deadline and start. Lacks 2 bits and 16.5 of run |
| d6i-n | 10,254.24 | 1,463 | 2,114.2 | both named |
| d-null | 10,236.99 | 1,470 | 2,053.0 | `#nullList` for tag 1 |
| t-garb-tag | 10,383.96 | 1,493 | 2,068.0 | one redeemer by a half-applied #lookupCoin in the wrong branch (11 bits, fails only when used) |
| UNSAFE-d-single | 9,934.20 | 1,422 | 2,014.2 | d6b without "one redeemer": 366 wrong. A repair may cost 33 bits and 62.8 of run, or 25 and 106.8; d6b's costs 38 |
Counted floor for "one redeemer" through the map's tail: 34 bits (#unMapData 15, #tailList 19) before the list is asked anything.

## Machine
refill (repaired tool), d6b under 10,173.7: whole parts 12 to 60 bits, 95 of 95 complete; one piece kept 12 to 44, 141 of 144: nothing.
moves.sh, 60 s each, width 60, slack 130: d6b nothing cheaper; d6i went to 10,212.70 at 1,460 bits (start through the opener, nothing named). Both stopped on time, not finished.
d6b with two pieces kept, 12 to 40: 123 of 127, nothing. moves on d6a (60 s): only goes to d6b, 10,182.00.
Repair of UNSAFE-d-single under 10,173.0 (slack 13): whole parts 4 to 44, 103 of 103; one kept 4 to 36, 159 of 164: nothing. No control was run on it (d6b's own repair coming back at a higher limit), and it changes one place only. `r-single-0 4 44.txt` is empty, from a call with broken options.

## What would have to change
- d6b: 5 bits anywhere at under 35 of run. The rows of e-rows that lower the bits (N -1, first field -4, opener by #sndPair -3) cost 21 to 97 of run, so none is enough alone or together.
- Opener by #dropList is 5 bits less and cheap to run. It would win here if our own reference weren't lost with it; getting that back costs 39 or more.

## Not checked
verify.sh, full check, batch budgets, other purposes run as programs, for every file here. The counted cells: one of my counts was 15 bits off until I built it (the drop on the credential's tag).

## Files
UNSAFE-start-open-d.src is a broken build, not a program. gen.py, v2.py to v6.py write everything; pp.py prints bits, run and the two paths.
