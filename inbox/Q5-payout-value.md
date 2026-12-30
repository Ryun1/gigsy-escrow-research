# Q5: payout, lovelace, self-award and refund checks (refuted within the range measured)

Nothing beat 12,856. Prices from `lab/cost.py`; the official judge was not run, as nothing was cheaper.

What each check costs in the record (price if deleted; UNSAFE, pricing only): lovelace 1,825; only-one-lock 1,255; signature 686;
refund time 660; self-award 448. Together about 4,900, leaving about 7,980 for the skeleton. So 10,000 needs a smaller skeleton as well.

- `small-215.src` 12,908 (1702 bits, +20 steps); `[f0 [f0 x]]` shared 12,874. Both slower than they are smaller.
- `valueContains` in place of lookupCoin and the comparison: 12,265 but UNSAFE, it demands the lock's tokens (1,012 differences in 15,000).
  Made exact by cutting the lock's value to its ADA entry: `vc-strip.src`, 12,918, 0 differences in redeem, marker, grid, 20,000 fuzz and
  15,000 token transactions. The cut costs 97 bits; about 40 fewer would make a record. This builtin was priced in the agent's own lab copy.
- Unsafe: `red` as marker with f0 outside the case (12,779, pays nobody); moving self-award into the signer search as a rejecting key.
- Sweep of 64 rewrite combinations over every legal let order: the record is the minimum.

Files: `candidates/r2-value/` (`tokens.py` is a token test).
