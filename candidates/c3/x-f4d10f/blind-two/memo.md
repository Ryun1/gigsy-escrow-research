# Blind design: two-of-three

All files come from `gen.py` (hand-written bodies on a shared header). `-bs` compares bytes, no suffix compares Data.
`-snd` opens the transaction with sndPair (3 bits less, +15). `-hd` reads the keys with headList inside the loop (7 bits less, +30).
`-inl` has no shared header function. Prices are from `c3.py price`. The organiser's contract is 14,370.

## Shared header
- `v = \x f. unConstrData(head(tail f))` is used directly as a `case` branch, twice:
  `case (case (case args v) v) ..` goes arguments -> script info -> optional datum. It fits both times because the
  wanted item is the second in both lists, whether the first came from a list case or is a pair's tag.
  It saves about 22 bits; without it (`fun-inl-bs`) the price is 5,679 against 5,640.
- Eta: `case signers (\s INNER)`, where INNER evaluates to a function that takes the tail. The tail is never named,
  so "next signer" is just `[f f]` and "hit" is just `c`.

## Counting schemes
| file | outside list | how the count is held | price | why |
|---|---|---|---|---|
| fun-bs-snd-hd | signers | a function: a hit returns the next state c; start is r (r (\_ unit)) | **5,594** | shortest; a hit is one variable |
| thunk-bs-hd | signers | not held: a hit returns a delayed "the rest has a hit too", forced once at the start | **5,598** | 4 bits longer, 4 steps fewer |
| fc-bs-hd | signers | as fun, but c is a parameter of the recursion | 5,628 | 12 bits longer, 6 steps fewer |
| stack-bs-snd-hd | signers | on the argument stack: a hit takes the next argument off it | 5,682 | a miss needs no count, but a hit costs more |
| any | signers | one generic "any" walker, nested in itself, with equalsData partly applied | 5,804 | fewest bits before trimming (725), but 30 more steps than fun |
| swap-bs | keys | as fun, lists swapped | 5,829 | 4.33 comparisons instead of 4, and the signers need a binding |
| unroll | signers | as fun, the three keys written out | 5,902 | 26 fewer steps, 82 more bits |
| bool / bool-bs | signers | a bool | 5,914 | "next signer" is written twice |
| sum-bs | signers | a number: hits added up, then case with two failing branches | 6,025 | final test and integer constants cost bits |
| miss-bs | keys | a bool for misses; `case true` with one branch fails on the 2nd miss | 6,033 | must look at all three keys |
| budget-bs | keys | a list used up: each miss takes the tail of a one-item list (the datum's own fields) | 6,048 | same |
| flat | both in one loop | a function | 6,766 | the whole state is passed at every step |
| fun2, thunk2 | signers | inner walker takes the whole list | 5,652+ | 2 more bits and more steps |

All of these give 0 wrong answers of 10,003 in moves.sh --check (every fun*, fun2* and fc* form too), except thunk* and thunk2*:
that tool refuses force/delay, so of those only thunk-bs-hd is checked (by any.sh). The other thunk files were only priced.

## Full check (any.sh)
`any.sh two-of-three fun-bs-snd-hd.src thunk-bs-hd.src`: exit 0. Both: ok on the judge plus 3 extra seeds, and all 7,410 other uses refused.
`fun-bs` (5,640) also exits 0.

## Why it's exact
- A hit is one signer equal to one key. Keys differ and signers don't repeat, so two hits are two different keys.
  After a hit the walk goes on from the next signer; after a miss with all keys it does too. Running out of signers
  has no branch, so it fails. The second hit gives unit. Length and extra signers don't matter.
- Other purposes: a mint has one field, so the second item is missing. A withdrawal and a vote too. A certificate's or
  proposal's first field is never a list, so unListData fails. If there are no signers it fails earlier.
  No datum: the optional is empty, so headList fails. The redeemer is never read.

## Didn't work on paper (not built)
- Building a Value from the keys for lookupCoin: needs a fold or three inserts, dearer than four comparisons.
- Searching only the remaining keys after a hit: 2.67 comparisons instead of 4, but wrong for an unsorted datum.
- One recursion for both walks through the nil branch: about 50 or more bits longer by count.

## Seen outside the brief
Lines 45-80 of lab/uplc.py (to fix a notation error with force/delay), and the names, not the contents, of folders in
candidates/c3 and of a few files in a process list. No other design was opened.
