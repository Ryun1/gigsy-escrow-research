# Q40: clean-room Round 2 design (a3)

Best: `candidates/r2-blind-a3/best.src` (= v13.src). Award **11,307**, refund 10,068, 195 bytes, 297 steps on average.
Kit `--full`: EXACT, 0 differences of 383,544. Contest judge: SAFE on 50,789. The published contract costs 25,818.
The target of 11,000 was not reached. Runs were made with check.py and judge2.sh, not `ar measure`.

## Architectures sketched

| Shape | Estimated bits | Built | Award |
|---|---|---|---|
| Direct helpers: `fields`, `first`, one search loop with a predicate | 1,800 to 1,975 | v1 | 12,692 |
| Continuation passing: one helper D that opens a record and hands head and tail to a function; search loop with a continuation | 1,650 | v5, v6 | 12,103, 11,873 |
| D plus one search whose "found" result is the bare builtin headList | 1,540 | v13, v15 | 11,307, 11,338 |
| Same, but with a separate inlined loop for the inputs | 1,600 | v16 | 11,629 |
| Three separate inlined loops | about 1,900 | no | |
| nth(n, record) for every field access | about 2,000 | no | |

## How the best one works

- `D k d` opens record `d` and calls `k head tail`. `[D k]` can itself be a `case` branch, so paths compose without naming the steps.
- `F p d` searches list `d`. The loop's step is itself the `case` branch, so it gets head and tail directly: `\s h t. case (p h) (case t [s s]) headList`.
- Found returns `headList` with no argument. Whatever argument is still waiting gets its head taken:
  - signers: the rest of the transaction's fields, so the result is the redeemers map, which is needed next;
  - outputs: the winner's credential fields, so the result is the winner's key, which goes straight into the comparison with the poster's key;
  - inputs: the test returns `constr 1 o` instead of true, so `case` passes `o` and the result is the input's output.
- The credential's tag is used as the constructor number of the expected output. A script winner (tag 1) builds something no output can equal, so no separate check is needed.
- Second of a list: `case x (\_ headList)`, 37 bits against 50 for head of tail, and 2 steps fewer.
- Awards return "is the winner the poster", refunds return "start <= deadline"; one `case _ unit` at the end turns false into unit and fails on true.

## Why nothing is missing

- Winner tag and shape: the expected output must equal a real output, and real addresses are well formed. The redeemer's tag, its single field, and a refund's empty fields are all checked explicitly.
- Non-spends: minting and withdrawing have one field, so taking the second fails. Certificates would need the script's own hash among the signers. Proposals have an integer where a record is needed.
- The datum's tag and extra fields are ignored, as in the reference.

## What didn't pay

- Separate input loop: 72 bits more, 11 steps fewer (v16).
- No `first` helper: 12 bits more, 3 steps fewer (v15).
- `snd` instead of a lambda pair in D: 3 bits fewer, but dearer to run at 8 or 9 calls (estimated).
- Using the empty tail of the redeemer to build the expected output instead of checking it (estimated 1 to 19 bits more).
- equalsByteString for the key check: the two unBData cost more than it saves (estimated).

## Near the edge

best.src is exactly 1,536 bits, so a saving of 4 bits anywhere should be worth a byte (44). The Data constant sits at
minimum padding: a 4-bit saving before it needs the arguments of the last equalsData swapped (v14) to keep that padding.
