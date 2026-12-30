# Q31 (n2-patterns): no accessor functions: refuted at 12,727

No candidate beats 13,002 exact. Part 2 is **based on ramosn's public 221-byte entry** (`candidates/public/ramosn-221.src`), which already
contains the good version of this idea; credit for it is ramosn's. Files and generators: `candidates/n2-patterns/`.
"0 diffs" is `check.py`'s quick test only. `--full` was not run on anything, because nothing was under the best known exact price.

## Part 1: from the 13,135 base (before ramosn's entry was known here)
`op k x = (case [#unConstrData x] (\ _ l (case l k)))` costs 87 bits with its let.

| file | shape | award | bits | steps | quick diffs |
|---|---|---|---|---|---|
| zero-best | base, f0 and f1 | 13,135 | 1767 | 353 | 0 |
| v-none-inline | no function at all, case written at each use | 15,360 | 2210 | 312 | 0 |
| v-op-only | `op` at each use, no f0/f1 names | 14,834 | 2026 | 406 | 0 |
| v-nof1-inline | f1 inlined, f0 kept | 14,030 | 1946 | 336 | not run |
| v-open-in-loop | find opens each element through a per-list opener | 13,845 | 1877 | 378 | 0 |
| v-nof1-op | f1 written as `op` at each use | 13,502 | 1826 | 365 | not run |
| g2 | opener handing over two fields and the rest | 13,280 | 1757 | 396 | 0 |
| v-ref-by-op | purpose handed to find by `op` | 13,258 | 1773 | 373 | 0 |
| v-base-cred | base plus credential-of-output reader | 13,221 | 1775 | 359 | 0 |
| g3 | f0, f1 and `op` together | **13,137** | 1766 | 365 | 0 |
| p-c2 | g3 with `unit` as the dummy argument | 13,140 | 1762 | 365 | 0 |

- With no functions the run time falls 283 but the code grows 443 bits (57 bytes, 2,508).
- What `op` earns: `[op [op K]]` opens the context and the transaction at once and is itself the program, so the outer `\ ctx` goes
  (59 bits saved). `(case r [op K])` opens the first element of a list for 34 bits plus K.
- What it costs: a pair of parts through `op` is 47 bits against 32 for f0 and f1, so with f0/f1 kept it only breaks even.
- ramosn's gain over g3 is elsewhere: `cred` reads key hash or script list in one function (no rebuilding of the key credential), and
  find takes the element's key and rest from a continuation.

## Part 2: on ramosn's entry (1750 bits, 3,278 of run time; 1743 bits saves the next byte)
| file | change | award | bits | run time |
|---|---|---|---|---|
| r-orig | rebuilt from named parts | 13,002 | 1750 | 3,278 |
| r-start | refund time through `op (\ a _ a)` | 13,002 | 1750 | same: both forms are 40 bits |
| r-lov3 | shared lovelace reader `lov q`, no `ada` let (0 diffs) | 13,036 | 1740 | 3,355 |
| r-own-let | own output let, also the refund fallback | 13,039 | 1750 | 3,314 |
| r-share-self | `[s s]` bound once for both miss branches | 13,060 | 1754 | 3,292 |
| r-lov+own-let | both of the above lets | 13,080 | 1740 | 3,400 |
| r-snd | `#sndPair` inside `op` | 13,131 | 1747 | 3,407 |
| r-lov+snd | | 13,165 | 1737 | 3,484 |
| r-range-op | range opened by nested `op` | 13,322 | 1774 | 3,465 |

Only r-lov3 had the quick test; the other rows are prices. `r-datum-1` fails a priced award and was not repaired.

- Near-miss: r-lov3 with ideal padding is 1736 bits. At 1735 it would be 219 bytes and about 12,991. One bit short, and still not 12,871.
- Swapping the marker `pk` for `ref`, `red` or `inputs` costs no bits and 3 to 9 of run time. Not safety-tested in full.
- Counted by hand and not built: a shared `[unC x]` helper (+37), find taking opened lists (+23 or more), hit returning the one-element
  list (+26), the time read by `cred` from the lower bound (+14), exchanging the K dummies for lets (0).

## Open
- One bit in the shared-lovelace form. `candidates/ram-open` was searching that seed exhaustively when this was written.
- My own small-term search on ramosn's entry (`beam/exs.py`) did not cover every position; its silence proves nothing.
