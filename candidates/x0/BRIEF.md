# Shared brief for the Round 2 experiments x1 to x10

Work from the repo root: /Users/xxxx/auto-research/gigsy-escrow-research

## The contest
Cheapest Plutus V3 UPLC program (1.1.0, protocol version 11) that gives exactly the answer of
`third_party/Gigsy-round2/bounty/round-2/validators/escrow.ak` (readable twin: `plain.ak` beside it) on every transaction the ledger can produce.
Program = function of one Data argument (the script context), returns unit or fails. Agreement is per transaction: it passes only if every run in it passes.
A friendly, open contest on a test network; anyone may post a transaction our program gets wrong, so exactness matters as much as price.

- Published contract 25,818. Posted crown (ours) 11,472. Best exact in hand: **11,253**, `candidates/x0/base-11253.src` (194 bytes, 1529 bits, 298.8 steps). A different, blind design: 11,307, `candidates/x0/base-11307.src`.
- A new entry must beat the crown by 1%. What we want: exact, under 11,140, or better a new shape that goes far lower. A dearer exact program of a truly new shape is still a useful result: it can be crossed.

## Prices
Price = 44 lovelace a byte (5.5 a bit) + run time (about 6.9 lovelace for each evaluated app, var, lam, case, constant, builtin, force) + builtin costs (equalsData grows with what it compares).
Averaged over 12 ordinary awards: two inputs with the lock first or last, one signer, outputs = payment first (second in two of the twelve), change last. Refunds aren't priced; they must stay under 23,535.
Bits: var 12 (always, whatever its index). lam, app, force, delay, error 4. builtin 11 (headList, tailList, dropList, mkCons 15 with their force). case 5 + 1 a branch. constr 13 + 1 a field. small integer 18, unit 10, bool 11, `$` about 27.
Data constant: `(data CBORHEX)` = 10 + padding to a byte (1 to 8) + 8 + 8 a byte + 8.
So a variable costs MORE than a builtin: naming a builtin never pays, and each removed variable use saves 12 + usually an app 4.
`case` works on bool (false branch first), integers, lists (branch 0 gets head and tail; branch 1 is empty), pairs (one branch, gets both), unit and constr. A missing branch fails. A branch can be any function, including a bare or partly applied builtin.
Where 11,253 goes: size 8,536, run time 2,717. 51 variables = 612 bits, 50 apps, 43 lambdas, 22 cases, 26 branches. About 240 bits are code only a refund needs, 210 build the expected payment, 240 are the search helper, 145 the winner check.

## Tricks already in use (don't rediscover them)
- `open k x = case (case (unConstrData x) (\_ fs. fs)) k`: opens a record and hands head and tail to k; partly applied it is itself a case branch, so openings chain. `first = open (\a _. a)`.
- `search test raw`: loop whose step is the list's case branch. Running off the end fails. A hit returns the identity or bare headList, which then eats whatever argument waits next (the rest of the tx fields, giving the redeemers map).
- The expected payment is built once, `Constr tag (w : money : [NoDatum, None])`, and compared whole; using the redeemer's tag (or the winner credential's tag) as its constructor number proves that tag is 0, as ledger outputs are always Constr 0.
- The payment search is nested in the test that finds the lock's input. Award or refund is chosen by whether the redeemer has fields. The endings share one case that turns a remaining list or integer into unit.
- `headList (case (unConstrData cred) dropList)`: drops the tag's number of fields, so a script winner fails.
- Data constant kept in definite-length CBOR (`82 d87980 d87a80`): lab/r2/tohex.py does this.
- Lost in Round 1: generic builtin census (arrays, Values, bytes, hashes, serialiseData), other fixpoints, naming builtins, constr as a tuple, flag machines, pointfree by hand. Details if useful: inbox/Q12 to Q33, inbox/plutus-internals.md, inbox/outside-techniques.md.

## Points where programs go wrong
The winner is a full address and must match whole. Payment value = whole locked value, no datum, no reference script, any output position. Only a key wins, and not the poster's. An award must be the only entry in the redeemers map; a refund need not be. Several refunds may share a transaction. Native-script inputs have a script address and no redeemers entry. The lock may sit anywhere among the inputs; other inputs can hold look-alike datums and equal values. The lock may be a datum-hash lock (then the datum is still in the purpose, but not in the output). The redeemer must be exactly Constr 0 [address] or Constr 1 []. Datums may have a wrong tag, extra or missing fields, or huge or negative deadlines. Redeemers and datums are chosen by hostile people and may contain any piece of the transaction. Non-spends fail. Over 16.5M mem or 10,000M cpu fails.
Never drop or weaken a check because the tests miss it. If a check is redundant, say exactly which ledger rule makes it so.

## Test and price (the machine is overloaded: be light)
- `nice -n 15 .venv/bin/python lab/r2/price.py round2 FILE.src..` : price only. Use this most.
- `nice -n 15 .venv/bin/python lab/r2/check.py round2 FILE.src` : quick exactness test with counterexamples.
- Only for a file that is EXACT on the quick test and under 11,253: add `--full`, and run `nice -n 15 lab/r2/judge2.sh FILE.src`.
- `lab/uplc.py` has the notation (top of file), sizes and evaluator; `lab/r2/README.md` the kit.
One CPU-bound process at a time, none over 5 minutes, unless your task says otherwise.

## Rules
- Claim first: `bin/ar --session xN claim QNN --why "..." --max-runs 6`; keep the token it prints.
- Write only in `candidates/xN/` and your memo `inbox/QNN-xN.md`. Name inexact files `UNSAFE-*`. Never edit another folder, lab/, state/ by hand, or git. No commits, no posting, nothing sent to GitHub, no subagents. `rm` is blocked: overwrite instead.
- Think on paper with bit counts first, then build. Build at least four really different variants of your idea; when one fails, work out why and try its opposite. Don't fall back to polishing the base file: others are doing that.
- Stop after about 90 minutes of wall-clock time (`date -u` at the start), or sooner once the idea is settled.
- Memo (under 60 lines): what was tried with prices, bits, exact or not, why it won or lost, and which piece could be crossed into another design. Do not close the entry.
- Final answer (under 300 words): claim token; best exact file, price, bits, steps, test level; best inexact file and what it lacks; reusable pieces with the bits they save and where; one line on whether the idea is dead, and why.

## Added 22:45 UTC
- **The kit had a blind spot**: `--full` passed a program that let a redeemer `Constr 0 [script address, 32-byte hash]` pay a SCRIPT with a datum hash. Extra redeemer fields or odd tags can stand in for parts of the expected output. Reason about this for any design that reuses redeemer pieces or tags in the payment, and run `.venv/bin/python candidates/r2-blind-a4/trap.py FILE.src` (must print False).
- **Shared queue for checks**: `candidates/y0/run.sh check|full|judge FILE..` waits for one of two slots. Use it for every check, full and judge run. Pricing needs no slot.
- Another session is running Y1 to Y10 in candidates/y0 to y10: don't write there.

## New baseline
**11,153**: `candidates/x0/base-11153.src` (judge SAFE; full test being rerun by the crossing session). A target worth having is now under 11,042 (1% below). Its refund-only code is about 160 bits; a shorter way to reach the start time is thought to be the best target. Read it for its shape, but keep to your own idea.

## Second blind spot
The kit never gives the lock's own output a stored reference script. Run `.venv/bin/python candidates/x1/trap_refscript.py FILE.src` (must print [1, 0]) on anything that reads the lock's datum or script field.
Fixed at 23:21 UTC: lab/r2/gen.py now has the suite "a script stored on the lock". Rerun any earlier quick or --full result for a program that reads the locked output's tail.

## Newest baseline: 11,038
`candidates/x0/base-11038.src` (191 bytes, 1511 bits, 281.8 steps). The award ends in `#chooseList`, applied to three waiting arguments: leftover redeemer fields, tail of the redeemers map, raw range. The goal is under 11,000. Also run `candidates/x10/witness.py FILE.src` on anything promising: about 40 sharp hand-made transactions, fast.

## Fast checker (23:58 UTC): use this instead of the queue
`candidates/x0/fast/fast.sh FILE.src..` compares programs with the reference on about 150,000 transactions, about 8 seconds each, no queue. Calibrated: 0 wrong on three programs that passed --full, and it catches the 15 known-unsafe files it has judged (z5-serialise uses builtins it can't run; since 00:15 UTC such files are listed as NOT CHECKED, and ifThenElse is supported; results before 00:30 UTC on programs with a `constr` of 2 or more fields were wrong, fixed since). Its evaluator agrees with the kit's engine on 338,400 runs of 2,700 real and mutated programs (`difftest.py SEED N`). An `UNSAFE-` name on x4's F, H and m files only means untested. Still run --full and the judge before calling anything ready to post.

## Where things stand (29 Dec, 00:00 UTC)
ramosn took the crown at 11,332; our 11,124 (`base-11124.src`) took it back at 23:43 UTC and is the live crown. A rival now needs 11,012 or less, and our answer to that would need 10,901 or less. So aim for 10,900. Best in reserve: `base-11038.src`.

## Fast checker, 01:10 UTC: runs every builtin
Same command. Programs the fast evaluator can't run (serialiseData, Value and byte builtins, other arithmetic, other constants, force/delay) are now judged by the kit's own engine on 24,161 stored transactions, 10 to 20 s each on a loaded machine. z5-serialise is caught (67 wrong). In `.src`, force is `(! x)` and delay is `(~ x)`.
Shared page for all sessions: inbox/r2-coordination.md.

## X8's region results withdrawn (29 Dec)
The refill tool had faults; see the note at the top of inbox/Q50-x8.md. Single regions of 11,038 and a cheaper `[None]` are open again until the rerun.
