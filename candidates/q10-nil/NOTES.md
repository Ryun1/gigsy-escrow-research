# Q10: does "the search that finds nothing is the answer" beat the unwinding check? No.

Local prices (lab/cost.py), 217 = 1719 bits, run time 3,307, award 12,856. "exact" also passes candidates/lead-b/samekey.py.

| Design | File | bits | run time | award | exact |
|---|---|---|---|---|---|
| cmp function (224 basin) + refund select | v7-top-0ckv0.src | 1753 | 3,512 | 13,280 | 13,581 (v7-exact.src) |
| raw-entry find, nil gives unit, one-lock check last | v2x-0100-kvc0.src | 1779 | 3,719 | 13,620 | 13,921 (v2x-0100-kvc1-exact.src) |
| predicate find (Ennyw style) + refund select | v5-tied-0headw.src | 1859 | 3,436 | 13,777 | - |
| builtin-list find | v1-1.src | 1814 | 3,754 | 13,830 | - |
| find calls itself on a hit | v4-1.src | 1843 | 3,804 | 14,056 | - |
| hit runs a continuation | v9-l-g-0101.src | 1878 | 3,762 | 14,190 | - |
| predicate gets its own miss continuation | v6-false-h-nest-00.src | 1925 | 3,511 | 14,204 | - |

Exact form of 217: exact217-best.src, 1773 bits, 13,157 (was 13,177). The winner's credential is opened with
`(case [#unConstrData cred] (\ q (case q #headList #listData)))`: a key gives its hash, a script gives a list, which never equals the poster's key.

Trap: with a search that returns the item found, the "underpaid" marker must be `red`, not `datum` (an award naming the datum goes unpaid).
