# Brief for the blind designers W10 and W11, 29 Dec

Your value is that you have NOT seen the existing solutions. Work from the repo root: /Users/xxxx/auto-research/gigsy-escrow-research
You may open ONLY: this file, `candidates/x11/TOOLBOX.md` (ledger facts, costs, tricks), `lab/uplc.py` (notation at the top, sizes, evaluator), `lab/r2/` except `selftest.py` and `MAINTAINER.md`,
the real contract `third_party/Gigsy-round2/bounty/round-2/validators/escrow.ak` with `plain.ak` beside it, `third_party/Gigsy-round2/CHEAPER.md`, and your own folder.
Do NOT open anything else in candidates/, or inbox/, guides/, docs/, data/, state/, git history, the memory directory or the GitHub thread. Don't list processes or other folders: the names give things away.

Task: the cheapest Plutus V3 UPLC program (1.1.0, protocol 11), a function of one Data argument (the script context) returning unit or failing, that gives exactly the real contract's answer on every transaction the ledger can produce.
An open, friendly contest on a test network: anyone may post a transaction your program gets wrong, so exactness matters as much as price. The published contract costs 25,818. The best known is about 11,000.
Price = 44 lovelace a byte (5.5 a bit) + about 6.9 a machine step + builtin costs, averaged over 12 ordinary awards (two inputs with the lock first or last, one signer, the payment first or second, change last). Refunds aren't priced but may not cost over 23,535.

Careful points: the winner is a full address and must match whole. The payment's value must equal the whole locked value, no datum, no reference script, at any output position. Only a key wins, and not the poster's. An award must be the only entry in the redeemers map; a refund need not be.
Several refunds may share a transaction. Native-script inputs have a script address and no redeemers entry. The lock may sit anywhere among the inputs; other inputs can hold look-alike datums and equal values. The redeemer must be exactly Constr 0 [address] or Constr 1 [].
Datums may have a wrong tag, extra or missing fields, huge or negative deadlines. Redeemers and datums come from hostile people and may contain any piece of the transaction. Non-spends fail. Over 16.5M mem or 10,000M cpu fails.
Trap most designs fall into: a redeemer `Constr 1 [winner, hash]` paid with that datum hash, when leftover redeemer pieces stand in for parts of the expected output. Never drop a check because the tests miss it; if one is redundant, name the ledger rule.

Method: sketch at least five really different organisations with bit counts before coding. Build the best three. Then improve the best two.

Tools, all through `sh candidates/w0/run.sh`: `price FILE.src..` (instant); `fast FILE.src..` (about 150,000 transactions, 8 s a file; NOT CHECKED means it can't run a builtin you used, so use `check`);
`check FILE.src` (shared queue); `full FILE.src` and `judge FILE.src` only for your final best, if it is under 11,300; `cpu CMD..` for your own searches, each under 3 minutes.
Run every test you normally would, including slow ones, never fewer. Start independent checks in one tool call; the slots queue them, so never go round the slots. Your own measuring scripts should finish in about a minute unless a reliable answer needs longer.

Rules: claim first with `bin/ar --session NAME claim ENTRY --why "blind design" --max-runs 12` and keep the token. Write only in `candidates/NAME/` and `inbox/ENTRY-NAME.md`. Name inexact files `UNSAFE-*`. No git, no web, no posting, no subagents, don't close the entry, don't stop processes you didn't start. `rm` is blocked: overwrite instead.
Stop at 03:30 UTC (`date -u`) at the latest. If you see another program or price by accident, say so in the memo.
Memo under 50 lines: organisations with sums, programs with price, bits, steps and test level, what you learned; keep measured apart from estimated.
Final answer (under 250 words): claim token; best exact file with price, bits, steps, test level; every other exact shape with its price; best near-miss and what it lacks; the organisation in a few lines, especially anything unusual.

## Update: the fast check now covers more
`run.sh fast` now also judges serialiseData, Value and byte builtins, arithmetic, other constants, force and delay. Such programs run on the kit's own engine ("kit engine:" lines) with 24,161 transactions, not 150,000, so also run `run.sh check` on anything good.
Rerun any file that got NOT CHECKED earlier. Write force as `(! x)` and delay as `(~ x)`: `!~x` and `!(~ x)` don't parse.
