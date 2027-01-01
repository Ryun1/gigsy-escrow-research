# H8: annealing with wide slack (agent `anneal`, session 398a15)

Interim, 31 December 2026, 11:50 UTC: job4, job5, job7 and job8 haven't run.

**Verdict: the method works, the fronts haven't moved.** From swap's old 6,822 alone it reaches 6,229.29 (847 bits, 0.11 over today's best, the loop arranged a little differently) in 60 s and 1.1 M tries; the beam search stops at 6,800.6. No program under a live price was found on any contract.

## The tool
`crate/` (copy of lab/c3/moves with `walk.rs`, `mac.rs`, `val.rs`, `gen::sample`, `more::part`). `run.sh NAME SEEDS.tok STATE [--secs CPU_SECONDS] [--stat]`.
- An archive with one place per structure (helpers, loops, and the order in which records were opened and tests were made on a scored transaction). An episode takes a place, walks under a ceiling 40 to 300 over its price, lowers the ceiling to nothing, polishes, and files the result under its own structure.
- "Wrong for a while": three episodes in ten may pass through wrong programs. A wrong program never counts as cheaper than the last right one, plus a penalty for each known test it fails; after 1,500 tries without a right one it goes back.
- New moves: every opener rewritten in another convention at once; a test moved anywhere its names reach, one-entry checks in every form, the #chooseList pick included; the loop's calling convention both ways; tuples; and moves by value (`val.rs`): what each part gave in real runs is compared with what every name in reach held, so a name can be reached from another record or list, an opening can go, or a new one can be made.

## Control: older programs, nothing else given
| Start | Tool | Tried | Ends at |
|---|---|---|---|
| swap best-6822 | lab/c3/moves, slack 300 | 7,560 k made, 374 k priced | 6,800.6 |
| swap best-6822 | annealer, first moves only | 2,957 k | 6,703.23 |
| swap best-6822 | repaired kinds (`ekt`), no moves by value | 918 k | 6,701.51 |
| swap best-6822 | repaired kinds and moves by value | 1,801 k | 6,516.63 |
| shop best-6601 | first moves only, unrepaired | 1,319 k | 6,471.50 |
| counter t7756 | all moves; does it find r7734 or u0? | 2,382 k | 7,755.63, 11 structures; no |
| swap best-6822 | + pick forms, byte records as starts, short episodes favoured | 5,049 k | 6,405.40 |
| **swap best-6822** | + continuations of the opener hoisted and lowered, opener of the #dropList kind recognised | **1,148 k (60 s)** | **6,229.29**, 847 bits, 0.11 over today's best |
| shop best-6601 | same build | 2,848 k | 6,001.82 (reads the ADA by walking: no move put a new #lookupCoin in) |
| counter t7756 | same build | 2,549 k | 7,755.63, 16 structures; r7734 and u0 not reached |
| counter best-10497 | same build | about 1,100 k | 9,256.12, still falling |

The swap row in bold is one run with one random seed; it wasn't repeated with others. Every number of tries includes the polishing.

## What made the difference (swap control, same start)
| Added | Ends at |
|---|---|
| annealing with the old moves | about 6,702 |
| kinds of `(case PAIR #dropList)` known (`ekt`, from small/clean) | 6,701.51, the same place, in a third of the tries |
| moves by value (`val.rs`): another name for the same value, openings removed or made | 6,516.63 |
| the redeemers pick in every form, byte records as starts, mostly short episodes | 6,405.40 |
| `hoistf`/`lowerf`/`nestf`: `[o K x]` goes round an outer part or down; the #dropList kind of opener recognised | **6,229.29** |
So a step the search can't make counts for more than slack. lab/c3/moves lacks the last three rows. Excursions of 40 to 140 with 1,500 to 5,000 tries gave most of the improvements for the time they took; 300 gives new structures but mostly ends 40 to 120 dearer.
Runs before the `ekt` repair: swap 6,703.23 and shop 6,471.50. All the others have it. Runs after the bold row also have #lookupCoin for the ADA, `b = a + 1` as a difference, and a record comparison split into its field; the swap control wasn't repeated with those in (`frozen` is that later build).

## Fronts
| Contract | Starts | Tried | Result |
|---|---|---|---|
| counter | every program on disk (105 structures) | 14.0 M in three runs | nothing under 7,720.39; 115 structures |
| escrow | esc-s8 and esc-pick3n alone | 6.5 M | nothing under 10,305.90; polished back to esc-pick3 (smooth 10,173.28, 20 less than they had) |
| escrow, blind | esc-v4a and esc-l9 alone | 3.3 M | 10,754.15 -> 10,668.60, still falling when it ended. Doesn't show whether it would end at 10,289 |
| escrow | every program on disk (49 structures) | 3.4 M in two runs | nothing under 10,288.57; 53 structures |
| two-of-three, batch rule in the price | two-v2b, two-s2, cl-K-b, b87-e alone | 12.0 M | nothing under 5,110.87 (two-v2b itself); 29 structures |
| two-of-three, the same | every program on disk (48 structures) | 9.1 M | nothing under 5,086.73; 64 structures |
| swap (swap-ga, -s4, -s3, -s5), shop (shop-halign), counter (e7746, k2, s1) | those alone, then everything on disk; time-lock too | 0 | **not run**: battery, see the end |

Batch rule: one more signer, before, between or after the two that count, may cost 6,600 mem and 3.9 M cpu; what goes over is added to the price (0.12 a mem, 0.00015 a cpu, and 10). It's a guide, not batch3.py.

## Archives
`arch/NAME.tsv`, one line a structure, cheapest first: smooth price, price in whole bytes, bits, structure, tokens (`src.py FILE N` prints them as .src). `arch/NAME.tsv.bytes`: the cheapest run found for each size. Structure = helpers h, loops l, names n, opened and tested t, and a mark for the order. Only the best program of a structure is kept, not every right one within 30.

## Near misses (all on disk before, none is a find of this tool)
| File | Bits | Price | Needs |
|---|---|---|---|
| near/two-of-three-651.src | 651 | 5,103.58 | 4 bits; batch3.py shows no mismatch in all three orders |
| second line of arch/two-of-three.tsv | 681 | 5,088.46 | 2 bits with 41 to spend, or 2.46 less run for 5,086.00. batch3.py not run on it |
| esc-pick3, first line of arch/escrow.tsv | 1,494 here | 10,316.28 | smooth price 10,173.28, the lowest on the escrow; it loses it to the constant's padding |

## Not checked, and what would have to change
- One random seed a run. The shop and counter controls haven't been repeated since the last moves went in. Shop ended at 6,001.82 and counter from best-10497 at 9,256.12 after 110 s, still falling, so only swap's control is a success.
- **Counter from t7756 never reached r7734 or u0** (2.4 M and 2.5 M tries). u0 needs the test moved to the end of the third walk, the hit emptied and the pick moved in, all together: no move here does two of those at once. So "nothing" on the counter's front says little about layouts of that kind.
- The escrow runs are short: 3 to 6 M tries, about 13,000 a second. The blind one was still improving.
- No escrow program came under the live price, so y11/verify.sh was never needed; the archived ones haven't been through it, nor through any.sh.

## To go on
The orchestrator's line runs these when there's mains power; each goes on from its saved archive.
```
candidates/c3/x-398a15/anneal/job8.sh    two-of-three from 5001c, no batch rule
candidates/c3/x-398a15/anneal/job7.sh    escrow from l10 and a11
candidates/c3/x-398a15/anneal/job5.sh    swap-ga, -s4, -s3, -s5; shop-halign; then shop, swap, time-lock from everything on disk
candidates/c3/x-398a15/anneal/job4.sh    counter from e7746, k2, s1; then from everything on disk
candidates/c3/x-398a15/anneal/job6.sh    the blind escrow again, from where it stopped
```
Results: tmp/NAME-blind.out, tmp/front-NAME.out; a line with FOUND is under the price it was given (blind.sh) or under the best of its starts (front.sh). near.py NAME writes the cheapest run for each size to near/.
