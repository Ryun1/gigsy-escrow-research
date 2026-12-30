# Q10: a search that returns unit on an empty list, one-lock check last

Refuted: the best such design costs 13,620 hash-only, against 12,856. Files and notes in `candidates/q10-nil/` (`NOTES.md`).

| Design | Bits | Run time | Hash-only | Exact |
|---|---|---|---|---|
| 224-style cmp function plus refund select | 1,753 | 3,512 | 13,280 | 13,581 |
| Raw-list search, one-lock check last | 1,779 | 3,719 | 13,620 | 13,921 |
| Predicate search (Ennyw's shape) | 1,859 | 3,436 | 13,777 | |
| Builtin-list search | 1,814 | 3,754 | 13,830 | |
| Search calls itself on a hit | 1,843 | 3,804 | 14,056 | |
| Continuation on a hit | 1,878 | 3,762 | 14,190 | |

Why: the last search pays its set-up even when no inputs are left; 217's unwinding check costs nothing when the lock comes first.
Tested only with an 800-transaction quick suite plus fake winners, because all lose on price.

Trap: if the search returns the item it found, the underpaid marker must be `red`, not `datum`. With `datum`, an award naming the
datum as winner goes through unpaid.

By-product: `candidates/q10-nil/exact217-best.src`, exact, 1,773 bits, 224 bytes, 13,157. Same trick as Q11's, found independently.
