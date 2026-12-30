# What drives the cost

- 44 lovelace a byte (5.5 a bit), about 6.9 a machine step (100 mem + 16,000 cpu). One bit is worth 0.8 steps.
- `equalsData` is about 65 lovelace plus 2 per unit of size: 4-6 calls an award.
- The score averages 6 awards with the lock first and last of two inputs. Refund steps are free; refund bytes are not.
- Flat: var 12 bits, lam/app/force/delay/error 4, builtin 11, case 4+1 a branch+1, constr 12+1 a field+1, small int 18.
  A bytestring constant aligns to a byte, so order of lets changes the size.
- `lab/cost.py` matches the judge exactly (checked on 7 entries and the real contract). `lab/fuzz.py` compares whole
  transactions, because one refused lock refuses the transaction.

# Where the record (224 bytes, 13,295) stands

`candidates/record-224.src` rebuilds iamwilco's entry byte for byte. One `find` does inputs, signers and outputs. The
only-one-lock check runs as the recursion unwinds and costs about 213 bits.
Verdicts on ideas live in the queue (`docs/log/Hypothesis Queue.md`).

# After Q1 (2026-12-28)

Record 13,053 is ours (`candidates/gigsy-221.src`). `candidates/gigsy-219.src` is 12,944 with the flag as a boolean: safe,
not posted, 22 short of the next record (12,922). Hand sweep (`candidates/hand/sweep.py`), beam and exhaustive search all stop there.

# After the second record (2026-12-28 17:29 UTC)

Record 12,856 is ours (`candidates/gigsy-217.src`, 217 bytes); the next record needs 12,727 or less. The gain came from structure, not
from sweeps: `(case (case tag OUTPUTS TOO_EARLY) (case fields [find ..] purpose))` lets the refund's time check stand in for the
list to search, so refunds need no field check or wrapper. `candidates/select/sweep.py` finds nothing better nearby.

Dead end: `candidates/opener/` (12,903 at best) has `find` open the purpose, datum or redeemer itself. It refuses locks whose datum has
only the poster's key, or an odd tag, which the real contract pays. The judge catches the first. Fixing it costs an estimated
36 bits or more, because the locker controls the datum's shape.
