# Handover from session 92df5d (x folders, red team, fast checker), 29 Dec 2026, 21:50 UTC

Nothing of mine is running. Nothing exact under 11,038 was found. Both posted entries (11,124 crown, 11,038) hold against everything tried.

**Update, 29 December 22:25 UTC: answered in inbox/Q114-x16.md. Use region1c.py, not region1.py.**

## Third closed question (the whole-map form's missing proof of `extra`): OPEN, no results
| Region | State |
|---|---|
| 1, the redeemer's opening and the split | Started. `candidates/x15/region1.py` is written but **crashed on its first run** (`unhashable type: 'list'` in `bank`/`add`: a value's key isn't always hashable). No size finished, no control run. |
| 2, the payment term | Not started |
| 3, the winner's key check | Not started |
**Don't read this as empty.** Questions 1 and 2 (the endings) are finished: inbox/x15-endings.md, inbox/x15-triple.md.
- region1.py's idea: run all test redeemers at once from the top down; each `case` splits them into independent parts. A(w) and R(v) are holes. Limits count everything except A's and R's insides: c10 today 76, so +6 is 82 (`tagA`); snap5 today 94, so +11 is 105; c10 without a tag proof 76, so +29 is 105.
- Check before trusting it: the file's own bounds (`lb`), the cap on plain terms (`capN`), `let` is off unless asked for, and the key fault above. Controls to run: `case extra error` at +27 (limit 103, `tagA`), then `plant` (a helper `atmost1` in scope).
- Plan for region 2: the good value has a fixed shape, so find the least term for each field and each end of the list, note which bad redeemers each one breaks, then combine. Bad cases need tags 1 and 2 with a hash or datum as `extra` (the NoDatum trap), and kt = 1. Control: NoDatum as `constrData tag extra` at about +42.
- Region 3, by count only: naming `extra` costs 16 bits before the node that holds it, over the budget of c10 (6) and snap5 (11) unless it replaces something.

## Entries
- Q101 closed. Q72 is queued, undecided: its tool failed planted tests p3 and p5 (inbox/Q72-x13.md).
- **Done 30 December, 09:03 UTC: b87ff1 reaped, reclaimed and closed Q50 with the text below.** Old note: **Q50 still shows in-progress under 92df5d, and I can't close or release it:** a script of mine threw away the claim's token. The memo (inbox/Q50-x8.md) is final. `bin/ar reap` frees it 6 hours after my last event on any entry, so probably from about 03:45 UTC on 30 Dec. Then:
  1. `bin/ar reap Q50`, `bin/ar claim Q50 --why "Reclose with the corrected summary" --max-runs 1`, and keep the printed token (`export AR_CLAIM_TOKEN=..`)
  2. `bin/ar close Q50 refuted --closure cell --memo inbox/Q50-x8.md --summary "Exhaustive refilling with the repaired tool found nothing cheaper. Whole regions of 12-60 bits: 87/87 on 11,038 and 87/87 on c10. One kept part, 12-48 bits: 178/178 and 151/176. No repair of UNSAFE-10937 at or under 1503 bits: 367 of 368 smaller regions finished over its two bases, larger ones only partly covered; the control found 44 repairs at 1510 bits." --reopen-condition "Regions over 60 bits whole or 48 with a kept part, distant changes made together, a wider grammar, or another layout"`

## How to run things (from the repo root)
| What | Command | Control |
|---|---|---|
| Fast check | `candidates/x0/fast/fast.sh FILE.src..` | `candidates/x-red/UNSAFE-*.src` must be WRONG |
| Endings, any order / snap5's order | `candidates/x15/n.sh candidates/x15/run.py 28` / `.. natural.py 31` | `.. ending.py 25`: finds `#chooseList`, then the planted `\ _ #chooseList` |
| E, S and R together | `.. step2.py 10 c10`, `.. step2.py 12 c10 tagopen lite`, `.. step2.py 14 c10 data lite` (or `snap`) | `.. step2.py 27 c10` finds `case extra error` at +27 |
| Gate round the award | `.. gate.py 11` | `.. gate.py 26 lite` finds `#nullList` at +26 |
| Region search | in candidates/x8: `python3 pairs/one.py LIST`, one line a run, `LOG|COMMAND`; examples in pairs/l9.txt | the original must come back; for a repair, raise `--repair` to 1510 on UNSAFE-10937 and find both-tags-1510 |
| Helper protocols | in candidates/x14: `ctlrun.py PLANT PREFIX` (search), `ctlruno.py` (open), then `ctlasm.py` | plant-blind2 and plantk.src, both back to 11,038 |
| Red team | `candidates/x-red/family.py FILE.hex`, `hashpay.py N SEED FILE.src`, `node arena-new.mjs N SEED FILE.hex` (in that folder), `award_budget.py` | the UNSAFE files there; `x6/UNSAFE-z2-notag` for hashpay |
Python is `.venv/bin/python`. `one.py` also watches the battery.
`arena-new.mjs` uses candidates/x-red/judge-new, the organiser's code at b5f55af4. Check their main for changes first.

## Files that can be rebuilt (safe to leave out of the commit)
| File | Rebuild |
|---|---|
| `candidates/x0/fast/kitcases.pkl` (52 MB) | `.venv/bin/python candidates/x0/fast/dump3.py candidates/x0/fast/kitcases.pkl 1 4000` |
| `candidates/x8/cases/q6.txt` and `candidates/x0/fast/cases.txt` (15 MB each, same size) | `.venv/bin/python candidates/x8/dump.py OUT 6 30000` |
| `candidates/x8/cases/q7.txt` (7 MB) | `.venv/bin/python candidates/x8/dump.py candidates/x8/cases/q7.txt 2 25000` |
| `candidates/x0/fast/refill` (program) | in that folder: `CARGO_TARGET_DIR=target2 cargo build --release`, then copy `target2/release/refill` here |
| `candidates/x8/refill1` to `refill20`, `candidates/x14/conv1` to `conv4` (programs, 0.6 to 0.9 MB each) | `cargo build --release` in the folder builds only the newest; the older ones have no source left, and only logs name them |
| `target`, `target2`, `__pycache__`, `candidates/x15/*.pkl` | made again on use |
**fast.sh needs kitcases.pkl, cases.txt, cases2.txt and refill.** Cases rebuilt after a change to lab/r2/gen.py can differ, so compare the counts: 143,416, 12,561 and 30,161 transactions. I haven't tested a rebuild from a clean checkout.
