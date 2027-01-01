# bench: what won in other contests, and what of it works here

No program under a live price. Two tools built: one fails its controls, the other passes only the control I had already looked at.

## What was run

**`ties`** (`flip/src/bin/ties.rs`, run with `t.sh`). First change: one convention, applied at every place that shares it (all uses of a name, their parents or grandparents, or all places with a child of the same shape; also with one place left out). Second change: any single or tied change at a place the failing run passed through. `--single` also allows a first change at one place, which gives pairs of distant single changes. It covers only its own list of changes, so "complete" means complete for that list.

Controls:

| Start | Target | Result |
|---|---|---|
| shop 5,946 | 5,934.685 | found in 1 s, all 1,072 first changes done. **Tuned**: I had read the difference between the two programs before designing the tool |
| secret 2,277 | 2,233.333 | found in 8 s with `--single`. I had seen both files |
| counter 7,937, 7,905, 7,859, 7,775, 7,756, 7,734 | anything cheaper | **all six fail**, 40 s each, cut off after 63 to 71% of first changes |
| time-lock 5,168 | anything cheaper | **fails**, complete |
| two-of-three 5,116 | anything cheaper | nothing, but it ran with the step-cap fault below, so it doesn't count |

So `ties` has no pass on an unseen control. I did not check whether each held-out improvement is two changes away; some may be new layouts, which it can't reach.

Live programs, all without a find ("first changes" done of total):

| Contract | tied, then any | any pair of single or tied (`--single`) |
|---|---|---|
| secret 2,233.333 | complete | complete |
| owner 3,306.508 | complete | complete |
| time-lock 4,995.644 | complete | 4,197 of 4,519 |
| shop 5,934.685 | complete | 2,988 of 6,365 |
| swap 6,229.178 | complete | 3,117 of 7,319 |
| two-of-three 5,000.375 | 1,096 of 1,316 (90 s, fixed build) | 2,984 of 4,527 |
| counter 7,720.389 | 1,432 of 1,647 | 993 of 7,823 |
| escrow 10,288.569 (old start) | 658 of 3,401 | not run |

The "complete" runs of owner, time-lock, shop and swap in the first column used the faulty step cap. It was above their longest test, but it could have dropped a program that is slower on a rarely used path. For two-of-three it threw away every right program, so that run is replaced by the one above.

`--third` (a third change on the near misses) chose its near misses from refusal tests that all exercise one check. I fixed that, but only a secret run cut off before that stage used the fix. Treat the third change as untested.

**`flip`** (`flip/src/main.rs`, run with `f.sh`). Blind edits plus a walk over a pool of right programs. **Fails both controls**, 50 s each: shop 5,946 (2.9 M edits, 35 new right programs, none cheaper) and counter 7,734 (1.7 M, 141, none cheaper). Every right program it found was one edit away.

**Fault fixed:** both tools set their step cap from the scored runs, while two-of-three tests run to 1,572 steps against 464 on a scored run. The cap now comes from the longest test.

**From near misses** (25 s each, all cut off, looking only below the live price): two-of-three g668-5002, g698-5002, two-g1, two-of-three-651 and n651; swap d-swap-6822 and in-two-amt-false-last. Nothing.

**Dropped unrun, at the coordinator's request:** the walk on time-lock 5,168 and two-of-three 5,089 (swap 6,321 was stopped part-way); `ties` with the fixed cap on two-of-three 5,116, 5,089, 5,087, owner 3,350 and 3,370, swap 6,321 and counter 7,734; both escrow 10,205 jobs; and 127 of the 135 near misses (one more was stopped part-way). Earlier I stopped the first control batch before two-of-three 5,089 and 5,087, swap 6,822 and 6,321, escrow 10,318 and 10,301 and owner.

## Near misses and what would have to change

No new program came within 10 lovelace of a live price. `ties` needs one unseen control passed before more time goes on it. Useful next steps: work out how many changes apart each pair of old and new bests is, then run it only on pairs that are two apart; and finish the cut-off `--single` runs, which are the open "two distant places" gap.

## Leads

| What | Source | Known to us? | Where it should pay | Result | Verdict |
|---|---|---|---|---|---|
| Change one convention at every place that shares it, then repair with one more change | own, from our lit.md rank 2 plus the "remove and repair" walk of the MixColumns records | not as an exhaustive tool | any program with a shared helper | shop 5,946 to 5,934.685 in 1 s (tuned); no unseen control passed; nothing on the live programs | built (`ties`), unproven |
| Blind edits near a hotspot, tests decide ("charbrute") | Google Code Golf 2025, second-placed team | no | the last few bits | 5.56 M edits of secret in 12 s: 25 right ones by one edit, 1 by two | built (`flip`), weak: right programs are almost always one edit apart |
| Walk through equal-price programs, restarts from fresh roots | MixColumns XOR records, flip graphs for matrix products | climb and the annealer do part of it | large plateaus | our plateaus at slack 1 hold 2 to 54 right programs (swap 152 and escrow 32, both unfinished) | wrong shape: those problems have thousands to millions |
| Byte rounding as a knapsack over independent changes | general | yes: `size.sh --pareto`, `breed --combo` | programs with spare bits | two-of-three, swap, counter and escrow have no spare bits, so changes that each cost something can't add up to a win; secret has 2, shop 3, time-lock 4, owner 1 | covered, not built |
| Crossing programs, islands, shared pools | AlphaEvolve family, MixColumns | yes: `breed` | - | the MixColumns author reports that islands, MAP-Elites and shared pools did not help; arXiv 2602.16805 finds plain sampling about as good as evolution | drop |
| Destroy a window and refill it exactly | MixColumns (LNS), SAT windows | yes: `parts`, `refill`, `mend` | - | in the MixColumns log the walk made 736 improvements and LNS 22 | known |
| Fresh designer with no sight of our best | ECDSA.Fail paper, MixColumns ("every record came from a fresh root") | yes | new layouts | - | keep doing it, best supported lead of all |
| Record what assumption each failure rested on, and reopen when it changes | ECDSA.Fail lessons file | partly (`--closure`, `--reopen-condition`) | - | - | known |
| When stuck, ask which other change would make a rejected one pay | ECDSA.Fail, sig.golf discussion | `pairs` does the mechanical half | - | - | known |
| High scores are not inherited: children of good shapes are mostly poor | Heesch discussion 95 (8 of 1,184 good shapes have a good parent) | new evidence | argues for fresh layouts over local search | - | supports the row on fresh designers |
| Environment opcodes as free constants | Optimizor write-up | yes (the context's own tag) | - | our transactions are fixed | does not carry over |
| Expression brute force with partial results (pysearch) | code golf | yes: `micro`, `enum` | - | - | known |

## Sources

Read as text or code:
- Google Code Golf 2025 paper, https://proceedings.mlr.press/v276/moffitt26a.html (text)
- XOR circuit research, https://github.com/Joe-b-20/xor-circuit-research (README, HOW-IT-WORKS, HISTORY; not the code)
- MixColumns records, https://github.com/kste/mixcolumns_xor (README)
- ECDSA.Fail paper, arXiv 2609.09582 (sections 4.3 and 4.4); challenge README; the lessons file in https://github.com/jieyilong/ecdsafail-autoresearch-harness
- SorterHunter, https://github.com/bertdobbelaere/SorterHunter (README)
- Optimizor, https://a16zcrypto.com/winning-the-iamtheoptimizor-challenge/ (text)
- Heesch discussion 95, https://github.com/Layr-Labs/heesch/discussions/95 (first part)
- zk.golf launch post, https://blog.zksecurity.xyz/posts/zkgolf/ (first part)

Partly read, or only a model's answer about the page:
- Flip graphs, arXiv 2511.10786 (part); 2212.01175 and 2312.16960 (search extract)
- sig.golf discussion 5, https://github.com/Layr-Labs/sig.golf/discussions/5 (first posts and word searches; proof bookkeeping, nothing for us)
- TIS-100 Bench, https://tis-100.wincon.dev (part)
- "Simple Baselines are Competitive with Code Evolution", https://arxiv.org/html/2602.16805v1 (fetch tool's answer)
- improve.blue front page (fetch tool's answer: results, no methods)

Search extract or abstract only: Jean, ePrint 2026/1481 (the PDF is behind a bot check); the Fireblocks post-quantum gas project; Solana p-token; the addchain library; AlphaTensor-Quantum; CodeEvolve.

Ryan's own folders (read only): qsb, SLH-DSA, ML-DSA-87, starks, provably.fast and others, gigsy round 2. Their shared lessons (price merged calls, pair a change that frees a limit with the one that needs it, get an unanchored reviewer when a floor is declared) are already in our handover.

## Not checked

- Kaggle Santa winners' write-ups: none found outside Kaggle, which needs a login.
- Winning zk.golf circuits, Bitcoin script golf, Huff and Paradigm CTF, code.golf optimisers: no winning method found or not searched.
- Most Yukon discussions (I read titles for hash-smash and Heesch).
