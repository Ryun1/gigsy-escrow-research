# Designer r: ban = no split on the redeemer's fields, signers not searched first

Sources are `X.m` (named pieces); `sh go.sh X.m` expands them into `X.src`, prices and fast-tests. Measured unless marked (est).

## Exact programs, all of which pass `verify` (its note says the repo's full and judge tests still have to be run)
| file | price | bits | steps | shape |
|---|---|---|---|---|
| e8 | 11,358 | 1550 | 297.8 | best. Ban lifted: signers first, split on the fields |
| b5 | 11,723 | 1607 | 304.8 | best banned: tag case, signers last, the whole action is that search's last argument |
| n3 | 11,876 | 1631 | 307.8 | banned: one search of the inputs outermost for both actions |
| e3 | 11,988 | 1670 | 281.8 | signers first, tag case, "fields of the head" helper instead of continuations |
Also verified: e7b 11,538, b4 11,756, b1 11,765, n1 11,918. Fast test only: e2, e4-e6, e7a, e7c, e9a-c, b2, b3, b6, n2.
Not exact: e1 (a misplaced bracket). t*.src are padding probes, untested. In the first round b1 was the last banned program, e6 (11,547) the first unbanned.

## Parts
- U = `(\ k d (case [#unConstrData d] (\ _ f (case f k))))`, 87 bits with its let. `[U k]` is itself a branch, so openings nest:
  `[U [U k]]` opens a constr, then its first field. The program is `[U [U k]]` waiting for the context, with no lambda for it.
  Unused tails arrive later as extra arguments; three are always `[]`, dropped once by `(\ _ _ _ unit)`.
  With the other small changes, going from e3 to e6 took 94 bits off for 19 more steps.
- L = `(\ p d k ..)`, 194 bits, one search for all three lists; a hit returns k.
- Emptiness checks nearly free: `case []` takes the second branch, as `true` does, so a hit can return a list that must be empty.
  The payment search returns the map's tail; the input search returns the redeemer's leftover fields. Both arrive as waiting arguments.
  If the map's tail isn't empty, the input loop goes on, finds no second equal reference (ledger: they're unique) and fails.
- **Key check with a bare builtin:** `[#headList (case [#unConstrData cred] #dropList)]`. The case passes tag and fields to dropList:
  tag 0 gives the hash, tag 1 drops it and headList fails. A made-up tag or extra fields can't match an output (ledger: address shape).
  It names nothing, and frees the payment's outer tag to prove the redeemer's tag is 0. e6 to e8: -26 bits, -3 steps.

## Organisations (bits, est unless a file is named)
1. e8: helpers 281, opening the context 170, time and signers 142, choice and ending 93, winner 128, inputs 121, payment search 168,
   expected output 240, refund 190, header 24.
2. b5: as 1 with signers last (+32: signers and the tail after them both need names) and a tag case (+18).
3. n3: the tag picks the question asked of each input; a refund's is answered yes by the first input, so it never walks them.
   It saves the final case, but the leftover-fields check loses its free place: +24 on b5 (measured).
4. Refund along the award's winner path (open twice, compare, then branch): +66 to choose the data, refund -35. Not built.
5. A list opener beside U: about -6 bits, +15 steps. Not built.
6. One shared "first field equals x, then go on" test for inputs and outputs: about +100. Not built.
7. A lookup that returns the item: loses both free emptiness checks, about +50. Not built.

## Near miss
UNSAFE-u1, 11,302 (1535 bits): opens the winner twice with U and never sees the credential's tag, so a script winner passes (1,630 wrong).
With e8's field split it would be about 1517 bits (est), so a proof of "Constr 0" in under 33 bits would beat e8. I found none.

## Learned
- 11,000 not reached: e8 needs about 60 fewer bits at the same steps (est). Builtins as branches on the (tag, fields) pair paid best.
- e8 has 2 spare bits; the next byte needs about 3 fewer bits after the constant or 8 fewer before it (est).
- In my context but not used: memory notes and git status naming prices (11,012, 11,038, 11,124, 12,464, 12,588) and file names.
