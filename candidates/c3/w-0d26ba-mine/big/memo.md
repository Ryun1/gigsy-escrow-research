# Rivals' counters and escrows taken apart (30 December 2026)

Nothing under our best. Ours stay counter 7,936.97 and escrow 10,288.57 (unrounded: 44 x bytes + 0.0577 mem + 0.0000721 cpu).
`pr.py CONTRACT FILES` gives unrounded prices with each scored run apart, `chk.sh` runs moves.sh --check on several, `parts.py` splits bits into helpers and the rest, `gen1.py` to `gen3.py` build the transplants.
T = redeemer's tag, K = winner's credential tag, F = leftover redeemer fields empty.

## Counter
| Entry | Price | Bits: opener, search, rest | Run | What it does |
|---|---|---|---|---|
| ours, best-7937 | 7,936.97 | 79, 253, 623 | 2,349.0 | search takes the record, opener inside it, hands on key's other fields and continues with a continuation |
| ramosn 18:47 | 9,400.31 | 79, 318, 787 (+15 headList) | 2,448.3 | search returns `\k -> .. k (delayed search of the tail)`; a miss gives delayed unit |
| tom 19:04 | 9,250.00 | 79, 298, 787 (+15) | 2,386.0 | the same, elements go straight to the opener: 20 bits less |
| ramosn 19:16 | 9,070.48 | 74, 298, 759 (+15) | 2,382.5 | opener drops by the tag (5 bits less); datum tag unchecked; purpose tag 1 is the "+1" |
| tom 19:18 | 8,764.97 | 79, 298, 702 (+15) | 2,385.0 | purpose tag unchecked, `(case [#tailList ctxrest] [O (\ own opt _ ..` for info |
| tom 19:32 | 8,557.45 | 79, 298, 665 (+15) | 2,353.4 | `(case [#subtractInteger new old] error X)` |
| iamwilco 19:32 | 8,847.48 | 79, 241, 783 | 2,467.5 | finder returns `constr 0 [other fields, rest]` or `constr 1`; same subtraction |
| Ennyw 19:13 | 9,126.81 | 79, none, 1,105 (+15) | 2,218.8 | two loops written out: 244 bits more than ours, 130 of run less |
All use the same one-redeemer check as ours. Every trick here was in BLOCKS.md or the counter memo: subtraction as an index, no datum tag check, a function as "found", opener inside the search.

Transplants, both 0 wrong of 10,002:
- `c-tail-info` 8,089.63, 1,020 bits, run 2,369.6: info by `(case [#tailList q] W)`. The search needs a `_` and our second use must push a `nil`.
- `c-drop` 8,152.54, 1,046 bits, run 2,300.5: ramosn's opener. Info (tag 1) and the new datum (tag 2) must be opened by hand: 51 bits for 48 of run.
The suspended tail, on its own, wasn't transplanted: it lives in a search 45 bits larger than ours.

## Escrow
| Entry | Price | Bits | Award, refund run | Steps |
|---|---|---|---|---|
| ours, best-10289 (m1) | 10,288.57 | 1,471 | 2,679.4, 1,529.8 | 248.5 |
| Ennyw (WRONG) | 10,222.60 | 1,469 | 2,647.9, 1,429.3 | 239 |
| tom | 10,317.52 | 1,487 | 2,661.8, 1,429.3 | 240 |
| iamwilco | 10,450.83 | 1,527 | 2,433.9, 1,483.7 | 228.5 |
Search (185) and opener (79) are the same size in all four. The decoded .src of iamwilco writes its constant 9f..ff; the posted bytes have 82.. (1,527 bits, not 1,535): `iamwilco-10451.src` here gives the posted bytes.

**Ennyw**: map opened first, redeemer's fields decide award or refund, T in the payment's constructor, `constrData K F` as its datum. K = 1 with a 32-byte F is a datum hash: the hole.
**tom**: the same program with `(case K T)` as the constructor: one slot proves both tags, 18 bits and 2 award steps. Same price, bits and runs as our m4.
**iamwilco**: T by dispatch, K in the constructor, F by `(case F error AWARD)`; the award hands back `#tailList`, the refund `(\ _ fields)`, both applied to the map, one last case wants []. Payment's last two fields are a constant, so only the refund opens the range. It is our rc-c (10,415.60, 1,519 bits) with F by its own case instead of `#chooseList`: 8 bits more, 8.8 of run less.

Where iamwilco's 20 steps go against ours: the award runs 245.5 less, the refund 46.1 less, averaging 145.7. The cost is 56 bits, 7 bytes, 308. The movable part, opening the range only for the refund, is m1-range (escrow/w-0d26ba/memo.md): 10,385 with 24 bits more.
Where tom's 8.5 go: 100.5 less on the refund, 17.6 on the award, 59 on average, for 16 bits (88).

### The price of proving T, K and F, in one skeleton
o1-trap (1,466 bits, run 2,035.54, 10,219.54) proves K, and T and F only together: T = 1 with a hash, or 2 with a datum, gets through.
| Way | File | Bits over o1 | Run over o1 | Price |
|---|---|---|---|---|
| K by `#dropList`, T in the constructor, T and F in the datum | g1aa (= a1) | +15 | +11.3 | 10,318.79 |
| the same, map first (Ennyw's order) | t-ennyw-a1 | +18 | +14.3 | 10,321.84 |
| `(case K T)` in the constructor, F in the datum (tom) | t-tom-o1 | +18 | +6.9 | **10,314.46**, ties m5 |
| T by dispatch, K in the constructor, F by its own case (iamwilco) | t-iam-o1 | +41 | +13.9 | 10,453.39 |
| m1 | best-10289 | +5 | +69.0 | 10,288.57 |
To beat m1 from o1: 5 bits with under 69.0 of run, or 13 bits with under 25.0.
Others: `t-iam-early` 10,446.60 (1,500 bits), iamwilco's F check on early-w. `t-tom-rcb` 10,415.60 (1,514 bits), `(case K T)` in rc-b: a bit less than rc-b at the same steps, which I put down to the constant's padding.
All transplants 0 wrong of 14,046. None is under m1, so none went to verify.sh or keep.sh.

### Counted, not built
- `(case T A R)` once and the credential's own tag for the second dispatch in x18/UNSAFE-d1 (0 on an award, 1 on a refund; a script winner's hash then fails as a number): +36, 1,490 bits. Sound as far as I can see, but too large.
- Both paths returning their bool (`(case X unit)`): saves 41, but the map's tail, T = 1 and the refund's empty fields then each need proof: about +23 net.
- `false` in the own-input test replaced by T: 1 bit, no steps, but it proves T only if another input comes before ours. Not exact.
- winner's stake list or the range's upper bound as `#chooseList`'s refused third value: they arrive in the wrong order; 16 to 20 bits to fix.

## Holes
- Ennyw 10,223: reproduced. Redeemer `Constr 0 [script address, 32-byte hash]`, output to that script with that datum hash: Ennyw's allows, the organiser's refuses. fast.sh 11 let out, trap2, witness ("script + hash") and hostile (2) fail. verify-ennyw-10223.txt.
- tom 10,318 and iamwilco 10,451: all eight checks of verify.sh pass, that same transaction refused as in the organiser's (trap2, witness). None found.
- Counters: `counter/w-0d26ba/attack.py`, 117 transactions, all entries in subs/counter at the time: no difference from the organiser's.

## Not checked
any.sh and the judge on any rival or transplant; signers batches beyond verify.sh's; moves.sh --check can't read ramosn's and tom's counters (force and delay), so those had attack.py only. Step counts are per program, not per part. No machine search.
