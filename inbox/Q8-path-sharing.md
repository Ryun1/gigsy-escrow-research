# Q8: sharing values between the refund and award paths

Refuted. `candidates/lead-b/sweep.py` priced 9,216 valid variants of the 217-byte entry with exact bits and steps: refund fallback
(purpose, range, the lock's own output), context opening, shared lovelace, double-f0 and headList helpers, three forms of f1, packed
lets, every allowed let order. The 217-byte entry (1,719 bits, 12,856) is the optimum.

- The refund fallback can be `range` or the lock's own output safely. `range` costs the same as `purpose`; own output saves nothing,
  because its let replaces the `funded` let bit for bit.
- Smallest: 1,694 bits, 12,915. Fastest: 3,219 of run time, 12,987.
- The top 14 had 0 differences on a 400-transaction quick suite.
- All prices are hash-only (see `candidates/lead-b/samekey.py`): these variants refuse a script winner with the poster's hash bytes.

By-product: `lab/ledger.py`. `lab/fuzz.py` gives a one-entry redeemers map and empty mint, certificates, withdrawals and reference
inputs, so it passes `candidates/lead-b/UNSAFE-redeemer-count.src` with 0 differences in 4,000; ledger.py finds 323.
