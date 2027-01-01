# papers: how others search for the shortest program (session 13b178, 31 December 2026)
**No find, and no search of a real target with the present tool.** The new search, `lazy`, stands at one control passed, one failed, one undecided:
- C1 (shop 5,946 to 5,935): failed on the first try, **passed** on the second with lazy-v9. Half tuned: I knew its shape when I designed the tool.
- C2 (two-of-three 5,116 to 5,089, unseen): **failed** with lazy-v9.
- C3 (counter 7,734 to 7,721, unseen): **undecided**, paused after turn 22 of 30.

So an empty run of `lazy` isn't evidence yet. The reading turned up no published method that has reached programs of our size with helpers and loops. The first try is written up first, the second below it.

## Sources
"Code" = I read the source, "text" = the paper or document, "abstract" = no more than that.

| What | Read | What it has that lit.md didn't |
|---|---|---|
| [blam](https://github.com/a9lim/blam), golf.md, interpreter.md (2026) | text; code not | **The nearest thing to our problem anywhere.** Shortest programs in binary lambda calculus, 39 programs shortened by 1,142 bits. Two searches: `letopt` writes a program with every helper inlined, then tries *every* way to share with up to k names (each cut floats and lifts at once); `component` is breadth-first over single beta steps both ways, 12 million terms at 24 bits over the start. The 168-bit self-interpreter went to 165 and 162 by redesign (a stream applied to itself), not by either search; `letopt` then took 4 bits off the new one |
| [Tromp and Felgenhauer's BB.lhs](https://github.com/tromp/AIT/tree/master/BB) | code | Busy beaver by plain enumeration of closed terms by size, to 36 bits. Tricks: drop arguments a head can't use, spot loops by a repeated redex. No pruning before a term is whole, so no help at our size |
| Brady's tree normal form (busy beaver for Turing machines) | known, not looked up again | A rule is only written when the run reaches it. That is what `lazy` does here, on terms |
| [NSynC](https://arxiv.org/abs/2606.30703) (2026) | text | Enumerates normal forms, so each candidate is new in meaning; 8.9 times faster than Myth on small typed terms. No recursion, no sharing. The rule "a match never on something already matched, branches must differ" is usable |
| [Meta-analysis-guided hole filling](https://doi.org/10.1145/3776694) (POPL 2026) | first pages | With several holes open, the order of filling decides the cost; it picks the hole whose value would prune most. Bit vectors and strings |
| [Cataclyst](https://arxiv.org/abs/2601.04045) (2026), [Cho and Lee](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/2BA53AFECEAB119C9E5439BC656BCDC3/) (2025) | abstract, search extract | Recursion from sketches or in two phases (blocks first, then the loop). One function at a time |
| [Optimal synthesis by abstract interpretation](https://arxiv.org/abs/2602.14717) | search extract (lit.md read it) | A* with a bound from an abstract run |
| [EcoSearch](https://arxiv.org/abs/2412.17330) (2024), [BART](https://arxiv.org/abs/2508.00005) (2025) | abstract | Best-first in constant delay; syntactic constraints that remove up to 99% of a program space. First-order grammars |
| [Functional programs as compressed data](https://www.kb.is.s.u-tokyo.ac.jp/~koba/papers/hosc-fpcd.pdf), [Yaguchi and others](https://www.iss.is.tohoku.ac.jp/publications/2014-03-dcc/), [Church numerals](https://arxiv.org/abs/1706.10061) | search extract, abstract | Bit-size compression with higher-order helpers by repeated beta expansion of the commonest context: greedy. Our `moves` does the step (join, outline) |
| [A synthesiser report, Oxford 2025](https://iacgm.pages.dev/synthesizer_report.pdf) | part | Rust enumerator of typed terms with Metropolis-Hastings on top. Small terms |
| SyGuS competition reports | abstract | Size was only ever a tie-break; no track for the smallest solution that I found |
| e-graph extraction (SmoothE, e-boost, ILP) | search extracts | Best sharing inside a fixed set of equations; binders not handled |
Not found: a published search for the shortest program *with several helpers and loops* that reaches 700 bits. The people nearest to it (blam) got their gains from new designs and use search to polish, as we do.

## The tool: `lazy/` (Rust), started by `lazy.sh NAME /abs/FILE.src [options]`
It takes several places out of a program at once, keeps what hung below them as pieces (each must be used again), and runs the scored spends. A hole is only filled when the run reaches it, with every possible node: a name in scope, a piece, a new function, a `case`, an application, a builtin or constant that was there. A branch is dropped when bits placed + pieces still to place + names still owed a use + run so far pass the price limit. Then the other tests decide.
- **Ways to open:** a function with all its uses (default; "up" and "down" say how many levels go with it), `--names` (a name and all its uses), `--pairs`, `--triples` (any two or three places, near or far).
- **Self-check:** with the limit at or above the start's own price, a finished job must find the start again. That caught one wrong bound (v3: 65 of 414 pair jobs lost the start) and passes since v4 (0 of 300 pairs, 0 of 340 triples on the time-lock).
- **Not complete even when "finished":** names from outside the opened places, new builtins and constants aren't tried (`--far 0`), at most one extra unread parameter, a limit on new `let`s and `case`s. "Finished" means finished in that class.
- Speed: about 6.5 million fills a second at best. Up to about 90 open bits usually ends in seconds; past 100 mostly not.
- Versions: v3 first freeze, v4 bound fixed, v5 pairs sized beforehand and triples, v6 repairs from a wrong start (`repair.sh`).

## First try: control failed
| Control | Result |
|---|---|
| C1 shop 5,946 to 5,935, `ctl/C1.log`, lazy-v4, 230 s | **Failed.** Nothing right under 5,934.75. 32 jobs: 9 finished, 6 cut off at 40 s (the last at 28 s), 17 never started |

C1 was the easy one: I knew its shape when I chose the opening rule. The job I expected to hold the answer (job 17: loop function, up 2, down 1, 122 bits open) was never reached. I didn't run it alone afterwards, since that would be choosing settings from the answer. So it's open whether the search is only too slow or also misses it.
Jobs from 97 bits up were all cut off, at 150 to 220 million fills each. A 122-bit job would most likely be cut off too.

Dropped unrun, at the coordinator's request: C2 (two-of-three 5,116 to 5,089), C3 (counter 7,734 to 7,721), C4 (g1 to g668), M1 and M4 (C1 and C4 with `modes.sh`), R1 to R3 (repairs of asc-d, asc-p and endless-lazy to known right ones), swap 6,230 and g668 with `modes.sh`. Dropped after the control failed: g668 under 5,000.005 (`real/g668.log`).
So names, pairs, triples and repairs never had a held-out control. The one repair that worked is my own development case: a time-lock with a piece cut out (4,819.64, 940 wrong) came back to 4,995.64.

## Runs of the first try, none of them evidence
All of these used versions with the wrong bound described under the second try.
| Start, limit | What ran | Result |
|---|---|---|
| UNSAFE-endless-lazy, 5,000.005 (`real/endless.log`, one turn) | names 15 of 51 jobs finished (12 cut off), pairs 187 of 1,080 (29 cut off), triples 70 of 3,949 (59 cut off), smallest first | nothing right |
| g668-5002, 5,000.005, 10 s look | functions: 4 of 29 finished, 3 cut off | nothing |
| swap 6,230, 6,229, 9 s looks | pairs to 60 bits: 1,281 of 1,761 (6 cut off); triples to 50 bits: 2,070 of 9,975 (3 cut off) | nothing |
| UNSAFE-asc-d, 5,183.115, 9 s look | pairs: 8 of 1,137 (5 cut off) | nothing |

The endless-lazy run did open two and three separate places, but smallest first, and most were never reached. "Two places at once" is still open.

## Leads
| What | Source | Known to us | Where it should pay | Price or count | Verdict |
|---|---|---|---|---|---|
| Fill a hole only when the run reaches it | Brady's tree normal form | no | two places at once | none | built; control failed |
| All ways to share from the fully inlined program | blam, letopt | partly: join, outline and cse go one step at a time | contracts with several helpers | not built | best untried idea |
| Single beta steps both ways, breadth first | blam, component | partly: moves.sh | a few bits over a byte | not built | overlaps with moves.sh |
| Fill the hole that would prune most | POPL 2026 | no | would speed up lazy | not built | needs a rule for which hole |
| Normal forms only | NSynC | partly | fewer duplicates | not built | small gain expected |

No near misses and no new blocks.

## Not checked
- blam's source (only its write-ups), and the sources marked abstract or extract above.
- Secret, owner, counter, escrow and the live shop and time-lock: no search for a cheaper one was run with this tool.
- v6's self-check on right starts wasn't repeated after the repair changes.

## If somebody goes on (as written after the first try; 1 and 2 are done, see below)
1. Get C1 found first, without choosing the job by hand: shorter turns for each job and several rounds, so that large jobs start at all.
2. Then a stronger bound past 100 open bits. Most branches there die only at the price limit.
3. Then C2 to C4 and R1 to R3, which are still unseen, and only then real targets.

# Second try: rounds and a stronger bound (lazy-v9, `chain.sh`)
## What changed
- **Schedule:** every unfinished job gets 3, 10, 30 and then 90 s, each time from where it stopped; the place is saved in `state/`. Checked: the pieces add up to the same fills as one run, but for some 40 repeated at each stop.
- **Bound:** each item still to place beyond the open holes costs one more node; the floor of 80% of the start's opened steps now also holds for the run going on, by the start's own profile. On the development program this saved 5 to 50% of the fills, no more. The 80% was already an assumption for later runs, so a program that saves over 20% of those steps is outside the class.
- **No merging** of partial programs that act alike on the scored runs: they can differ on the other tests, so right ones would be lost.
- **Bug fix, not tuning:** all versions to v8 had a bound that was too high. An argument was counted as at least 10 bits, but a function whose body never runs, `(\ _ error)`, is 8; a function's place as 12, but a builtin without force is 11. On a time-lock with such an argument and no spare bits (`dev/tl-dummy7b.src`), v8 lost the start in 21 of 308 pair jobs, v9 in 0 of 250. The first C1 run had this bug too, so its failure wasn't only a matter of time.
- **Refill's three faults** aren't in lazy: it puts pieces under `case`, charges their real bits, and tests a refused transaction with several redeemers as a whole.
- **Memory:** 46 MB at most in all rounds, sampled every 15 s.

## Controls with lazy-v9
| Control | Result | What ran |
|---|---|---|
| C1 shop 5,946 to 5,935 | **Passed**, `found/C1.src`, 5,934.68, 788 bits, 0 of 10,002 wrong; the known program itself, no gain | 32 jobs. Found in turn 7 by job 16 (113 bits open), which finished after 85 s |
| C2 two-of-three 5,116 to 5,089 | **Failed**: nothing right at or under 5,088.50 | 21 jobs, all rounds done in 11 turns: 3 finished, 18 cut off at 133 s |
| C3 counter 7,734 to 7,721 | **Undecided**, paused by the coordinating session at 20:45 UTC | 89 jobs after turn 22 (ended 21:40 UTC): 13 finished, 18 cut off at 133 s, 1 partly through its last round, 57 had 43 s so far. Nothing right |

I haven't looked into why C2 failed: whether its answer is outside the class or only out of reach in 133 s isn't known.
Even at turn 30, only about half of C3's open jobs will have had their 90 s round. If nothing turns up by then, C3 hasn't passed, and by the rule there are no real runs.

## To take C3 up again (8 more turns)
The old chain has ended (21:40 UTC); `state/C3.stop` must be gone; `more.sh` refuses otherwise. It keeps binary, settings and end rule, and goes through slot.sh. Result in `runs/C3.log`; a pass is a line with `NEW`.
```
/Users/xxxx/auto-research/gigsy-escrow-research/candidates/c3/x-13b178/papers/more.sh 8 C3 counter /Users/xxxx/auto-research/gigsy-escrow-research/candidates/c3/counter/best-7734.src 7720.41
```

## Not run
- Any real target with lazy-v9: two-of-three 5001c, u1, u3, g668, UNSAFE-endless-lazy, and escrow 10,174.
- Names, pairs, triples and repairs with a held-out control. C1 to C3 test only the default way of opening, a function with all its uses.

## How this entry (Q195) was left, by 13b178 (the record has no "undecided", so the claim was released and the entry is open)
**Stopped undecided at turn 22 of 30 of the third control, by agreement with f46f26, to give the Mac's waking time to other searches.** It isn't "failed by its own rule": C3 was cut short. Beside it stands that C2, the unseen two-of-three control, did fail with every round done. No real contract was searched with lazy-v9, so this says nothing about whether cheaper programs exist.
