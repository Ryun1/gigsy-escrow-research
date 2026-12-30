# Q23: exact entry at 223 bytes, 13,135 lovelace

`candidates/exact-223.src`. Not posted. Not a record while 12,856 stands (needs 12,727); 22 under the exact 13,157 entry posted at 18:20 UTC.

From `candidates/r2-ledger/exact-red.src` (1,775 bits):
- Constr 0 [creator] takes its 0 from the transaction's own tag, already bound where 217 wrote `_`: 12 bits, against 18 for a literal 0.
  Same trick as in `candidates/n1-object/v12-exact-lov-first.src`; what is new is the combination.
- The one-lock check as `(case (case c E unit) z)`, from Q2: 2 bits fewer.
- 1,767 bits, exactly one byte lower. Best of 16,128 variants (`candidates/lead-b/zero.py`).

`red` must stay the underpaid marker. With `datum`, an award naming the lock's own datum goes through unpaid.

Checked: official judge SAFE on 274; 0 differences on fuzz, samekey 144, datumwinner 11,040, marker 567, ledger 8,000, redeem 147,200 and
grid 97,740 (`candidates/lead-b/checkall.sh`). Next byte needs 8 more bits at the same run time.
