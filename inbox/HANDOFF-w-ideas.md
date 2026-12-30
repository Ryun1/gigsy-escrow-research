# Handoff: the architecture ideas, 29 Dec 2026, 21:50 UTC

For a fresh session. Best exact contract: **11,038**, `candidates/x0/base-11038.src` ("snap5"), posted. The crown is ours at 11,124; replacing it takes 11,012 or less. The user's goal is an exact contract under 11,000 (10,901 or less would also answer a rival at 11,012). Nothing here gets there, and I know no route to it.
"Exact" below means every quick check that existed at the time. Full and judge weren't run on most files, because they were over 11,038. Prices come from each entry's memo.

## Ideas tried, and why each lost
| Entry | Idea | Best exact | Why it lost |
|---|---|---|---|
| Q43 X1 | read constants out of the transaction | 11,352 | 13 bits saved, 243 of run time added |
| Q44 X2 | fold checks into one integer | 11,132 | adding two tags costs 31 bits, a tag fed to a builtin 15 |
| Q45 X3 | field paths as digits | 14,948 | the interpreter costs 350 bits and runs slowly |
| Q46 X4 | consume each argument as it arrives | 11,320 | award and refund need the lists in different orders |
| Q47 X5 | one loop for every list | 11,388 | the search helper is already the smallest found |
| Q48 X6 | refund as a kind of award | none below 11,124 | refund-only code is just 151 bits |
| Q49 X7 | opening a record as a search | 11,220 | telling lists from records costs more than it saves |
| Q51 X9 | builtins as case branches | 11,131 | no cheaper builtin for any job |
| Q52 X10 | drop checks the ledger implies | 11,406 | every check has a possible transaction only it stops |
| Q69, Q71 X11, X12 | designers who knew the tricks, not the layout | 11,300; 11,258 | both came back to our structure |
| Q73, Q74 W1 | transaction as one flat list; as a tree | 11,661; 12,328 | the chaining loop costs 64 bits to save 23 |
| Q75 W2 | compare the deadline as bytes | none kept | the sign repair costs the 28 bits it saves |
| Q76 W2 | slow, small refund | 11,145 | going down first fields in a loop costs 130 bits |
| Q77, Q78 W3 | read serialised bytes; integer arithmetic | 12,480; 11,751 | serialising costs 647 of the 772 it could save |
| Q79 W4 | Value builtins as sets | 12,161 | over 100 bits of glue |
| Q80 W4 | recursive opener | 11,145 | the recursion costs 87 bits to save 64 |
| Q81 W5 | running out of budget as the refusal | 11,390 | refusals are nearly free already (error is 4 bits) |
| Q82 W5 | force and delay as calling convention | 11,147 | 8 bits and 2 steps a pair |
| Q83, Q84 W6 | constr as control word; association lists | 11,849; 11,524 | set-up costs 70 bits; only the inputs gain from a key |
| Q85, Q86 W7 | tag-0 opener; opener that hands out a searcher | 11,588; 11,502 | exceptions cost 100 bits; unused searchers must be dropped |
| Q87 W8 | two key facts from one comparison | 11,089 | every layout makes two key comparisons anyway |
| Q88 W8 | check the payment without building it | 11,694 | the datum and script checks cost 215 or more |
| Q89, Q90 W9 | no helpers; one pattern matcher | 11,565; 16,568 | three loops written out; the matcher adds 453 steps |
| Q91, Q92 W10, W11 | blind, usual parts banned; at most two searches | 11,463; 11,192 | lifting the bans leads back to our shape |
| Q94 W13 | use leftovers with a known value | table only | the best use costs 23 bits |
| Q96, Q100 W14, W18 | last case accepting other values | 11,168 | the refund loses what the ending gains |
| Q97, Q98 W15, W16 | prove the award tag in 9 bits | 11,038 (tie); 11,091 | every proof found costs 15 bits or more |
| Q101 X14 | other calling conventions for the helpers | 11,082 | another session's entry: see its memo |
| Q102 W19 | helper that opens and searches | 11,082 | no search starts on a list that was just opened |
| Q103 W20 | one descent through the transaction | 11,190 | the cheaper nested shape fails on 100 refunds at once |
| Q104 W21 | other openers, or none | 11,129 | ten records need opening at 16 bits a call |
| Q105 W19 | contract inside the own-input test | 11,214 | leaves one search hit idle, 17 to 19 bits |
| Q106-Q108 | three fresh designers | 11,327; 11,402; 11,395 | the first two include one swap I made; one designer found our helpers again |
| Q109 W23 | a hit that returns what waits | 11,181 | pays 50 bits for three heads to save 23 |
| Q110, Q111 W24, W25 | unused ledger facts | 11,401; 11,200 | naming a value costs 12 bits; none replaces anything dearer |
| Q112 W26 | use the four unused arguments | 11,133 | found a near miss instead, below |
| Q113 W27 | prove the leftover fields empty early | 11,167 | naming them costs 16 bits before anything reads them |
Q99 (my searches) has its own memo, with the queue still to do.

## The open near miss
`candidates/w26/UNSAFE-tail-c10.src` and `UNSAFE-tail-snap.src`: the whole redeemers map waits and the award ends in `#tailList`. Still needed: proof that the redeemer's leftover fields are []. Estimated room at no extra step and with the best padding: 11 bits on snap5's form gives about 11,007, 3 about 10,963; 14 on c10's form about 11,016, 6 about 10,972. The cheapest proof found by hand is 26 bits. Two traps: these files fail even honest awards as they stand; and leftover fields in NoDatum's slot let `Constr 1 [w, hash]` through unless the tag is proved too.
The older one: `candidates/r3-orch/UNSAFE-10937-notag.src`, which lacks a proof that the award's tag is 0.

## Facts about snap5 worth knowing
- 191 bytes, 1,511 bits, 281.8 steps. Two helpers (`search`, `open`), and three searches. Each search's hit is `#headList`, which takes the head of the list waiting next: the redeemers map, the outputs, the winner's key hash. A layout that leaves one hit idle loses 17 to 19 bits.
- One `#chooseList` at the award's end proves both "no leftover fields" and "one redeemer".
- `case .. error unit` accepts [], true, 1 and an empty `constr 1`.
- It discards four values on both paths, three of them always []. No award ending of up to 31 bits absorbs even one (24830's search).
- Price: 44 a byte, about 6.9 a step. A mention of a variable is 12 bits plus the node that holds it, which is what sinks most small ideas.

## Checks
- `sh candidates/y11/verify.sh FILE..` runs all eight quick checks and exits 0 only if all pass. `candidates/w0/run.sh check|full|judge` still come after it before posting.
- **Nothing that grows with the inputs may run on a refund**: many refunds in one transaction run out of budget. The judge misses this; `candidates/w20/batch.py` (inside verify.sh) catches it.
- Files called `UNSAFE-*` aren't exact. Never post hash-only or inexact contracts, and never drop a check because the tests miss it.
- `candidates/w0/SECRET` holds the routes of planted test programs. Once read, those plants no longer count as blind tests: a new build needs new ones.

## What I'd do next
1. See whether 24830 found an award ending within the room above. That's the only lead I know that reaches the crown.
2. Finish the search queue in `inbox/Q99-w17.md`.
3. More hand work on the tag, the spare arguments or the leftover fields isn't worth it: four agents ended on the same 12-bit cost.
