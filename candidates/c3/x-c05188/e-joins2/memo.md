# Escrow: last expressions by price, second part (session c05188, e-joins2, 1 January 2027)

**Stopped early at Ryan's request (15:02 UTC). No find, and no full-size search was run here.** Only a faster engine exists, tested on one small group. None of the three steps of the task is finished. No new kind of right program turned up, so there's no right.md.

## Built: pj2
`pj2.cpp` is made from `pj.cpp` (e-joins' program, unchanged) by `python3 patch.py`, then `clang++ -O3 -march=native -std=c++17 -o pj2 pj2.cpp`. Same options as pj, and:
- `ACT="9 15 .."`: search on the 8 good cases and these wrong ones only. Every hit is then run on the rest of the 45. Within the same cuts, "nothing" on fewer cases means nothing on all. `CASES=1` lists the cases.
- A hit that's wrong elsewhere prints `SPURIOUS` with its cases and stops the run (`MAXSP=n` lets n-1 go by). **Such a run isn't complete:** add one of those cases to ACT and run it again. A tie can hide a right program behind a wrong one.
- `SELF-CHECK FAILS`: the re-run differs from the search on a case it used. Not seen since the fix below.
- `LEAVE=".."`: leaves cases out altogether, for controls with a wrong program. Never tried.

Fault found and fixed: the first build called UNSAFE-pick-no-tag right, because the re-run used a stale variable and the wrong case. The binary here has the fix.

## Runs (all under 10 s, outside the slot; group n-named-pick unless it says otherwise)
| Build, cases | State | Terms, time | Finds |
|---|---|---|---|
| pj, all | complete | 268,494, 4.5 s | two-a, 10,209.74 |
| pj2 before the fix, all | complete | 268,494, 4.9 s, 138 MB | two-a, 10,209.74 |
| pj2, ACT 8 9 14 21 28 32 34 | complete, 3 spurious | 174,786, 2.9 s (79 MB before the fix) | none right |
| pj2, ACT 9 15 20 21 23 28 32 36 38 | complete, 1 spurious (case 37) | 185,171, 3.1 s | none right: a wrong tie stood in two-a's place |
| pj2, n-both, the same with 37 | **stopped on time**, 9 s, past size 225 | 951,557 | none so far, says nothing |

At size 225 that last run had taken 7 s, against 15 s in e-joins' log.

## Controls
- Passed: two-a, by pj2 before the fix, on all cases.
- **Not passed yet by the fixed pj2:** two-a with case 37 in ACT, the live tie, d6b. Until then its runs are weak evidence.
- **Still none at all:** `(case X #chooseList)` as the ending, `unit` on each path, `(case MAP [#ifThenElse SAME])`, constr with two fields, two-name lambdas.

## e-joins' tickets s2 and s3 (../e-joins/runs.txt)
s-constrdata (`nil`, #constrData) and s-bnd-red (`bnd`, `red`): both complete, none right. s2 was ended during s-eta. All of s3 is not run: s-slot-d2, s-two-false, s-two-true, s-unit.

## Still to do, in order
1. Controls: n-both with the ACT below must give 10,173.78 and 10,182.00; then n-named-pick (add `NAMED=1 PICK=1`) must give 10,209.74.
2. The cut-off runs on pj2: w-left-list, w-unit, s-slot-d, s-slot-l, s-slot-w, w-start, then s-eta and the two-name lambdas. Options are in ../e-joins/runs.txt. `run.sh` still calls pj and doesn't note ACT.
3. The missing controls: UNSAFE-end-drop (1,474 bits, 10,290.47; wrong on 6 of 17,418, all with a third datum field, so `NODX=1`), ift-constr (1,477 bits, 10,264.15), ift-unit. Each needs BMAX and LIM raised and fewer parts.
4. New parts, none begun:
   - Constr with two fields. By reading, not tested: pj's `BIG=1` is broken. `kase` hands both fields over as one list, and `mk` drops the mark for two. Fix that first.
   - `[#constrData kt]` named: needs the winner's credential opened as a step of its own, with `kt` known inside and the payment's search as a leaf. It costs 5 bits with two uses (counted), so it needs a third.
   - The signature's forms as leaves (coordinator's note). A form with the same value as today's and more bits can't win, so only new values matter: the proven #headList, the list the map heads, the test, the signer. By count, a changed hit in W leaves almost nothing of the 47 bits of joins. Once these leaves exist, the cuts on thrown-away functions and on a thrown-away map must go off.
5. The cuts that are only arguments, biggest first. In e-joins' n-both log the biggest counters are: thrown away 19.7 million, split on one path 2.0, function on one path 1.6, branches of two kinds 0.8. None has been switched off yet, and there are no switches for these four.

## To carry on
    cd /Users/xxxx/auto-research/gigsy-escrow-research/candidates/c3/x-c05188/e-joins2
    env ACT="9 15 20 21 23 28 32 36 37 38" CLASS=3 CO=80 JO=20 ON="#lessThanInteger" ../../x-398a15/slot.sh /usr/bin/time -l ./pj2 sol-n-both.txt 120 2> log-n-both.txt; sort -n sol-n-both.txt; tail -20 log-n-both.txt
Then w-left-list: the same with `CLASS=16 LIM=10173.7 OFF="#ifThenElse"`, its own file names and 240 seconds.

`dbg*`, `prof.txt`, `o.txt`, `s0.txt`, `s1.txt` can go.
