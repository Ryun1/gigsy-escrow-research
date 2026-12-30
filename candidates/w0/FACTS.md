# Brief: ledger facts we don't use yet (W24, W25; 29 Dec, stop 22:30 UTC)

Repo root: /Users/xxxx/auto-research/gigsy-escrow-research. Work from there. Two agents have the same question and work separately; compare nothing with each other.

## The question
Several real savings came from something the ledger guarantees, not from shorter code: outputs are always Constr 0, so an output comparison proves a tag; every contract that runs is in the redeemers map; the validity start's closure is always `Constr 1 []`. **Is there a guarantee we don't use yet that makes a part of the contract unnecessary, or lets a cheaper value stand in for it?** Pairs count too: one fact may turn two checks into one.

## Programs
- `candidates/x0/base-11038.src` ("snap5"): best exact, 11,038, 1,511 bits, 281.8 steps.
- `candidates/y0/mix/h/c10.src`: 11,047, 1,510 bits. **Target 1: 4 real bits less at no extra step gives 11,003.**
- `candidates/r3-orch/UNSAFE-10937-notag.src`: 10,937, NOT exact: nothing proves the award's redeemer tag is 0. In that file `fields18` is the redeemer's tag and `tag19` its fields. **Target 2: prove that tag.** Known proofs cost 15 to 18 bits. 190 bytes allow about 9 more bits at the same speed (about 10,981).
Padding counts: `.venv/bin/python candidates/w0/padof.py FILE..`.

## Read first: what is known already. List only what's new.
- `inbox/Q52-x10.md`: which checks the ledger implies, with source lines. Its finding: every check in the program has a ledger-valid transaction that only it stops. So don't look for a check to drop. Look for a fact that makes one **cheaper to prove**, lets one comparison do two jobs, or gives a needed value for free.
- `candidates/w13/leftovers.md` (Q94): every value in the program with a guaranteed shape, and who uses it. The closest list to what you need.
- `inbox/Q26-n2-dontcare.md` and `inbox/Q43-x1.md`: ordering, uniqueness, constants reached through the context.
- `candidates/w0/PAIR.md`: prices, sizes, facts, tools, rules. Its question and stop time don't apply. `candidates/x11/TOOLBOX.md`: tricks.
- The reference: `third_party/Gigsy-round2/bounty/round-2/validators/escrow.ak` and `plain.ak`.
- Ledger source, saved: `candidates/r2-review/ledger/` (Conway, Babbage, Alonzo, Dijkstra). If a file you need isn't there, you may read it from the public repository IntersectMBO/cardano-ledger at commit ee2f709102d1aeab90997d2fb402e2cfbcbba91b, or plutus-ledger-api in IntersectMBO/plutus. Only fetch pages; send nothing about this project. Save copies in your own folder under `ledger/`, and don't run anything you download.

## What to produce
1. A table of guarantees that aren't in the files above: order, sorting, uniqueness, non-empty fields, minimum values, constructor tags, field counts, fields that repeat the same data, and what one redeemer implies about certificates, mint, votes, withdrawals and other inputs. Give each a source file and line, and say if it holds for every protocol version from 9 on.
2. For each opening, binder, comparison and leftover check in snap5 and c10: which old or new guarantee could make it cheaper, and the bits and steps if so. Include combinations.
3. The same for the two targets, in more depth.

## What a candidate needs
- A line in the ledger source that proves its fact. A fact that holds only in the test kit's model isn't enough, and neither is one the tests merely don't contradict.
- The reference's answer on **every** transaction a chain can produce, and on every one of the judge's transactions too, even those the ledger couldn't make. If the two disagree, it's out: say so.
- Exit 0 from `sh candidates/y11/verify.sh FILE`. Under 11,038, also `sh candidates/w0/run.sh check FILE`; full and judge are run by the coordinator's side.
- A refund mustn't walk the inputs.
Never drop a check because tests miss it. Name inexact files `UNSAFE-*`.

## Rules
Paper first; price freely; single test runs only, no searches or enumerations: the laptop is on battery. Claim your entry (`bin/ar --session wN claim QNN --why "..." --max-runs 6`), keep the token, don't close it. Write only in `candidates/wN/` and `inbox/QNN-wN.md` (under 60 lines, measured and estimated apart). No git, no posting, no subagents; don't read `.env`, `candidates/w0/SECRET`, or the other agent's folder or memo (W24: Q110; W25: Q111). Don't stop processes you didn't start. `rm` works only under /tmp.
Final answer, under 300 words: claim token; any exact program under 11,038, first; the best candidate with its fact, source line, bits and steps; how many new guarantees you found and which are worth keeping; what you'd say is now ruled out, and what isn't.
