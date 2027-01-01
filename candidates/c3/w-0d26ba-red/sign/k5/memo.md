# Attack on two-of-three 5,089 and 5,087, and secret 2,234 (red team, 30 December)

**No hole found in any of the three.** `attack5.py` (P=5087 for the other opening), `secret2234.py`; outputs beside them. The context builders are in ../attack.py.

## two-of-three: the trace
s = the signers' field. g = `\ x m z`: key x, keys after it m, what to do after a miss z. h = `\ y n h`: signer y, signers after it n, itself.
- The key equals a signer: g answers m. No signer left: `[(case m z) h]`, so z gets the next key, the keys after it, and this h. No key left: fails. No signers at all: `(case [] h)` fails.
- Both phases start with z = g. First phase, keys k1 k2 k3: k1 signs, [k2, k3]; else g k2 [k3] h1: k2 signs, [k3]; else endless. Second phase on [k2, k3] or [k3]: a hit answers a list and `(\ _ unit)` makes it unit; a miss of k2 goes to g k3 [] h'; a miss of the last key fails, `case []` has no second branch.
- So: k1+k2, k1+k3, k2+k3 and all three open; only k1 or only k2 fails; only k3 or none is endless (none and no signers at all: fails).

**The endless run.** Turn i (from 0): g k2 [k3] h_(i+1): every signer against k2, all false. Then the h's made in earlier turns each get k3 as a "signer" with none after it: k3 against k2 (i times), then k3 against k1 (h1), all false for three different keys; h1's z is g, so g k2 [k3] again. The only way out with a value is a true comparison, and every comparison is one of those three kinds. No turn can reach a failure either: m is [k2, k3] or [k3], never empty. The state differs only in the chain of closures, one longer a turn; no value grows. The comparison log agrees over 3,000,000 steps for 1, 2, 7, 100 signers with k3 signing or not. The organiser's never opens these: at most one key has signed.

Repeated keys can end the run (the comparison with k3 is then true), but the second phase still has to find a key that signed. Not the described datum.

**Purposes.** `#dropList` by info's tag: mint [policy], bytes, unConstrData fails; withdraw, certificate, vote, proposal []; None has no fields. All of that is evaluated before g is first called, and no possible context but a spend reached a single comparison.

**5,087** is 5,089 with `(\ a b b)` for the context's dropList: the same bytes when that one change is made to the source. The context's tag is always 0, and dropList 0 is the whole list.

**Budget.** For all 24 orders and opening subsets, the base cost and the cost of a stranger in each of the 4 gaps are all below theirs (at most 56.4% mem, 37.8% cpu), and cost is linear. So no batch or mix, foreign scripts included, fits theirs and not ours. batch_row.py is right but tries one datum order, never three signing, never strangers after the last signer.

| | contexts | possible | theirs opens | holes | mutants |
|---|---|---|---|---|---|
| 5,089 and 5,087, each | 9,870 | 9,004 | 3,066 | 0 | 10 of 11 |
| secret 2,234 | 15,375 | 12,517 | 80 | 0 | 8 of 8, 2 more the same on a ledger |

Missed: "info's last field, whatever the purpose": a certificate, vote, proposal or withdrawal has a credential, bytes or a number where a list is needed, so it's the same program on a ledger. Secret's first/last field mutants only show with a 32-byte script hash, which doesn't exist (28 bytes). Mutants ran in engine.py on every fifth context.

## Not covered
A real node; eras after Conway; several locks judged as one transaction; 5,089's "compares nothing" count (measured on 5,087 only, the same program on every tag 0 context).
Files named *-first.out and *-crash.out are stopped or failed runs, 5089-purposes.out and 5089-first.out too.

All 1,477 endless runs also ran on scalus to the whole budget, for both openings (5087-allend.out, 5089-allend.out): none opened.
