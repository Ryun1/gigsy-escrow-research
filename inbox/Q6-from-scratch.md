# Q6: from-scratch redesign, and is 10,000 reachable? (refuted within the range measured)

Seven skeletons that differ in kind from the record. Best 13,270 hash-only / 13,541 exact (`s7`), then a lazy right fold at 13,391 / 13,681.
None beat the record (12,856) or the best exact entry (13,157). Prices from `lab/cost.py`; the judge was not run.

Floor estimate (counted by hand, not a proof): one shared loop, one pair of accessors, each job's own expression once, almost no glue comes to
about 11,100 hash-only or 11,300 exact. 10,000 is about 1,100 below that; 11,000 is implausible; 12,000 has no known route. A new builtin
trick for the one-lock or lovelace check would lower the estimate.

Price with a job deleted (UNSAFE, hash-only): self-award 12,408; deadline 12,196; signature 12,170; one-lock 11,525; lovelace 11,031;
one-lock and lovelace 9,421.

- s7's idea: a missed element can't equal the found one, so with an identity key the duplicate check needs no flag. It loses because the
  exactly-one-field check then costs about 67 bits.
- `s7-vacuous-exact-best.src` and `s1-foldr-exact-best.src`: 0 differences in samekey, marker, ledger, redeem, grid and 20,000 fuzz.
- Hash-only s2 to s6 had no grid or ledger run; exact s2 to s4 and the final hash-only s7 are priced only.

Files: `candidates/r2-scratch/` (`deletion.py`, `jobs.py`).
