# Mining the posted entries (r2-mine, 2026-12-28)

No hybrid beat 12,856, and exact hybrids stop at 13,157. Cost per part for six entries, and readable rewrites, are in
`candidates/r2-mine/` (`parts.py`, `annotated/`). The cheapest version of every part adds up to about 12,290 (inexact), and the parts don't
combine, so 10,000 isn't reachable by recombining posted ideas.

- Exact self-award: `(case [#unConstrData CRED] (\ t (case t #headList #listData)))` is ramosn's (230 bytes). Credit them.
- Near miss: letting the tag pick the last operation is 12,724 (hash-only), but an award naming `Constr 0 []` lets the poster take the money
  early. UNSAFE. The cheapest fix found costs the whole saving. With the exact check the crash is free but the design is 13,266.
- `datum` is a safe marker only when the self-award check opens the result twice, or with ramosn's opener.
- Judge gap: MoFayaz's 560-byte entry is SAFE on today's 274 cases, but finds the lock by "the only input with an inline datum".
  `gaps.py FILE..` shows the cases where it and the real contract disagree. Reported on the thread 2026-12-28.

Second push on the exact 13,135 base (`candidates/lead-b/zero-best.src`): nothing cheaper. "Tag picks the last operation" is 13,091 without the
`Constr 0 []` check (UNSAFE) and 13,223 with it. 82,944 generated mixes (`comboz.py`) stop at 13,135. Saving 8 bits is possible but adds about 11 steps.
