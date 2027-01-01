# E5 (Q167): path search over whole escrow programs, in Rust

Paused 31 December 2026, 13:00 UTC, at Ryan's request.

## Verdict

- **Stage B is not passed. There is no find.** No full search from nothing has finished, so this says nothing yet about whether an escrow under 10,288.569 exists.
- Stage A passes for 11 of 12 programs. l10 can't be priced: its form isn't in the program.
- Stages C and D were not started.
- The main obstacle: the bound starts 433 lovelace under best-10289 (8,017.8 against a body of 8,450.9).
- The code compiles as it is left (13:00 UTC). Nothing is running.

## What the program does

It is given the three helpers with their measured cost: W (the list search), O (the record opener) and optionally `H` for `#headList`. The payment is built straight. It looks for the cheapest body that accepts the good transactions and refuses the bad ones, going down the program with a lower bound on what is left.

- **Values** are vectors over 22 made-up transactions: 4 good (awards A1 A2, refunds R1 R2) and 18 bad, one per fact to prove (`world.rs`).
- **A state** is: names in scope, things waiting as arguments, transactions still alive, what is wanted, a mode. The bad transactions still alive are the facts still to prove. The wanted thing is a value, a comparison, or an end (`fin0`, `fin1`, `unit`).
- **Mode bits** say which of the four big proofs (payment, signature, self-award, time) an argument must make, and which waiting things were pushed.
- **Cost** is in half units of 1e-4 lovelace: a bit is 110,000, a step on one of the two paths 69,236. "Body" below is the program without its helpers and its fixed cost.
- The 22 transactions are a filter, not a proof. Everything printed still needs `lab/c3/moves.sh escrow FILE.src --check`.

Files: `engine/src/world.rs` (transactions, values), `engine/src/eng.rs` (states, bound `lb*`, moves, `solve`), `engine/src/main.rs` (options, follower), `known/` (12 controls), `costs.py` and `costs.txt` (measured helper costs), `ctl.sh`, `subs.sh` (controls). `runs/` and `found/` are empty.

## Build and run

    cd engine && cargo build --release      # about 9 s
    # from e5-paths:
    ./engine/target/release/paths --follow known/best-10289.src [--gaps] [--why]
    ./engine/target/release/paths --follow known/best-10289.src --grow --from 4200 --step 25 [--every 9001]
    ./engine/target/release/paths --sub known/a1.src --upto 9000 --secs 8 --far 0
    sh subs.sh 8 3 --far 0                  # all 11 controls, SECS LINES
    ./engine/target/release/paths --beat 10288.0 --secs 9 --far 0 [--hn] [--scale 0.995] [--hist]

- `--follow` prices a program along its own path. `--gaps` shows true cost less bound at each point, `--why` the bound's parts.
- `--grow` takes the first point costing at least `--from` and raises the limit step by step.
- `--every N` prints each Nth state, and for its parents where the slack changed. This is what found the bug below.
- `--sub` searches every point of a program again, cheapest first, until time runs out.
- `--far BITS` keeps answers this far over the best. 0 is enough to show that nothing exists; the default 15 also covers rounding to bytes and padding.
- `--hn` means `#headList` is named (s8-named, pick3-named). `--scale` loosens the bound.
- Runs over 10 seconds go through `../slot.sh`; `../ok.sh` says when it takes one.
- **Not built yet:** saving progress to disk, splitting a run into pieces, starting from a given point, and listing what comes within 5 of the limit.

## Controls

**Exactness of the 12 controls:** `--check` gives 0 wrong of 14,046 for each.

**Stage A:** 11 programs come out at their exact bits and price, except a1 (0.03 high). The bound was never over the true cost at any point of any of them.

**Stage B, only in part.** Points on each program's path were searched again, with `--far 0` and about 8 s per program. *Every one of these runs was cut off*; the table shows the dearest point answered before that. "Found" is never above the program's own cost.

| program | body | dearest point answered | found there |
|---|---|---|---|
| best-10289 (= m1) | 8,450.9 | 4,508.6 | 4,508.6 |
| early-w | 8,444.8 | 3,771.4 | 3,771.4 |
| s8-named | 8,330.5 | 4,061.7 | 4,061.7 |
| s8h | 8,447.7 | 4,148.4 | 4,148.4 |
| pick3-named | 8,328.5 | 3,613.7 | 3,613.7 |
| pick3 | 8,445.6 | 3,703.9 | 3,703.9 |
| pick2 | 8,507.0 | 3,430.9 (4,359.2 on an older build) | 3,430.9 (4,346.0) |
| a1 | 8,459.2 | 3,863.3 | 3,769.5 |
| m5 | 8,471.3 | 3,875.4 | 3,875.4 |
| m2 | 8,525.3 | 4,583.1 | 4,508.6 |
| skelA | 8,473.9 | 3,800.5 | 3,771.4 |

**Which build:** the table and the bound check come from the build before the last two speed changes (values indexed by their good part; choices that can't win skipped). The best-10289 row's 4,508.6 was seen on the current build too. **Nothing else has been rechecked on the current build**, so run `--follow` on all and `subs.sh` first.

**Not run at all:** full searches finding best-10289, s8-named, early-w, a1, m5, skelA; and the repeats with the bound loosened by 0.5% and 2%.

**How far searches got.** At a single point, with `--far 0`:

| point | true cost | bound | result |
|---|---|---|---|
| best-10289, after the shared proofs | 4,276.1 | 4,205.3 | finished: nothing under 4,275.3, then 4,276.1 found |
| best-10289, a little earlier | 4,508.6 | 4,427.4 | finished: nothing under 4,502.4, then 4,508.6 found |
| s8-named, its comparison | 4,524.0 | 4,188.1 | nothing under 4,513.1 finished; cut off after (325,120 states) |
| best-10289, before the choice of record | 5,129.2 | 4,901.3 | nothing under 4,926.3 finished; cut off after |
| best-10289, range open | 6,247.8 | 5,915.9 | cut off at 25 over (179,456 states, 8.7 s) |
| from the context (older build) | 8,450.9 | 8,017.8 | nothing under 8,037.8 finished; cut off at 30 over |

## Fixed today

- **The bug that mattered.** The bound asked whether a role (say, the value paid) was already there by looking at one good transaction per path. A value read off the first output is right in A1 only, but it counted, and gave the search about 539 of false slack. `isr` now wants the role in both good transactions. Points that had run past 100,000 states without an answer then took 63 to 479.
- **a1's missing point: found and fixed.** A waiting list was offered to the payment search only if its head was exactly the wanted key. a1's list comes through `#dropList` and is dead for script winners. Now "equal, or dead in a bad one" is enough, and `subs.sh` no longer reports it.
- A lone waiting value couldn't be named for a comparison (s8-named, s8h, pick2, pick3 were missing points).
- Splits had been allowed between two good awards or two good refunds. A split now has to part award from refund.
- A comparison for both paths ignored a payment or signature it still owed.

**Bounds loosened today.** Mixed award/refund values built with `#mkCons` had bounds 16 to 385 too high. `lbgoal0` now caps them at 47 bits and 6 steps. After that, all 11 controls were rechecked: 0 bounds too high, 0 points missing. The current build still needs the same recheck, as said above.

## Where the 433 sits, along best-10289

`--follow known/best-10289.src --gaps --why`, true cost less bound:

| point | true cost | gap |
|---|---|---|
| `[ex|cl tail fs]`, names `cr|s w|bnd` | 4,276.1 | 71 |
| before `cr|s` and `w|bnd` are named | 4,639.4 | 187 |
| `red|low` chosen and waiting | 4,814.1 | 74 |
| before `(case tag red low)` | 5,100.3 | 228 |
| before the signature and tag | 6,118.5 | 304 |
| range opened, `low` waiting | 6,334.6 | 332 |
| before `#dropList 6` | 6,891.8 | 462 |
| the context | 8,450.9 | 433 |

The two worst: **about 155 at `(case tag red low)`** (one record chosen per path and opened once: the bound charges only 24 bits for the choice), and **about 130 from `#dropList 6` to the opened `low`**. Naming the mixed values is next, about 115.

## Next steps, in order

The first five carry the coordinator's four points on the bound.

1. Recheck all controls on the current build (`--follow`, `subs.sh`). A missing point means a right program is being dropped: find the cause, don't step round it.
2. Repair the two worst places above, then look at the ledger again.
3. Raise the bound from the end backwards. Solve the late states exactly (after the split, few names left). Store the cost to go under a reduced key: facts still to prove, value wanted, which values are in reach. Leave order and count out, so that it can't be too high. Use the table as the bound for the states before them, a stage at a time.
4. Merge states that differ only in the order of what waits, where that order is still free. Drop a state when another has the same facts and values and costs no more.
5. At 5,129.2, a limit only 25 over the bound took 118,954 states. Something still makes slack inside the search there: run `--grow --from 5110 --every 9001` and read where it jumps.
6. **First milestone:** a search that *finishes* from the opened datum, with the usual opening given, and finds best-10289 and s8-named. That is names `red own c dl ins txr`, nothing waiting, all facts to prove. It costs 6,891.8 in best-10289; in s8-named, which also names `nil` there, 6,771.4. This needs an option to start from a given state. Say in the verdict that the opening was given.
7. Then the other controls (early-w, a1, m5, skelA), and all of them again with `--scale 0.995` and `0.98`.
8. First real run, on mains power: limit 10,288.0, and list what comes within 5 of it. One lovelace is enough for first place, so a tie in bits with slightly less run is a find too. Without and with `--hn`, in pieces of at most 5 minutes.
9. Then other forms of the search, one at a time: hit against handler first, then "the search gives the item" (l10's form), work in the list's end last. Then the opener and the payment.

## What the search leaves out

An empty result would hold only for programs without any of these:

- l10's form: the search takes the list first and gives the item; helper `(\ _ #headList)`. (`constrData tag t` as NoDatum is also untested.)
- `#ifThenElse`; a comparison whose *true* is the failing side; named half-applied functions.
- W with its value taken inside; anything but the straight payment, or a name given inside it.
- More than 8 things waiting, 15 names, or a push onto 6 or more.
- Values mixed from other pairs than award {red w cr key oo val fs cf} and refund {range low bnd s d dl}, and what they open to.
- Work done over a pushed value, unless the paths part in between. It costs the same done before the push, but the padding can differ. The search may also miss a case where the pushed value's own refusals were needed first.
- A check straight after a push (same price before it, padding aside).
- Checks inside a plain value; a second name for a value; the wanted value pushed as an argument.
- Splits that don't part award from refund; equality used as the time check.
