# Q28 (n2-punning): one term fed another job's data

Verdict: refuted, target 12,727 not reached. Best: `candidates/n2-punning/s2-order.src`, **12,769 exact** (218 bytes, 1722 bits, 356 steps). It is
3 bits short of 1719, the next byte. The lead's `orch/final-g.src` (12,755) already contains its trick.
The base came through ramosn's public entry and the clean-room design; credit to both. Files in `candidates/n2-punning/`; "quick" is `check.py`.

## 1. What won: one starter for both walks (`fin.py`, `fin2.py`, on `orch/final-e.src`, 12,816 / 1742 bits)
The inputs walk and the search each began with their own `(\ w (case [#unListData raw] [w w]))`. They now share `each = (\ l raw (case [#unListData raw] [l l]))`.
A match returns `(\ _ unit)`, which eats the leftover argument, so `search` loses `raw _`. -20 bits, +6 steps, -47 lovelace.
`s2-order` with `--full`: 0 differences in grid 97,740, redeem 147,200, marker 567, fuzz 10,000, ledger 8,000, tokens 15,000, datum-as-winner 11,040. Official judge: SAFE on 274, 12,769 (run 716d235257b2).

## 2. Pairs on older bases (all exact, 0 quick differences unless said)
| base | shared job | award | bits against base | file |
|---|---|---|---|---|
| 13,135 | output's value offered as an address; range for purpose | 13,148 | 0 | p1 |
| | purpose as input: f0 f0 f1 is key there, credential here | 13,272 | +8 | p8 |
| | output opened as range, one comparison chosen by tag | 13,297 | +16 | p4 (p5: 13,325) |
| | same with the hole open: accepts redeemer Constr 0 [] | 13,165 | -8 | UNSAFE-p4, 11 diffs |
| | redeemer opened as range | 13,522 | +16 | p3 |
| | purpose, redeemer, datum: "search for my first field" | 13,647 | +40 | p2 |
| | lock check on (purpose, winner) as self-award | 13,526 | +4 | p9, HASH-ONLY |
| | award redeemer as credential / refund redeemer as closed flag | 14,043 / 14,230 | +120 / +112 | p6 / p7 |
| 13,002 ramosn | shared lovelace reader / lock opened around the body | 13,036 / 13,023 | -10 / 0 | r1 / r8 |
| | both / one reader with a continuation | 13,065 / 13,258 | -10 / +14 | r7 / r9 |
| 12,938 clean-room | choose award or refund by field count, return the tag | 12,938 | 0 | q1 |
| | same without the award's tag check: accepts Constr 1 [winner] | 12,836 | -16 | UNSAFE-q6, 7 diffs |
| | signature inside the hit / found lock as a test | 12,938 / 12,945 | 0 / 0 | q2 / q3 |
| | purpose and input opened by one function | 13,106 | +10 | q4 |
| | one double opener | 13,075 | +8 | q5 |
| 12,776 flow/best | signers search returns the lock's credential | 12,776 | 0 | t1 |
r5 and r6 are broken drafts (they fail priced awards). Paper only: payout and refund sharing the integer comparison, about +20; datum against
credential, never equal or hash-only; own datum read from the lock's output, not exact (breaks datum-hash locks).

## 3. Searches
- `pairs.py`: 2,140 same-head pairs of subterms in the 13,135 file, each merged into one function: none saves a bit.
- `learn.py`: beam search over what to share, blind to scope: a guide, not a proof. It found only sharing already known.
- `swap.py`: every in-scope value, `[v w]`, some builtins and constants (with `--own`, the file's own subterms) in the place of every subterm. No valid
  smaller swap on the 13,135 file or ramosn's. Time limit hit on r1 (194 of 224 places), r8 (108 of 225), the 12,938 file (108 of 230), t1 (100 of 226).
- `close.py` on UNSAFE-q6: 17,497 replacements naming the tag, none closes the hole; it hit its time limit, so this is partial.
- `scope.py`: 13,200 let orders and scopes of `s2-order`; 1722 is the least, so the padding is used up and 3 real bits are needed.
- Tool fault: `candidates/auto/core.py` lets `case` on unit have two branches; the real machine allows one. `false -> unit` is a false lead (p10).

## Why the rest loses
A shared function costs 8 bits to bind, 4 a parameter and 16 a use, while most repeated reads are 16-bit calls already. Award/refund and the field
count are two facts: each shape that tests only one leaves a hole, and closing it cost at least what was saved. The starter won because it was 65 bits, twice.

Open: 3 bits off `s2-order` at equal run time, or 7 off `final-g`. Scratch: `tmp.src`, `t-*`, `UNSAFE-t-ins`.
