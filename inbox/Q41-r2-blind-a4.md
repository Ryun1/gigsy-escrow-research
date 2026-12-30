# Q41: clean-room designer a4 (Round 2)

Best: `candidates/r2-blind-a4/a4-best.src` (.hex beside it), award 12,174, 215 bytes, 1703 bits, 285 steps, refund 10,923.
`check.py --full`: EXACT, 0 differences of 383,544. `judge2.sh`: SAFE on 50,789. The aim of 11,000 was not reached.

## Architectures

| Shape | File | Award | Result |
|---|---|---|---|
| G + E, refund and award answer yes/no, signature check last | a4-best.src | 12,174 | EXACT full, judge SAFE |
| Same, whole program inside the walk over the inputs | a4-inside.src | 12,192 | 24 differences of 383,544, all "impossible" (own input missing); judge SAFE |
| Same as best, but refund answers with a bare `false` | a4-false.src | 12,218 | EXACT full; not run through the judge |
| First version, checks in reading order | a4-exact.src | 12,324 | EXACT full, judge SAFE |
| No G: a has-loop for signers and payments, own loop for inputs | a4-loops.src | 12,487 | EXACT full, judge SAFE |
| Tag and stray field caught by the payment (`Constr tag u` as its NoDatum) | d.src | 12,281 | UNSAFE, see below; do not use |

Estimated in bits only, not built: destructor in continuation style, G returning the found element, one loop with a projection
argument, strict-tag field reader. All landed within about 1 to 50 bits of the G + E shape, none clearly below it.

## How the best one works

- `E l` = fields of the head of a list. Taking a list, not an item, makes chains cheap: datum fields are `E (E rest)`, the start time `E (E (E ..))`.
- `G l p` = some element of `l` gives `p` a "yes". One recursion for signers, inputs and outputs; it returns unit, so `case (G ..) NEXT` sequences.
- `case` picks a branch from any value, so checks need not be booleans. With two branches "yes" is true, 1 or an empty list.
  With one branch "carry on" is false, 0 or unit, and true or 1 fails. So:
  - "nothing left in the redeemer" is just the leftover list, and "no other redeemers" is the tail of the redeemers map;
  - "the refund tag is 1" is the tag itself: `case (start <= deadline) tag`.
- The winner's credential tag is used as the payment's own constructor tag. A script winner builds `Constr 1 [..]`, which no output equals.
- The payment is one equalsData against `Constr tag [winner, V, NoDatum, None]`; the last two come from a 7-byte Data constant.
- Checks can be reordered for free to line up that constant's padding (`gen4.py` tries the orders): worth up to 7 bits.
- `flat.py` encodes the program itself. Aiken rewrites the constant's list a byte longer; the judge accepts the shorter form.

## Why nothing is dropped

- Winner tag: outputs are always Constr 0, so a non-zero tag can't match. The winner must equal an output's address, so its shape needs no other check.
- Extra redeemers: a non-empty tail makes G carry on past our input; input references are unique, so it runs out and fails.
- Everything else is checked directly.

## Trap found

`d.src` passes `check.py --full` except for 24 impossible cases, so the kit calls it exact on everything the chain can produce. But redeemer `Constr 0 [script address, 32-byte hash]` makes `Constr tag u` equal
`Constr 1 [hash]`, a datum-hash output. It then accepts a payment to a script with a datum hash. `trap.py` shows it: reference refuses, d.src allows, the other four
programs refuse. **The kit has a gap here: add this case to `gen.py`.** Contest judge not tried on d.src.

## Where the money goes (a4-best)

E 990 and G 1,430 with their calls, building the payment 1,940 with its comparison, refund-only code 1,170 (no run time in an award),
winner's key check about 1,000, redeemers check 410. About 77% is bytes, so a step saved is worth only 1.26 bits.

`bin/ar measure` was not used; no run rows were written.
