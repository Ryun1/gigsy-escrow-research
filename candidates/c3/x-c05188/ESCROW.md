# Escrow brief (session c05188, 31 December 2026)

Work from /Users/xxxx/auto-research/gigsy-escrow-research; paths below are from candidates/c3/. Read x-c05188/BRIEF.md first: its price, "Exact" and "Work" rules hold here, its list of contracts doesn't. The notation is at the head of lab/uplc.py.

**Nearest layout, 15:28 UTC:** e-pairs/d6b.src, 10,182.00, 1,460 bits. The case set is 17,418 now.
**Best:** escrow/best-10174.src, 10,173.78 before rounding, 1,463 bits, none spare. Rules: escrow/ours.ak, rules.js. A win is any less run at 1,463 bits, 1,455 bits with under 44 more run, or 1,447 with under 88.
**Read:** x-9ee18e/proofs/memo.md (why it's exact), x-9ee18e/escrow2/memo.md (price of every part, ten other frames), x-c05188/e-rows/memo.md (every choice inside this layout, solved: it's the best set), x-c05188/e-cuts/memo.md (what each check costs), the escrow parts of BLOCKS.md.
**The idea that won:** a condition doesn't need a test if it chooses the kind of value the next step gets; the wrong kind fails in a builtin already there. One choice can prove two facts.

## State when the work stopped (1 January 2027, 15:00 UTC)
**Nothing found under the live 10,173.78.** Nothing right and cheaper is waiting to be posted. No file of this session has had the full check, a batch check or a blind attack, because none was a candidate.
**Nearest right layouts** (0 wrong of 17,418; 0 differences in coord-f46f26/deadline/extra_field.py): e-pairs/d6b.src 10,182.00 at 1,460 bits (needs 5 bits less at under 35 more run, or 9.0 less run at up to 3 more bits), e-tag/two-a.src and two-b.src 10,209.74 at 1,458 (3 bits less at up to 7.2 more run), e-sign/pick.src 10,209.74 at 1,462. Prices of all pieces: PARTS.md.
**Closed, by hand and by search, each with its limits in its memo.md:** e-wo, e-refund, e-sign, e-tag, e-pairs, e-relax, e-rows, e-fetch, e-left, e-three, e-steps, e-last, e-pay, e-pick, e-blind, e-blind2, e-one; repair runs in e-cuts. Small changes round d6b: 900 variants, one more change each, nothing (BLOCKS.md).
**Partly covered:** the last step by price, e-joins/memo.md. Complete for the parts we knew; several new parts were cut off. After that memo was written, two more runs finished with nothing: `nil` with #constrData, and `bnd` with `red` (e-joins/runs.txt).
**Open, in the order to take them:**
1. e-joins2: a faster engine (pj2) is built, no full-size search run. Only two-a has come back as a control, and on a build from before a fix; the live tie and d6b haven't yet. Its memo.md ends with the exact command ("To carry on"): the controls come first.
2. The runs left of e-joins: `cd candidates/c3/x-c05188/e-joins && ./queue2.sh s2 s3`. It repeats the two that are done, about a minute and a half, and goes through the slot by itself.
3. Two or more places at once: 9ee18e's x-9ee18e/etyped/, not finished.
4. f46f26's two-step on x-9ee18e/oneredeemer/UNSAFE-base-no-tag-no-single.src: see BLOCKS.md for how far it got.

**Who has what (leave the others' parts alone, but think about the whole program):**
| Part | Folder |
|---|---|
| search W and opener O, what O leaves behind | x-c05188/e-wo |
| redeemer's tag, from UNSAFE-1448-T | x-c05188/e-tag |
| poster's signature | x-c05188/e-sign |
| own input's value, the payment's structure | x-9ee18e/ownvalue |
| one redeemer | x-9ee18e/oneredeemer (finished: 36 bits, a win needs 33) |
| getting from the context to datum, redeemer and transaction fields | x-c05188/e-fetch |
| winner isn't the poster, and pairs of facts | x-c05188/e-pairs |
| deadline, start and the refund path | x-c05188/e-refund |
| the payment and own input, on d6b | x-c05188/e-pay (finished) |
| new last steps on d6b | x-c05188/e-last (finished) |
| award and refund as one expression | x-c05188/e-one (finished) |
| every last expression by machine, by price | x-c05188/e-joins (finished), x-c05188/e-joins2 |
| a fresh layout, blind | x-c05188/e-blind2 (finished) |
| new frames with a check left out | x-c05188/e-relax |

**Work:** every idea in a table with bits and run by hand on both paths (the price is the average over the scored transactions); build all within 60 lovelace. Check: `candidates/c3/tools-b87ff1/check.sh escrow candidates/c3/x-c05188/FOLDER/FILE.src` (path from the repo root), 0 wrong of 17,418. Wrong programs are named `UNSAFE-*.src`. x-c05188/fractions/price.py prices a program in under a millisecond.
Anything over 10 s of CPU goes through x-398a15/slot.sh, in parts of about a minute; the queue is long. Don't stop programs you didn't start; stop your own by process number, never by a name pattern (pkill -f). No agents of your own, no commits, nothing posted or sent, nothing outside your folder. The escrow's design isn't to be shown anywhere outside.
**A find:** hand back at once with path, price before rounding, bits, sha256, and why it's exact in words: each redeemer (tag 0, 1, 2 and up; no field, one, more), each credential tag, no start and an infinite start, more than one redeemer, other purposes. Don't run keep.sh. Otherwise finish with memo.md and a reply of at most 20 lines: nearest programs, what each lacks, what you didn't check.
