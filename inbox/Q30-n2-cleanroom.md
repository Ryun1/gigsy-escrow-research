# Q30: clean-room design of the escrow check

Prices are lovelace for the average ordinary award: 44 per byte plus run time.
The record was 12,856, then ramosn's 12,701; the next needs 12,573. **This entry reached none of these.**

## Result

| file (candidates/n2-cleanroom/) | price | bytes | bits | run time | checked |
|---|---|---|---|---|---|
| best-12755.src | 12,755 | 218 | 1726 | 3163 | quick and --full, 0 differences |
| m2.pm.src | 12,732 | 220 | 1742 | 3052 | quick only |
| g1.pm.src | 12,760 | 220 | 1742 | 3080 | quick only |
| e2.pm.src | 12,762 | 218 | 1724 | 3170 | quick only |
| d3p.src | 12,769 | 218 | 1722 | 3177 | quick only |
| e1.pm.src | 12,776 | 218 | 1720 | 3184 | quick only |
| best-12850.src | 12,850 | 221 | 1746 | 3126 | quick and --full, 0 differences |

217 bytes needs 1719 bits and at most about 3178; e1 misses by 1 bit and 5 lovelace. 219 bytes needs 1735 bits and at most about 3090. g1 misses by 7 bits.

## What was designed blind and what was not

- The main idea, the returned credential (b13 to b15; b15 is 13,047, quick check only), was made before I read any other entry.
- Then I read, with the coordinator's leave, r2-super/found/12938-1757-rf.src, public/ramosn-221.src,
  orch/final-e.src and orch/clean.py; later n1-tools/flow/best.src, n2-punning/s2-order.src
  and n2-packer/best-12609-1698.src (nothing taken from the last two).
- Taken from 12938-1757-rf: `case u (\h #headList)`, `(\z b unit)`, argument orders of equalsData.
- Taken from orch/final-e: the search helper, `(case (tailList txr) [search ..])`, `[equalsData poster]`.
- Taken from flow/best: the found branch `(\_ r r)`, used in the e files.
- A grep printed a few lines of n1-tools/check.py, which I was told not to read; nothing used.

## Architecture

1. One loop over the inputs. The lock's own input runs every check and returns its credential.
   Each earlier input compares its credential with the returned one and passes it on. With two locks,
   the second lock's run refuses, which is enough. This replaced a counting loop (about 500 saved).
2. Flipped continuations: `open k x` hands the fields to `k` as head and tail, so `[open [open F]]`
   nests and later list tails arrive as extra arguments (about 780 saved).
3. Functions of (head, tail) used directly as case branches: `case money value`, `case sg [search g]`.
4. `start p raw = case (unListData raw) [p p]` begins both loops. There is no nil branch: running off
   the end is the refusal.
5. Self-award test without building a credential (d4, best-12755):
   `equalsData poster (case (unConstrData (first win)) (\ct (case ct headList listData)))`.
   A script winner gives a List, never equal to a hash. 4 bits more, about 14 less run time.
6. e files: the input loop encloses everything; the datum is opened only in the lock's own branch,
   and the signer search passes the credential through `(\_ r r)`.
7. g files: no search helper; the remaining checks sit in the signer loop's found branch.
8. m files: g crossed with two ideas by **ramosn** (public/ramosn-1941.src): the walker passes itself
   after head and tail, and one `case` covers the refund time and the output list. This took g1
   from 12,760 to 12,732.

## Lessons

- The quick check is not proof. b13.sq.src (13,223) passed it and failed --full with 9; the four differences I traced had
  no inputs, where the loop fell through to success.
- Comparing only the winner's hash saves bits but refuses a script winner whose hash equals the
  poster's, so it is not exact. I found no exact test within 21 bits of the 1698-bit file (on paper).
- No gain: state-machine loop, passing the credential down, recursion thunks, eager folds.
- Removing the first-field helper from g1 is faster (3046 to 3059) but 12 to 17 bits longer.
  On g1, a search helper taking its continuation (k1) is 2 bits shorter but 125 dearer to run;
  a double-open helper (k3) is 8 bits longer. The 7 bits g1 needs were not found.
- My abstraction and inlining search (squash.py) and let reordering (perm.py) find nothing further
  on d3p, d4p (= best-12755), e1 or g1.

## Follow-up, 19:57 UTC (lead session)
`candidates/exact-219-12702.src`: **12,702**, 219 bytes, 1735 bits, 340.2 steps. m1 with `true` instead of `fields` in the refund's empty-fields branch: that value only selects branch 1 of the next `case`, and `true` is 1 bit smaller than a variable. Every safety test 0 differences (logs in `candidates/n1-tools/flow/full-m1-true/`), official judge SAFE on 274 (run ac8b7f69e3a5). Based on ramosn's 19:41 entry (12,701), which stays the record; target 12,573. Not posted.
