# Q42: Round 2, crossing known tricks (r2-cross)

Best: `candidates/r2-cross/best.src` (= `x1.src`, `.hex` beside it). Award **11,153**, refund 9,960, 192 bytes, 1,519 bits, 295 steps.
Contest judge: SAFE on 50,789. Kit `--full` with the new "output parts in the redeemer" suite: EXACT on everything the chain can produce
(8 differences of 428,544, all with no entry of our own in the redeemers map). The aim of 11,000 was not reached.
No `ar measure` run was made.

## Versions, in order

| File | Award | Bytes | Bits | What changed |
|---|---|---|---|---|
| `b1` | 11,881 | 206 | 1626 | DQ-11454's one-search body, rewritten for Round 2's rules |
| `c1` | 11,727 | 203 | 1605 | `82..` constant; outputs as `(case txr (\ _ #headList))` |
| `d2` | 11,472 | 198 | 1562 | "found" returns the identity: a list waiting as argument comes back, and [] counts as true. **Posted; held the crown** |
| `e2` | 11,327 | 195 | 1542 | leftover redeemer fields are the waiting argument, so checking them is free |
| `s1` | 11,253 | 194 | 1529 | `case` on the redeemers map leaves its tail waiting (found by the optimiser) |
| `x1` | **11,153** | 192 | 1519 | crossed with blind design a3 |

`d2`, `e2` and `s1`: 0 differences on `--full` before the new suite was added, and SAFE from the judge. Not rerun with the new suite.

## Where the ideas came from
- **Our earlier work (Q37):** `open`, `first`, one shared search, award/refund by whether the redeemer has fields, the redeemer's tag as the payment's constructor number.
- **Blind design a3 (Q40), used in `x1`:** "found" is the bare `#headList`; the input test answers `(constr 1 res)`; the winner credential's tag is the payment's
  constructor number; the payment search hands back the winner's key.
- **New here:** [] as "true" with the identity as "found"; the refund answer `(case (start <= deadline) tag)`, or `fields` once the tag has chosen the branch;
  `[#unMapData (case g SEARCH)]` opened once for both paths, its tail checked only by an award.
  Blind design a4 reached "tail of the redeemers map counts as yes" and the tag trick by itself.
- **odinfree (public entries):** nothing copied. Three ideas are in both: the signer list fed straight into the search through `case`, only awards checking the number of
  redeemers, and the `82d87980d87a80` constant. I had all three (`b1`, `b2`) before reading their source; credit them as the first to publish.
- **The optimiser** (our copy, taught the constant, in `opt/`): 13 bits, from `e1` to `s1`.

## Why nothing is missing
Checked directly: signer, own input by full reference, winner's key against the poster's, exactly one redeemers entry on an award, no extra redeemer field,
redeemer tag 0 or 1 by `case`, no fields on a refund, start after deadline, whole output by one equality.
Resting on a ledger rule:
- **The winner is a key.** The payment is built as `Constr credential-tag [..]`. Every ledger output is Constr 0, so a script winner matches nothing.
- **The winner is well formed.** It equals the address of a real output.
- **The redeemers map is never empty.** Every script that runs has a redeemer in the transaction. A refund with an empty map is refused; the reference allows it, and no chain can produce it.
- **Own input is found at most once.** Inputs are a set.
- **Purpose.** Not checked, and neither does the reference: minting and withdrawing have no second field, and nothing else reaches a usable datum and own input.

## Attempts to break the posted 11,472 version
0 differences on all of these. `s1` was run beside it, with the same result.
- 60,000 random transactions from a new seed, on the contest's own machine.
- 382,464 purpose and redeemer cases: certificates, votes, proposals, wrong purpose tags, redeemer tags up to 2^64-1, extra fields, whole inputs, outputs and datums as fields, own script hash among the signers.
- 18,145 datums with odd tags, missing or extra fields and wrong types.
- Cost of 100 more signers, inputs or outputs, 39 tokens, or 50 refunds: always below the reference, so none fits its budget and not ours.

`red.mjs` and `stress.py` rerun these on any `.hex`. `x1`: also 0 differences (40,000 random from another seed, and the same case lists), and cheaper than the reference on every size test.

## Other shapes tried
| Change | Result |
|---|---|
| No `first`, nested `open` (`f1`) | 12 bits more, 3 steps fewer |
| Winner's hash by `(case .. #dropList)` (`e2`) | 3 bits fewer, 9 dearer to run |
| In `x1`: dispatch on fields, both tags by `case` (`y2`) | 11,197 |
| In `x1`: payment number from the redeemer's tag, credential's by `case` (`y3`) | 11,153, equal |
| `y3` with the credential's fields by `(case .. #dropList)` (`y5`) | 11,162: 2 bits fewer, 9 dearer to run, same bytes |
| In `x1`: answers false, one branch at the end (`y4`) | 11,197 |
| In `x1`: comparison's arguments swapped (`x2`) | 11,197: 4 more bits of padding |
| Second session (all quick check only, prices from the 12 awards), leftover fields by `nullList`: on `x1` (`z1`), on `y5` (`z2`) | 11,204, 11,213: 3 bits more |
| `z2` without `first`, start time by three nested `open`s (`z3`) | 11,236: 12 bits more than `z2`, 3 steps fewer. The refund saves 16 bits, reaching the winner's credential costs 28 |
| Refund fetches the range itself, main path starts at the signers (`z4`) | 11,354: 35 bits more than `y5` |
| Named "open twice" helper (`z5`) | 11,407: 24 bits more than `z2` |
| Range's two outer layers opened on the main path, its closure's tail used as `[None]` in the expected output (`z6`) | 11,373: 4 bits fewer than `y5`, but 211 dearer to run |
| By hand count only: key inside the search; separate walker and `has`; "skip one, open the next" helper; strict-tag opener; byte equality for keys | 9 to 60 bits worse |

## Next
- `x1` wastes no padding, so the next byte (44) needs 8 real bits. `y5` already has 2 of them, so it needs 6 more.
- 11,000 needs about 28 bits, or 22 steps, or a mix. All three searches look necessary: nothing else in the context holds the locked value or proves the signature.
- Refund-only code is about 160 bits and costs no run time in an award: any shorter way to read the start time pays in full.

## Correction (orchestrator)
Do NOT find the own input by credential type. One redeemer does not mean one script input: a multisig (native script) input has a script address and no redeemer, so it could be mistaken for the lock. The contest judge tests this ("any-script-will-do"). No version here uses the idea.
