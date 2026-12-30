# Encoding, builtins and `case` at protocol version 11 (r2-internals, 2026-12-28)

Nothing beat 12,856. Sources: plutus master f239a9a (not a release tag) and the judge's Scalus 1.5.0. Node behaviour is read from source, not run.

- Encoding: no slack. The final filler is compulsory; early, missing or zero fillers and trailing bytes are refused. The second `$` always costs 24 bits.
- Builtins: V3 has flat tags 0-100. 101-105 are PV12. Arrays cost 34 bits an access against 26 to open a list cell. `valueContains` also
  demands the lock's tokens, so it is unsafe. `red` is a safe underpaid marker (a redeemer can't equal the winner inside it).
- `case`: bool takes 1-2 branches, unit exactly 1, list 1-2, pair exactly 1, integer any number. A branch can be a bare or partial builtin.
  `case` on Data needs PV12 and program 1.2.0; there `case x #headList` would replace f0's body (37 bits against 56). Useful for a later round.
- V3 must return exactly `unit`. `(case B unit)` is already minimal.
- lab/uplc.py matches Scalus on mem, cpu and verdict (16 priced contexts, 6,000 fuzz runs), except that `unValueData` accepts malformed values
  (zero, empty, unsorted, long keys). Matters only for designs that build Values or feed it other Data.
- Judge gap, no advantage: Scalus runs program version 1.2.0 at PV11, which the node source allows only from PV12. Not used by us; not reported yet.
- `quad.src`: own input must be the first with its credential, no flag. 1696 bits but 495 steps, 14,030; 0 differences in redeem, marker, grid, fuzz.
- `noflag.src` is unsafe: `datum` as marker with the output returned whole.

Files: `candidates/r2-internals/`; `vm.mjs` runs a script on the judge's own evaluator in about a second.
