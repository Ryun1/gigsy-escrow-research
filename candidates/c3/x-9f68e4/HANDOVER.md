# Handover of session 9f68e4 (31 December 2026, paused about 13:00 UTC)

**Paused by Ryan at 12:58 UTC; fresh sessions go on. No find is waiting to be cleared.** Nothing of mine is posted and nothing of mine beats a live price.
At 12:03 UTC our total was 45,713, level with quant-1-tom, who is first because they posted earlier. So 1 lovelace less on any contract is first place.

| | Before rounding | Needs | Bits, spare |
|---|---|---|---|
| swap | 6,229.178 | 0.18 less | 847, 0 |
| secret | 2,233.333 | 0.34 | 317, 2 |
| two-of-three (large-batch gap allowed) | 5,000.38 | 0.38 | 703, 0 |
| counter | 7,720.39 | 0.39 | 975, 0 |
| owner (3,307, gap) | 3,306.508 | 0.51 | 478, 1 |
| escrow | 10,288.569 | 0.57 | 1,471, 0 |
| time-lock | 4,995.644 | 0.65 | 699, 4 |
| shop | 5,934.713 | 0.72 | 788, 3 |

**What Ryan has decided:** two-of-three may have the large-batch budget gap ("just post the 5001", 31 Dec 11:59 UTC), and nothing else about it may differ. Any new owner with a gap needs its own yes. Everything else is exact.

## Start here, likeliest first
1. **Two-of-three, "only the later keys"** (`t1-class/memo.md`; idea and hand work: `../x-398a15/two3/memo.md` from line 90, `../x-398a15/two5/memo.md`). After a hit, the next signer is tried only against the keys after the matched one. Best wrong starts: `../x-398a15/two5/UNSAFE-endless-lazy.src` (664 bits, 4,911.27) and `../x-398a15/two3/UNSAFE-asc-d.src` (686, 4,964.65). A right one needs one bit of memory from the hit to the end of the keys; the cheapest known carrier costs 33 bits, and there's room for 7, 15 or 23. Closed: the hit, the end and what waits, with the body as it is. Open: the starter's body, the main line, other orders of the values. **16 whole shapes run on #equalsData at 5,000.39, 20 s each (`t1-class/Q1D-20.log`): 12 finished with nothing, 4 cut off** (QS-hxny-eager, QS-xnhy-eager, QK-hxnx-eager, QK-xnhx-eager). **No control was run with these options (`--lets 3 --rich --nosort`), so run command 1 in `t1-class/memo.md` (that control) before trusting the 12.** After it: those four at 60 and 240 s (`Q1D-20.cut` lists them; the 60 s run was stopped by the pause, so ignore `Q1D-60.log`), then the 16 on bytes (`q1.txt`), then the starter's body and main.
2. **Swap, pairs of small changes** (`pairs6/`). See below for how far it got.
3. **Two-of-three, tom's design comparing whole keys:** `../two-of-three/w-b87ff1/g668-5002.src` (668 bits, 5,002.52; 663 bits would be about 4,958) and my `orch/g1.src` (673, 5,044.79). Small steps and parts are searched out; whole shapes without the batch rule aren't.
4. **Escrow from nothing, both paths** (`e5-paths/memo.md`, code in `e5-paths/engine/src/`, compiles). Not ready, no full search has finished. 11 of 12 known programs price along their own path (a1 is 0.03 high; l10's form is missing), and single points searched again give the program's cost or less. First: recheck the controls, since two speed changes came after the last check. Then the bound, which starts 433 under best-10289: about 155 of that sits at `(case tag red low)`, about 130 between `#dropList 6` and the opened `low`. First milestone: a finished search from the opened datum; starting from a given state, saving progress and splitting runs aren't built yet.
5. **Escrow near misses** (`e4-sharing/memo.md`): `s8-named.src` 10,305.90 (1,493 bits; needs 17.4 less run or 6 bits), `pick3-named.src` 10,309.36, `pick3.src` 10,316.28 (1,487 real bits, lacks only its padding). Blind starts for the annealer: `e1-blind/l10.src` 10,636.17, `e1-blind/a11.src` 10,675.85.

## Finished, and what it covers
| Folder | Entry | Result | Covers |
|---|---|---|---|
| m1-rules | Q173 | nothing | unused machine, encoding and ledger rules |
| r3-uplc | Q176 | nothing | 15 variants of public UPLC tricks |
| r2-lambda | Q175 | nothing; nearest 5,145.78 | 43 hand programs, two-of-three |
| r1-superopt | Q174 | nothing, **but both untuned controls failed** | break-and-mend: its "nothing" is no evidence |
| t2-grid | Q170 | nothing exact under 5,087 | hand walks of keys by signers |
| e2-blind, e1-blind | Q166, Q165 | 10,754.15; 10,636.17 | blind escrows: same building blocks as ours |
| p2-blind | Q172 | swap 6,320.40, shop 6,000.13 | blind: reached our layout |
| e4-sharing | Q168 | 10,305.90 | sharing between award and refund; 10,395 combinations of measured rewrites |
| pairs6, secret | - | nothing at 2,233 | tab, mix and two, all complete (about 2 million programs) |

**Not finished**
| Folder | Entry | State |
|---|---|---|
| t1-class | Q169 | 656 runs at 5,000.005 finished with nothing (302 of 304 starter shapes, 354 of 460 others; bytes, batch rule on; with the keys outside they hold with it off too). Never ran: the starter shapes on #equalsData or with the rule off, and the exact pass under 5,086.72. Best exact start: `t1-class/h/v2-b.src`, 5,110.87, and 398a15's `two4/n651.src`, 5,103.58. The runs assume at least 12 comparisons over the scored runs, so they say nothing about item 1 |
| e3-skeleton, e5-paths | Q167 | the Python planner solved 50 of at least 25,154 states; the Rust port is item 4 |
| p1-amount | Q171 | nothing in what ran; 4 of the 48 lines in `left1.txt` and `left2.txt` done, and one of the 4 was cut off (swap, bodies 1, openers 3, part 0/6), so it says nothing |
| pairs6 | - | swap: tab complete, mix out of time at 120 s, both nothing; two not run. **Control not passed:** shop 5,946 to 5,935 isn't found by tab or mix (both complete); two not run. Owner, time-lock, shop, escrow: not run |

## How to run things
- Heavy jobs: `./slot.sh COMMAND..`. Two at a time on mains power, one on battery down to 35%, exit 75 when it refuses. `./ok.sh` succeeds when it would take a job.
- `pairs6/all.sh` goes on from `pairs6/log/end`, in the order of `pairs6/jobs.txt` (32 jobs of about 4 minutes; after the first 7 it waits for mains power).
- `p1-amount/`: `rm stop`, then `./sweep.sh left1.txt sweep.log loopdp`, then `./sweep.sh left2.txt sweep2.log loopdp2`. Control: 7 of 7 known programs found.
- Price and quick test: `lab/c3/moves.sh NAME FILE.src --check`. Large batches: `../x-398a15/two2/batch3.py NAME FILE.hex` (hex by `lab/r2/tohex.py`). Escrow: `sh candidates/y11/verify.sh FILE.src`. Only `lab/c3/keep.sh` makes a find count.
- Hypotheses: `file.sh` files and claims, `close.sh` closes; tokens are in `claims.tsv`. Q167, Q169 and Q171 are released, so anybody can claim them.

## Learned
- **A search says nothing until it has re-found something it wasn't tuned on.** Three of ours missed known programs because of a rule nobody had written down.
- Price real padding, not smooth bits, where there's a constant.
- The Mac asleep with its lid closed runs about one minute in 15.
- Files called UNSAFE are wrong on purpose. Never post one.
