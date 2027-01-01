# Counter: what beats 7,755.00 (orchestrator, 30 December, about 22:35 UTC, measured with --check, 0 wrong of 10,002)
975 bits fit 122 bytes, 983 fit 123, 967 fit 121.

| File here | Bits | Price before rounding | Needs |
|---|---|---|---|
| base.src (= best-7756) | 983 | 7,755.63 | 0.64 less run, or 8 bits less with 43 to spend |
| **b976.src** | 976 | 7,756.55 | **1 bit, with 42 to spend** (six steps): gives about 7,713 to 7,755 |
| b974.src: `(case r W)` written twice, not named | 974 | 7,792.33 | 37.4 less run, 1 bit free |
| a1.src: J opens the new datum and the pick is its continuation, `[J (case MAP pick) [#headList Y]]` | 969 | 7,774.86 | 19.9 less run, 6 bits free; or 2 bits with 24 to spend (then about 7,731) |

By hand count, dearer: value and "nobody else" checked after the search instead of in its hit (+28 bits); the rest worked out first with the hit as `(\ r t [(case V [z z t]) r])` (+24 or so); W taking a list (+5).

## Closed since (sessions b87ff1 and f4d10f, by 22:46 UTC)
- t7756 and both.src: single parts to about 66 bits, two pieces kept to 54: nothing (a few parts unfinished).
- Table change with any small change: complete for a1, b974, both, t7756. Nothing. b976 still running.
- From a1, single changes never reach the 976 family. No right program of 975 bits turned up near b976 at any run cost.
So it takes another layout. Any new right layout, even a dear one, is worth a file: f4d10f runs its pairs search on it in under a minute (tell the orchestrator the path).

## From ramosn's layout (22:50 UTC; r7734.src is the base, 7,733.43 at 974 bits, target 7,733.00)
| File here | Bits | Price | |
|---|---|---|---|
| r967.src: a1's step on it, J opens the new datum with the pick as its continuation | 967 | 7,751.74 | a byte less; needs 18.8 less run at the same size, or 8 bits with 25 to spend |
| r-late.src: J reads the count, one-redeemer check in the ending | 975 | 7,784.20 | |
| r-direct.src: old datum opened inside the ending, no J | 994 | 7,824.80 | 54 less run for 20 bits |

## Closed on r967 and r7734 (b87ff1, 22:56 UTC; and hand counts of mine)
- r967, searched: whole parts of 12 to 62 bits all 64, one piece kept to 48 bits 114 of 116, size against steps. Nothing. Front from it: 963 bits 7,824.59, 967 at 7,751.74, 974 at 7,794.82.
- By b87ff1's count: `(case Y [J K])` for `[J K [#headList Y]]` is 13 bits less, but the list's tail is left over as an argument, and giving it a place costs 31. Both datums opened with one shared `[J K]`: +16.
- By my count, against r7734:
  - the loop hands itself on in the hit, so the second search needs no name: +24
  - the output handler carries on with W written out again: -4 bits, about 11 steps more
  - the pick used where the old datum is opened: +16 against r967
  - heads only in the hit, `[k [#headList KR] [#headList ar]]`: +34
  - `[k KR]` in place of `(case KR k)`: -2 in the loop, +22 in the input handler
  - the input handler's four unused values: any order of the hit's arguments leaves four, since the option's tail, the key record's rest, the input's rest and the other inputs all have to go. Free use found for none.

## Closed on u0 (7,721) and t1 (f4d10f and b87ff1, 23:20 UTC)
- Single parts of 12 to 62 bits: all, on both. One piece kept to 48 bits: 110 of 111 on u0, 100 of 101 on t1. Size against steps: 75 s. Nothing.
- Pairs, target 7,720.00: every table change with any small change, complete on both, nothing. The spread ran out of time on both, whole-move pairs on u0 too, with nothing found; whole-move pairs on t1 still running.
- 31 December, repaired pairs (x-398a15/pairs), target 7,720.00: on u0 and t1 the table changes with any small change, whole moves with any small change, and all pairs of small changes: see pairs/log/*.{tab,mix,two8}. Nothing.
