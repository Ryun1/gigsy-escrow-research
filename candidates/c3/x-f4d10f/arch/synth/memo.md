# synth: whole programs from nothing, for contracts with a loop (f4d10f, 30 December 2026)

**Correction, 23:25 UTC.** The bound could be too high for programs with openers, or with helpers through several records. It's fixed (`self.unit` in loopdp), and the runs were repeated: same answers. Not repeated: a value helper to 3 with an opener to 2, for owner (all) and time-lock (2 of 4 parts); those count as open. Old log: `sweep-before-fix.log`. Details and an audit of the bound: ../synth-pay/memo.md.

**No contract got cheaper. The search finds the best known owner and time-lock from nothing, and shows that nothing in a described class of programs is cheaper.** It also wrote one time-lock layout I hadn't seen here (4,995.64, a tie). Nothing went to keep.sh.

| Contract | Best known | Cheapest the search finds | Below that, in the class |
|---|---|---|---|
| secret (`floor-copy/`, unchanged) | 2,233.33 | 2,233.33 | nothing |
| owner, any | 3,306.51 (fails batches) | 3,306.51, same program | nothing |
| owner, a miss at most 3,252 mem and 1,980,467 cpu | 3,349.59 | 3,349.59, best-3350's layout | nothing |
| time-lock | 4,995.64 | 4,995.64, another layout | nothing |
| time-lock without a helper | 5,349 (best-4996 with its helper written out by me) | 5,238.73 | nothing |

## Programs it wrote (`found/`)
All 0 wrong of 10,002 with --check. any.sh and keep.sh not run. Predicted and measured price agree to 0.01.
| File | Bits | mem, cpu | Price | batch.py | |
|---|---|---|---|---|---|
| tl-loop-in-argument-4996 | 699 | 12,522, 4,342,927 | 4,995.64 | clean | tie; see below |
| tl-693-5004 | 693 | 13,214, 4,511,617 | 5,003.74 | clean | price and bits of stack/tl-fA; context opened twice |
| tl-opener-5028 | 687 | 14,110, 4,749,641 | 5,028.60 | clean | one opener, `[o [o [o K]]]`. 12 bits less than the best, but 1,588 mem and 406,714 cpu more: 121 dearer to run, two bytes saved |
| tl-nohelper-5239 | 764 | 10,826, 4,189,595 | 5,238.73 | clean | cheapest without a helper: 65 bits too many |
| ow-clean-3350 | 485 | 6,469, 2,833,961 | 3,349.59 | clean | |
| UNSAFE-ow-3307 | 478 | 6,401, 2,901,111 | 3,306.51 | 472 mismatches | the known one |
| UNSAFE-ow-opener-3475 | 483 | 8,241, 3,154,035 | 3,474.91 | 7,827 mismatches | cheapest with an opener |

**The new layout.** The signer loop sits inside the argument that gives `opens`: `(case DATUM_FIELDS (\ owner LOOP))`, where a hit ends in `#headList`. The rest of the datum waits through the whole loop, and `#headList` takes `opens` from it. So `opens`' list gets no name. In best-4996 it's the transaction's tail that waits, behind the time test. Each layout can use only one of the two, so they tie at 699 bits.

**Why it's exact.** It makes the same tests as best-4996 on the same values; only the order differs, and a failure anywhere refuses. The way to the datum is letter for letter the same: second field of the purpose, opened, its first field, opened.
- Mint, withdrawal and vote: one field, so no second.
- Certificate: the first field is a credential (dropping by its tag leaves [] for a script, one field for a key, so owner or `opens` is missing) or bytes (unConstrData fails).
- Proposal: the first field is the deposit, a number.
- Spend without a datum: None has no field. No signers, or none that matches: `case` on [] with one branch fails.
- No lower bound: its record has no field. The rest of the datum isn't looked at, as before.

## The coordinator's question: at most 695 bits, at or below 4,995.0
**None in the class.** The same record can be opened as often as it likes, and with tl-fA's helper the search finds 693 bits at 5,003.74 by itself. Runs that looked for anything at or under 4,995.6, whatever its size, found nothing.

## How it works (`loopdp/`, Rust)
State: names in scope, facts still to prove, inside the loop or not. On the scored runs each part runs once, so price is a sum over nodes; only the cheapest (bits, run) pairs are kept. The loop is a known part: 107 bits and 10 steps without list, test and hit. In a miss, mem and cpu are kept as two more numbers.
- **Values can wait as arguments.** `(case v (\ a SPINE f))`: the second part waits for f while the spine tests things, even through the whole loop.
- **The bound** charges every node to the record it opens, and solves each record alone exactly. That made it fast: 9 scopes for clean owner. A helper's call is shared between the records it goes through.
- **Helpers**: every chain of openings up to a length, as a value helper, as an opener `(\ k x (case CHAIN k))`, or both, or two value helpers.

`control.sh` re-finds seven known programs: run it after any change. `sweep.sh` runs `sweep.txt` into `sweep.log` and can be stopped and started.

**It was broken first.** The first version found nothing at 3,307 or 3,349: a `continue` skipped the step after a test. Only the control showed it. Loosening the bound by 20 to 80 changed no answer in the runs where I tried it.

## What the class covers
- Every order of tests and openings; anything named or not; anything in, before, after or round the loop; one record opened many times.
- headList, tailList, dropList (a number from 1 to 8, or a tag), sndPair, the four un-builtins, equalsData, equalsByteString, both integer comparisons, `ifThenElse` picking head or tail by the time test.
- Loop forms B and C (they cost the same).
- Names at once: 5, and 7 or 8 in the control runs.

| Helpers | owner, clean and under 3,349.55 | owner under 3,306.5 | time-lock under 4,995.6 |
|---|---|---|---|
| none | searched | searched | searched |
| one value helper | chains to 4 | chains to 4 | chains to 4 |
| one opener within one record | to 4 | to 3 | to 4 |
| one opener through several records | to 3 | to 3 | to 3 |
| two value helpers | to 2 each | no | to 2 each |
| value helper and opener | 2 and 2 (3 and 2 open) | no | 2 and 2 (3 and 2: half) |

## What it leaves out
- Other loops: carrying a value from round to round, walking records and signers in one recursion (`walker/`), one shared `[s s]`, form A (2 bits and 3 steps dearer, left out for that reason).
- Helpers with a number as parameter, helpers that call each other, three or more. By count they lose on these two; not searched.
- A list naming its first part, testing, then handing the waiting rest to an opener.
- Building Data or lists, arrays, Values, strings, chooseList, arithmetic.
- Helpers must work on two values of the accepting run. Pads to a byte aren't tried.
- It's a program with lemmas, not a checked proof. The rule that bindings can move out of arguments is argued in floor/memo.md, and the exception to it (waiting arguments) is searched here.
- The class says nothing about refusals. Those are argued per program.

## The miss limit
Nothing changes up to 2,029,000 cpu and 3,290 mem a miss (no helper, or a value helper and an opener with chains of 2). The next program below 3,349.59 is the 3,306.51 one itself, at 2,029,674. So a clean owner under 3,349.59 needs something from the list above.

## For other contracts
- **Loop in an argument**: worth trying where a record holds a key needed only in the loop, followed by a field needed once. It saves naming the record's rest, but on time-lock another value was already waiting, so it only tied. Not tried on swap or shop.
- **The tool**: another contract needs its context tree, its facts and its comparisons in `context`, `h` and `solve`. More than one loop needs more state.
