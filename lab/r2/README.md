# Testing kit for any reference contract

Compares a program with a published contract, and prices it the way the challenge does. Run everything from the repo root.

    .venv/bin/python lab/r2/check.py CONFIG FILE..           # price, then a quick test: a few seconds
    .venv/bin/python lab/r2/check.py CONFIG FILE.. --full    # every transaction: about a minute, longer on a busy machine
    .venv/bin/python lab/r2/price.py CONFIG FILE..           # price only

`CONFIG` is a name in `lab/r2/configs/`. A file is `.src` (notation: top of `lab/uplc.py`), `.hex`, or a `plutus.json`.

**If you were asked to design from scratch:** you may read everything here except `selftest.py` and `MAINTAINER.md`, which point at finished programs.

## Reading the result

| Verdict | Meaning |
|---|---|
| `EXACT` | Same answer as the reference on every transaction tried. Only `--full` counts; a quick pass is not a proof. |
| `NOT EXACT` | At least one different answer. `UNSAFE` means it allows something the reference refuses. |
| `EXACT EXCEPT FOR BUDGET` | Same answers, but some transactions need more than the chain's 16.5M mem or 10,000M cpu, so on chain they would fail. A judge that tries one will refuse the program. |
| `EXACT on everything the chain can produce` | The only differences are on transactions no real chain could make. |

- What is compared is the whole transaction: it goes through only if every run of the contract in it passes.
- Each kind of difference comes with one readable example, the simplest found. `--show 5` prints more.
- The exit code is 0 only for `EXACT`.
- Price is `44 x bytes + 0.0577 x mem + 0.0000721 x cpu`, averaged over the config's priced awards and rounded up. `spare` is the number of unused bits in the last byte, counting the one bit of filler that is compulsory.
- A refund dearer than the reference's is flagged, because the Round 1 judge refuses those.

## What is tried

Bent redeemers and datums (wrong tag, fields missing, added, swapped, wrapped or replaced), any piece of the transaction in place of any part of the
redeemer or datum, the lock's own datum named as the winner, one to three locks among other inputs in every order, signers in every order, validity bounds
around the deadline, key and script credentials with the same bytes, staking halves, tokens, extreme amounts, no outputs and many, the contract used to
mint, withdraw, vote or certify, other contracts' inputs, reference inputs, mints, fees, and four kinds of random transaction.

## From a new plutus.json to the first checked candidate

1. `.venv/bin/python lab/r2/newconfig.py PATH/plutus.json round2`
   Prints the datum and redeemer shapes, copies the file to `refs/`, and writes `configs/round2.py`.
2. Open `configs/round2.py`. Check `datum`, `award` and `refund` against the contract's source, and fix anything marked `TODO`.
3. Check `PRICED` and `REFUNDS` against `awards` and `refunds` in the new judge (`third_party/Gigsy/scripts/cheaper/judge.mjs`, after updating that checkout).
4. `.venv/bin/python lab/r2/price.py round2 lab/r2/refs/round2.json`
   The award printed must be the figure the challenge publishes for its own contract. "The config is wrong" names the entries of `PRICED` or `REFUNDS` that the reference refuses, and shows the first: usually a wrong redeemer, or outputs in the wrong order.
5. `.venv/bin/python lab/r2/crosscheck.py round2`
   Compares this kit's evaluator with the judge's own machine. Expect 0 disagreements.
6. `.venv/bin/python lab/r2/check.py round2 lab/r2/refs/round2.json --full`
   The reference against itself: must say `EXACT`. This also stores its answers, so later checks are faster. A warning about too few allowed transactions means the config doesn't describe the contract well.
7. `.venv/bin/python lab/r2/check.py round2 YOUR.src`

## The config

`datum(owner, deadline)` returns the lock's datum. `award(v)` and `refund(v)` return the redeemer, where `v` offers:

| Name | Is |
|---|---|
| `v.winner` | the address being paid (award only) |
| `v.index`, `v.n_inputs` | this lock's position among the sorted inputs, from 0, and how many inputs there are |
| `v.paid`, `v.n_outputs` | position of the first output to the winner (0 if none), and how many outputs there are |
| `v.own`, `v.ada` | the lock's output reference, and its lovelace |
| `v.tx` | the whole transaction (`tx.py`) |

`I B C L M` build Data; `h28(1)` is the poster's key hash, `2` the builder's, `3` the thief's. `PARAMS` is for a contract that is published with parameters still to be applied.

## What must be done by hand

- **The datum gains a field** (a builder, an arbiter, a second deadline): put a sensible value in `datum`. It is bent and swapped automatically. If its meaning decides an
  answer, such as an arbiter who must sign, also add good and bad cases for it in `gen.py`: `signers`, `times` and `near` are the places.
- **The redeemer gains a third action** (dispute, split): `award` and `refund` cover two. Add the action in `gen.py` as `("edit", lambda v, t: ...)`, next to `AW` and `RE`, and add it to the lists that use them.
- **The award no longer pays one output the whole locked value** (a fee, a split): change the payouts in `priced`, `PAY` and `near`. Until then few awards are allowed, and the warning above shows it.
- **Someone other than the poster signs, or signers are ordered differently**: change the default `signers` in `tx.py`.
- **The judge's prices or its cost list change**: the numbers are at the top of `engine.py`, which stops if the list changes length.
- **`Unsupported` builtin**: add it to `TAGS`, `ARITY` and `BI` in `engine.py`, then run `crosscheck.py`. Signature, BLS, array and some Value builtins are not there.

## Files

`engine.py` loads and runs programs, `tx.py` builds transactions, `gen.py` holds the test suites, `cache/` keeps the reference's answers (safe to empty).
