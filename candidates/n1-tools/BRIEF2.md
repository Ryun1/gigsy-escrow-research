# Wave 2 brief (n2-* agents, 2026-12-28 18:25 UTC). Round 1 closes 20:00 UTC.

Read `candidates/n1-tools/BRIEF.md` first: its costs and rules all apply (own directory `candidates/<session>/`, claim your entry,
one CPU-bound process at a time, runs of about 5 minutes at most, no commits, posting, web posts or subagents, memo in `inbox/`, never
close the entry). Differences:
- Only EXACT candidates count: same answer as the real contract everywhere, including an award to a SCRIPT address whose hash bytes
  equal the poster's key hash. `candidates/n1-tools/check.py FILE` prints EXACT or HASH-ONLY.
- Base: `candidates/lead-b/zero-best.src`, 13,135 exact (223 bytes, 1767 bits, 353 steps, 3,323 of run time). Target 12,727. Any exact
  safe candidate under 13,135 is worth reporting, and gets `--full` plus `candidates/r2-ledger/redteam.py`, `candidates/r2-value/tokens.py`
  and `candidates/lead-b/datumwinner.py`. (`rm` is blocked: overwrite scratch files instead of deleting them.)
- Stop by 19:20 UTC (`date -u`).

## What 22 closed entries established (memos in inbox/)
- Each test is minimal ON ITS OWN by exhaustive search: payout ignoring tokens 168 bits, exact self-award 125, refund time 137, same
  credential 123. Gains can only come from one term doing two jobs, a smaller skeleton, or a different structure.
- Fixpoint overhead 86 bits. Flag `c` in find does three jobs: exactly-one-field check, switching on the double-lock check, choosing
  the result. Dropping it needs a separate field check (31-47 bits).
- If a search returns the matched element, the underpaid marker must be `red`, never `datum` or `purpose`.
- Cheap but UNSAFE near-misses: valueContains without a token cut 12,265 hash-only / 12,542 exact (`candidates/n1-exotic/UNSAFE-contains*.src`);
  whole-address one-lock check 12,614 hash-only, misses locks with another staking half (`candidates/n1-object/UNSAFE-address.src`); fused
  final comparison 12,724 hash-only, accepts redeemer Constr 0 [] (`candidates/n1-fusion/UNSAFE-a2-hole.src`).
- Dead: merged traversals, right folds, continuation-passing, result objects, packed job argument, arrays, serialising, tag as offset,
  reordering parameters, sharing f0 f0, two scans of the inputs, first-input-with-my-credential, combinators.

Final answer (under 250 words): claim token; best SAFE EXACT award and file; best near-miss and what it lacks; verdict (confirmed only at
12,727 or less with every check clean) with the bit accounting; any trick that combines with the 13,135 file.

# UPDATE 18:52 UTC: new base, 13,002 exact (this replaces zero-best.src)
`candidates/public/ramosn-221.src`, posted publicly by ramosn at 18:42 UTC: 221 bytes, 1750 bits, 367 steps, 3,278 of run time.
Readable generator with named parts: `candidates/orch/ramo2.py` (mode "poly"). Anything built on it must say in its memo: "based on ramosn's entry".
What is new in it:
- One opener with a continuation, `open = (\ k x (case [#unConstrData x] (\ _ fs (case fs k))))`, replaces both f0 and f1.
- `cred = [open (\ c _ (case [#unConstrData c] (\ t (case t #headList #listData))))]`: the payment credential as bare bytes for a key and as a
  List for a script. So exactness is nearly free, and the same reader serves the one-lock check, the self-award test and the refund time.
- find's per-element function is a continuation: `find = (\ k v c raw ..)` calls `[k (\ key rest ..) element]`.
- The underpaid marker is the poster's key (`cre`), which `cred` cannot open.
Targets, exact only: 12,727 for the record as it stands; about 12,871 beats ramosn by 1% if hash-only entries are removed.
1750 bits is 6 above a byte edge: 1744 bits or fewer at equal run time is 12,958; each further 8 bits is 44 less.
check.py's quick test now includes the fake-winner cases of lab/marker.py, and `--full` also runs tokens.py and datumwinner.py.
The machine is overloaded: no more than ONE busy process per agent, and searches of about a minute each unless a longer one is needed.
