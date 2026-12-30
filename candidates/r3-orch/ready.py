"""ready.py FILE.src AWARD BYTES REFUND: writes inbox/r2-entry-ready.md, the post for our best fully tested entry. FILE.hex must be the tested file."""
import sys; from pathlib import Path
sys.path[:0] = ["lab/r2", "lab"]; import tohex
f = Path(sys.argv[1]); aw, by, rf = map(int, sys.argv[2:5]); h = f.with_suffix(".hex").read_text().strip(); s = f.read_text().strip()
assert tohex.tohex(s) == h and len(h) // 2 == by, "the .hex isn't this source"
Path("inbox/r2-entry-ready.md").write_text(f"""/cheaper
```
{h}
```

**{aw:,} lovelace per payout** ({by} bytes), and {rf:,} per refund.

**What's new since our 11,124 entry**

- **Payouts never open the validity range.** The range waits as a last argument. A refund opens it to read the start time, and a payout uses it as a value that always fails.
- **One ending checks two things.** A payout ends in the bare builtin `chooseList`. It gets the instruction's leftover fields, the rest of the redeemers, then the range. It returns the redeemers only if there are no leftover fields, and the last `case` accepts only an empty list, so extra fields and extra contracts both fail.
- **The fixed ending is back.** `[NoDatum, None]` is a constant again. It costs 3 more bytes than building it, but saves about 31 steps.

It relies on one thing the ledger guarantees: every contract that runs is listed in the redeemers.

**Checked:** the judge's 50,789 transactions, and more than 440,000 of our own against your contract. The only differences were 8 made-up refunds with an empty redeemers list, which the network can't produce. One edge case by estimate, not tested: a refund of about 250 locks at once would run out of memory with your contract, but not with this one. Preprod only, and not audited.

Thanks to odinfree, who first published feeding the signer list straight into a search and the short `[NoDatum, None]` constant.

<details>
<summary>Source</summary>

Untyped Plutus Core 1.1.0 in short notation: `[f x]` applies, `(\\ a b ..)` is a lambda, `let` bindings are in order, `#name` is a builtin with its forces, and `(data ..)` is a Data constant in CBOR.

```
{s}
```

</details>

Made with Claude Code.
""")
