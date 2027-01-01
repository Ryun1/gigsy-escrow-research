# Red team of counter-A: CLEAR

counter-A.hex, sha256 of the hex text a2178ffb5815fce5fa42971db18e95b2cdacd47a491bda816d50a098d7cf4c74 (checked first, by every script, and at the end; counter-A.src encodes to exactly this hex). Reference: lab/c3/work/counter.ref.hex (the same as candidates/c3/counter/ours.hex).

## Runs
| what | transactions | allowed | differences |
|---|---|---|---|
| attackA.py, 24 parts, seed b (groups in out.*.txt) | 60,046 | 7,435 | 0 |
| extra.py, seed z: random spends, every part near right, other fields filled at random | 20,000 | 6,914 | 0 |
| budget.py | 562 | 562 | 0 |
| of these on scalus, limits 16.5M mem and 10G cpu | 56,238 | - | 0; scalus and our engine never disagreed |

The scalus count is of the case files, which also hold a few impossible contexts. Costs on scalus equal our engine's exactly on all 562 budget cases.

1,257 more contexts that the ledger can't produce (no redeemers, no input of ours, odd script infos) gave one difference: a mint info `Constr 0 [our own output reference, Some datum]`. The program opens, the reference doesn't. A mint's info holds one field, a policy id in bytes, so the ledger can't make it.

## Why it holds (read from the program)
- It never looks at the info's tag. It takes the info's first field and searches the inputs for that reference. Only a spend's first field is an output reference (mint: bytes; withdrawal: a credential; certificate and proposal: a number; vote: a voter, one field), so every other purpose reaches the end of the inputs and fails there.
- No datum: the case on None's empty fields has no branch, so it fails.
- After the first output at our address the same search goes on; a second one applies a list as a function, which fails. No match fails too.
- Two or more redeemers: a list is compared with a value, which fails.
- The datum's tag is not checked: a hash is bytes, so unIData fails; no datum has no first field.
- The difference of the counts is a case with two branches, so only exactly 1 opens. 1 + 2^32, 2^63, 2^64 and 2^128 were tried on both machines.

## Mutants
58 single changes, all really wrong, all caught by attackA.py. In single parts of the run (1/24 of the contexts) up to four were missed; none over the whole run. No survivors.

## Budget
Of 14M mem and 10G cpu, within 16,384 bytes: reference at most 17.3% and 14.0%, ours at most 8.3% and 8.1%. Never dearer than the reference on an allowed transaction: at most 0.67 of its mem and 0.97 of its cpu (budget.out). Tried: about 430 inputs or outputs, outputs of equal address length, ours first, middle and last, values of 1,240 names and 145 policies, counts of 120,000 bits, redeemers of 15 KB.

## Not tested
- No run on the real node (Haskell) or on Preprod; the engine and scalus only.
- Transactions are built as Data, not by a wallet library: transaction sizes are estimates, and some don't balance.
- Our own input was always there, as the task says.

The case files are not kept here (large); attackA.py, extra.py and budget.py write them again. gen.py makes attackA.py from top.py, more.py and w-b87ff1-red/attack7756.py.
