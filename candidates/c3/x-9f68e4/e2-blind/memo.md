# E2-blind: an escrow designed without one comparison against the expected output

**Verdict: loses.** The best exact-looking program is `v4a.src`, 10,754.15 before rounding, 465.58 above 10,288.57. No layout that avoids building the expected output record comes near it.

**The constraint was met late.** v2a to v4a all build the record. I first dismissed the alternatives by hand counts, and built and measured the four (n1 to n4) only afterwards. They sit on v3b's frame, so they differ in the award check, not in everything.

| File | Before rounding | Bits | Steps' price | What it is, and the part to blame |
|---|---|---|---|---|
| v2a | 11,675.21 | 1,717 | 2,127 | opener `O k d`, one eq loop, own loop for the inputs |
| v2b | 11,325.15 | 1,639 | | one loop `F p l` for three lists; the redeemer count's empty list doubles as "true" |
| v2c | 11,137.37 | 1,585 | 2,293 | `[None]` taken from the time range (below) |
| v3a | 10,859.51 | 1,567 | 2,148 | dispatch on the redeemer's tag; winner's tag folded into the record |
| v3b | 10,757.20 | 1,548 | 2,133 | dispatch on the redeemer's fields; fields read by `(\_ #headList)` |
| v3c | 10,761.12 | 1,547 | | v3b with the winner read from the list and not named |
| **v4a** | **10,754.15** | 1,545 | | v3b with `F l rest p`, so `case list F` calls it |
| n1 | 11,296.23 | 1,631 | 2,232 | no record: address, then the output's tail as one list. Second equality, two #listData |
| n2 | 11,959.47 | 1,742 | 2,280 | no record: redeemer rebuilt from the output's address, datum tag and script fields. Taking the output apart |
| n3 | 12,473.64 | 1,810 | 2,398 | no record: our address, datum and script put into the output, compared with what we spent. Three equalities |
| n4 | 12,096.33 | 1,770 | 2,240 | no record: for each output, find our input and compare values. An extra loop, two equalities |

Prices, bits and wrong answers are measured (`moves.sh --check`, 0 wrong of 14,046 for every file).

## Worth keeping
- **`[None]` for nothing.** A lower bound's closing flag is `True` = `Constr 1 []` = `None`, so the tail of the lower bound's fields is the list `[None]`. It saved 54 bits net. NOT CONFIRMED: that the ledger always writes True there is from memory. It decides exactness for v2c and everything after it.
- `[tail (unMap redeemers)]` as the value of a successful test: nil picks branch 1, anything else fails.
- `constrData tag n` as NoDatum, inside an outer `constrData tag`, forces tag 0 and exactly one field.

## Counted by hand only
Opener that checks tags; opener giving two fields at once (+67 bits); a path interpreter (~900 bits); a loop that returns what it found (+33); a tag-carrying opener.

## Not checked
- The full judge and `keep.sh` weren't run: nothing is below the best.
- `verify.sh`: v4a passes every quick check. It was queued for n1 and n4 but I stopped it before it ran: both lose by over 1,000. n4 walks the inputs again for each output that pays the winner, so its budget on long lists is doubtful.
- `moves.sh`, 250 s each on v3b and v4a: nothing cheaper. Not a proper control, but the same tool took v2c from 11,137.4 to 10,831.4 in 200 s, so it does find things on this frame.
- v2a, v2b, v2c, v3a, v3b, v3c, n1, n2, n3: `--check` only.

## What would have to change
85 bits at v4a's step count. Names cost the most: about 50 variables at 12 bits. The gap needs a layout with fewer names, not cheaper pieces.
