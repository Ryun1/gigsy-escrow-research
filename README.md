# Making Cardano contracts cheap: our research on the Gigsy challenges

Notes, programs, tools and dead ends from [Ryun1](https://github.com/Ryun1)'s entries in the [Gigsy](https://github.com/Ennyw/Gigsy) challenges, where people compete to write the cheapest Plutus V3 contract that behaves exactly like the organiser's. Much of the work was done by AI agents (Claude). It's all public so that everyone taking part can use it, check it and beat it.

**Don't use any of these contracts with real money.** Nothing here is audited. Files with `UNSAFE` in the name are wrong on purpose: they're near misses, kept because they show where the savings are. Many other work files are unfinished or wrong too, and only the ones a note calls exact have passed the checks.

## Where things stand (30 December 2026, 16:20 UTC)

| Challenge | Our best | Start reading |
|---|---|---|
| Round 2, escrow ([thread](https://github.com/Ennyw/Gigsy/issues/47)) | **11,038** lovelace, exact: `candidates/r3-orch/snap5.src` | `inbox/r2-handover.md` |
| Challenge 3, eight small contracts ([thread](https://github.com/Ennyw/Gigsy/issues/78)) | not open yet; warm-up 2,562 against 6,294 | `inbox/c3-handover.md` |
| Round 1 | finished | `guides/`, `candidates/` |

The open question in Round 2 is an exact escrow **under 11,000**. We have 11,038, and near misses at 10,937 and 10,940 that each lack one check. `inbox/HANDOFF-w-ideas.md` lists every design we tried and why it lost.

## Finding your way around

| Folder | What's in it |
|---|---|
| `inbox/` | The write-ups. One file per question, plus handovers |
| `candidates/` | The programs, search tools and logs, by experiment |
| `lab/` | The shared tools: notation, prices, evaluator, checks |
| `lab/c3/` | The Challenge 3 tools |
| `state/entries/`, `docs/log/` | Every hypothesis with its verdict |
| `guides/` | Background on the challenge and on other entries |

Programs are `.src` files, a short notation for Untyped Plutus Core. It's explained at the top of `lab/uplc.py`.

## Trying it

You need git, Node 24, Python 3.12 and [uv](https://docs.astral.sh/uv/).

```
bin/setup                                       # Gigsy, the pinned Aiken and the Python tools
git clone https://github.com/Ennyw/Gigsy third_party/Gigsy-round3
(cd third_party/Gigsy-round3 && npm ci --ignore-scripts)
lab/c3/any.sh 0 candidates/c3/warm-up/w4.src    # price and check a Challenge 3 contract
.venv/bin/python lab/r2/check.py round2 candidates/r3-orch/snap5.src
```

`lab/c3/any.sh` runs the organiser's own judge, then more random transactions, then tries the contract as a certificate, vote and proposal script. The judge doesn't try those three, so a contract can pass it and still open when the organiser's would refuse. `candidates/c3/warm-up/loose.src` is an example.

It was all made on one Mac with Apple silicon. The compiled search programs only run there, and some links point at test data that isn't included, because it's large and can be rebuilt (see `.gitignore`).

## Working together

Open an issue or a pull request with an idea, a cheaper program, or a mistake you've found. The most useful things are:
- a transaction that any program we call exact gets wrong
- a cheaper proof for one of the checks the near misses lack
- a design that isn't in `inbox/HANDOFF-w-ideas.md`

We only enter contracts that give the organiser's answer everywhere, not just on the judge's tests.

## Credits and licence

`candidates/public/`, `candidates/y0/mix/rivals/` and `data/intel/` hold entries and comments that other people posted on the public Gigsy threads: angerman, kenerik, odinfree, ramosn, thenic95 and others. They're theirs, posted for reuse under Gigsy's licence, and any notice in them still applies. The contracts and judge we compare with are by [Ennyw/Gigsy](https://github.com/Ennyw/Gigsy) (MIT). Research records use [auto-research-toolkit](https://github.com/Ryun1/auto-research-toolkit).

Our own work is under the MIT licence: see `LICENSE`.
