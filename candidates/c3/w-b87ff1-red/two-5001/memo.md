# Attack on two-of-three 5001c (31 December)
**No hole for the described datum (three different key hashes) beyond the known batch gap. That gap is wider than "68 locks, 26 signers".**
sha256 of t.hex without newline: f8ba0e752d43c2c01da3706338e6e22f3ae1e577431ebc285ba4623004eac9ee

`attack.py answers P N`, `attack.py mutants`, `attack.py budget`, `frontier.py` (outputs beside them).

## Answers
22,967 contexts, all on engine.py and scalus (same verdict and cost). A ledger can make 20,998: 14,354 with the described datum or none (4,959 open, **0 differences**) and 6,644 with another datum. 1,969 are impossible.

Differences a ledger can make, all outside the described datum, and the same as best-5116 on every context:
- **Repeated keys (914): theirs opens, ours refuses.** [a,a,b] signed by a alone; [a,a,a] can never be opened with ours. rules.js `fits` demands three different keys.
- **An element that isn't bytes (36): ours opens, theirs refuses.** [a,b,1] signed by a and b: ours stops before reading the 1.
- Empty, one, two, four or more different keys, odd lengths, not a list, no datum: agree.

Impossible contexts only: a signer listed twice counts twice in ours; `Constr 0 [Some keys]` and `Constr 2 [x, y, Some keys]` as purpose open.

## The one route to unit
- Keys: info, dropList tag, head, the option's fields, head, unListData. Mint leaves [policy], bytes, so unConstrData fails; withdraw, certificate, vote and proposal leave []; None has no fields. All fail.
- `v7` takes a signer and the rest. Equal: it returns the rest. Not equal: next key. No keys left: the next signer with all keys again. No signers left: `case` on nil with one branch, a failure.
- `unit` appears once and gets its argument only after `v7` has returned twice. The second search starts after the first hit, so one signer can't count twice: two different signers, each equal to a key.

## Mutants: 32 of 35 caught by described contexts
Not caught: "second field of anything" as purpose and "option tag checked too" (differ only on impossible contexts); equalsData for equalsByteString (differs only when an element of the datum isn't bytes).

## Budget (16.5M mem, 10G cpu)
- One lock, 2 to 252 signers, ours never dearer in the worst arrangement: at 252, 2,338,903 mem and 522,355,648 cpu (theirs 2,398,739 and 693,386,266).
- 12 locks with 12 signers: at most 7.9% of mem, 2.9% of cpu.
- Known gap, whole transactions that fit 16,384 bytes, run on scalus (all runs open, totals added): fewest locks 16 with 112 signers (ours 16,544,528 mem, theirs 14,641,904); 69 with 26 (16,500,453 against 13,902,051); fewest signers 130 locks with 14.

## Not covered
A real node or serialiser (sizes come from batch.py's formula); foreign scripts in the same transaction; locks with different datums in one batch; the gap search tries four pairs of places for each size; no exhaustive proof.
