# Brief for every n1-* agent (2026-12-28, Round 1 closes 20:00 UTC)

Goal: a UPLC contract that behaves exactly like Gigsy's real escrow, cheaper than the record: `candidates/gigsy-217.src`,
12,856 lovelace (217 bytes, 1719 bits, 352 steps, 3308 of run time). A new record needs **12,727 or less** (3 bytes, or 130
lovelace of steps). The operator's stretch aim is 10,000, so prefer a big structural change over polishing.

Read first: `guides/challenge.md`, `guides/landscape.md`, `lab/uplc.py` (top: the notation), `candidates/gigsy-217.src`, and the
real contract `third_party/Gigsy/bounty/bounty/validators/escrow.ak` (only the validator matters, not the tests).

## Costs
44 lovelace a byte (5.5 a bit), 6.9 a machine step (every app, var, lam, case, con, builtin, force evaluated). Bits: var 12;
lam/app/force/delay/error 4; builtin 11 (headList/tailList/dropList 15 with their force); case 4+1 and +1 a branch; constr 12+1 and
+1 a field; int 18; unit 10; bool 11; `$` about 27 (aligns to a byte). equalsData about 65 lovelace, other builtins 2-13.
`case` on a pair or non-empty list hands its parts to branch 0; a missing branch fails. Refund steps are free, refund bits are not.

What each job costs in the record (price it falls by if deleted, which would be UNSAFE): lovelace 1825, one-lock 1331,
signature 686, deadline 660, self-award 448. Deleting one-lock AND deadline still leaves 10,821.

## Known dead ends (do not redo)
Head-of-dropList accessor using the constructor tag; two passes over the inputs with a ref comparison (+46 bits); one helper for
opening ctx and tx (+11); unMapData instead of lookupCoin (+37); valueContains (wrong when the lock holds tokens); counting locks
through the redeemers map (wrong with other scripts); `purpose` or `red` as the "underpaid" marker (unsafe; `datum` is safe);
rebuilding the redeemer with constrData (14,011); right fold (13,391); full CPS opener (14,603); reordering lets for `$` padding.
Other sessions are on Q2-Q11 and Q13: local rewrites, superoptimiser, path sharing between refund and award, nil-as-answer,
the opener basin, packed find argument, fewest steps. Your idea must stay different from those.

## Rules
- Safety is absolute. Never drop or weaken a check, even one the judge misses: same answer as the real contract on every
  ledger-valid transaction. Agreement is per TRANSACTION: a transaction passes only if every lock's run passes, so with two
  locks it is enough that one run refuses. Say plainly when a cheap variant is unsafe, and name the file UNSAFE-*.src.
- Write only in your own directory `candidates/<your session name>/`. Do not touch other directories, `lab/`, `bin/`, other claims.
- No git commits, no GitHub or other posting, no web posts, no subagents.
- The machine is shared by about 20 agents: at most ONE CPU-bound process at a time, none longer than about 5 minutes.
- Test with `.venv/bin/python candidates/n1-tools/check.py FILE.src` (price plus quick safety test, seconds). Add `--full` only
  when the quick test has 0 differences and the award is 12,856 or less. A price without a clean quick test is not a result.
- Count bits by hand before writing code: price the pieces you add and remove. Iterate: a first version that loses by 40 bits
  is a start, so try to find what else the new shape makes redundant. Try at least 6 genuinely different variants.
- Claim your entry first: `bin/ar --session <name> claim <ID> --why "..." --max-runs 12`, and keep the token it prints. Only for a
  candidate that passes --full at 12,856 or less, record it: `bin/ar --session <name> measure --help`, then measure the entry.
- Do NOT close the entry; the lead does. Write your memo to `inbox/<ID>-<session>.md` (under 60 lines): the idea, variants tried with
  award / bits / quick-diff counts, why it wins or loses in bits and steps, what remains open.
- Stop by 18:55 UTC (`date -u`), or earlier when the idea is decided. Send nothing partway.

Final answer (under 250 words): claim token; best SAFE award and its file; best unsafe or unfinished near-miss and what it
lacks; the verdict (confirmed only at 12,727 or less with --full clean, otherwise refuted, with the bit accounting that says why);
any trick, even a 5-bit one, that could be combined with the 217-byte record.

## Update: hash-only versus exact self-award (18:00 UTC)
The record compares only the winner's 28-byte HASH with the poster's key. The real contract compares the whole credential, so it
allows an award to a SCRIPT address whose hash bytes equal the poster's key hash; the record refuses it. No money can be stolen, but
it is a real difference. check.py now prints EXACT or HASH-ONLY. The exact form of the record is
`candidates/r2-ledger/exact-red.src`, 13,177. Report your best price for BOTH kinds, always labelled. A shape that gets exactness
nearly free is a valuable result in itself.

## Update 2 (18:10 UTC): EXACT entries only
Ryan's public post on the thread says the next entry will match the real contract, so only EXACT candidates count now. The live target
is still 12,727. If the organiser drops the hash-only entries (217, 221, 224) the record would be 13,572 and the target 13,436.
Best exact: 13,166 (1758 bits, `candidates/n1-object/v12-exact-lov-first.src`); 13,177 (1775) without the shared lovelace reader.
Exactness costs 50 bits: `[#constrData zero [#mkCons SIG nil]]` against one `f0` less, where `zero` is the tx's own tag and `nil` the
tail after the purpose. A cheaper way to tell key from script winner is now worth as much as any other saving.
