# Q2: the only-one-lock check (nothing beat 12,856)

The check costs 180 bits plus 30.3 steps: 1,255 lovelace. With it removed (UNSAFE, pricing only) the record's design is 11,601, so this
check alone can't reach 10,000. 123 of the 180 bits are the comparison of the two credentials. The flag `c` pays for itself: it also picks
the return value and rejects extra redeemer fields.

- Best variant `unit-scrutinee.src`, 12,858: `(case (case c E unit) z)`, 2 bits smaller, 0 differences in redeem, marker, grid, 20,000 fuzz.
  Worth adding if about 6 more bits are saved elsewhere.
- Clean but dearer: scan after own input 13,441; first-with-this-credential as the key 14,138; two passes 14,468; state change 14,028 (no grid).
- Unsafe as built: `poison-v`, `handler-arg`, `both-sides-key`. If `find` returns the matched output, `datum` is not a safe underpaid marker.
- Unsound: whole addresses (staking halves differ), the redeemers map (holds no script hash), relying on sorted order.
- Route left: a comparison harmless for signers and outputs, so no flag. About 31 bits, but it needs a cheap exactly-one-field check.

The prices above are for the hash-only design. "0 differences" there didn't cover awards to a script with the poster's hash bytes.

Exact design: the check costs the same (1,255). Best variant `exact-list-unit.src`, 13,159, 1771 bits, against 13,157 at 1773-1775 bits:
0 differences in samekey, marker, redeem, ledger, grid and 20,000 fuzz; judge not run. Four more bits saved at the same run time drops a
byte, about 13,115. Files: `candidates/r2-onelock/`.
