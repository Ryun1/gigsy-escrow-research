# Outside techniques tried on gigsy-217 (r2-web, 2026-12-28)

Nothing beat 12,856. Prices are `lab/cost.py` only; no variant was safety-tested, as none was cheaper.

- Best non-record result: `[f0 [f0 x]]` as one function, 12,874 (-8 bits, +9 steps).
- Hoisting builtins 12,918 and up; grouping lets with `case (constr ..)` 12,937 (saves bits only from 7 independent lets);
  other fixpoints 13,064 to 13,448; continuation instead of the flag 13,439.
- No flag, identity key for signers and outputs: 13,274. An earlier non-matching element never equals the match, so no flag is
  needed, but the "exactly one field" check then costs about 43 bits of its own. Worth revisiting if that gets much cheaper.
- Nested search with no unwinding check: 1696 bits (-23) but +143 steps, 14,024.
- Abstraction search (anti-unification, up to 3 holes, beam not exhaustive) rebuilds the record and finds nothing below it.

Landscape: UPLC-CAPE's smallest entries are compiler output (two_party_escrow 1,040 bytes, Scalus) and use only tricks the record has.
Passes read in Plutus, Pebble, Scalus and OpShin (parts) offered nothing missing. No public forks of the challenge or other entries found.
Not read: Plutarch, Plutuz, Anastasia Labs patterns, SundaeSwap; Aiken's shrinker only by function names.
Code: `candidates/r2-web/`.
