# Attack on shop 5,990, swap 6,321 and counter 7,937 (30 December 2026)

No hole found when the datum has the described shape. `sw9.src` is byte for byte `best-6321.src`. Nothing ran on a node.

## What was run
| | shop | swap | counter |
|---|---|---|---|
| random near-good transactions, engine.py (`attack.py`, seeds 1, 2, red3) | 14,484 | 14,496 | 14,477 |
| whole products, engine.py (`grid.py`) | 6,115 | 18,190 | 5,295 |
| of these, also on the judge's scalus (`scalus.mjs`) | 6,635 | 9,208 | 5,966 |
| differences | 0 | 0 | 0 |
Engine and scalus agreed on every context both ran. Two programs were compared each time: ours and `ours.hex`.

## By hand: what arrives where
**Opener of shop and swap**, `o k x`: drops as many fields as x's tag, gives k the head and the rest, fails on an empty list or on x that isn't a record.
- info: spend (1) leaves [option]. Mint (0) leaves the policy, a bytestring: the next opener fails. Withdrawal (2, one field), certificate (3, two), vote (4, one), proposal (5, two): nothing left, fails.
- option: None is tag 1 with no fields, fails. Datum: a record; see the notes for other tags.
- **shop**: the loop is applied to `[]` (option's rest) and `[]` (info's rest), which `\ _ _` takes, and a third `[]` (after info in ctx) waits. A hit is `\ _ unit` and takes it. A miss calls the loop on the rest; no outputs left is a one-branch `case` on [], an error. No way out gives a function or leaves an argument.
- **swap**: `[]`, `[]` and the transaction's fields from the fee on wait through the whole loop. A hit takes the two and returns `#dropList 6`, which gets the fields: redeemers. Misses end in the same error.
**Counter's opener** `J k x` ignores tags. key = first field of info, V = the rest.
- Spend: key is our reference, V = [option]. Mint: a bytestring. Withdrawal: a credential. Vote: a voter. Certificate and proposal: an integer. None of the last five equals an input's reference (Constr 0 [32 bytes, integer]), so the first loop runs out and returns its k, a function. V3 wants unit, so the node refuses it (`InvalidReturnValue`, plutus-ledger-api Common/Eval.hs) and so does scalus.
- Hit in the first loop: six arguments wait (datum, [], [], output, [], the inputs' rest) and `\ n _ _ o _ _` takes exactly six. No datum: `case []`, error.
- Second loop, no output to us: returns a function, refused. First match: value unequal is `error`; output datum none is `case []`, by hash gives bytes and `unIData` fails, inline must be an integer; the difference picks branch 1 of 2, and 0, 2, negative or huge fail.
- Then the loop runs on the rest with k = unit. Another match applies unit to a value: error. The end returns unit. That is the only unit.

## Builtins, from the public Plutus and ledger source (master and release tags)
- `lookupCoin` gives 0 for keys over 32 bytes; it doesn't fail. So a datum asking for a 33-byte policy or name with amount 0 or less answers as the organiser's does.
- `case` on an integer compares the whole integer with the number of branches, so nothing wraps at 2^32 or 2^64.
- `unValueData` refuses names that aren't in byte order, zeros and empty maps. **The one real scare**: since cardano-ledger-mary 1.12 a name is a `ByteArray`, whose own order is by length first. In that order `[b"b", b"aa"]` would make ours fail and the organiser's pass. But the ledger defines byte order by hand in 1.12.0.0, 1.13.0.0, 1.13.0.1 and master, and used ShortByteString (byte order) before. Shop and swap depend on this; counter doesn't.
- Zeros and empty maps can't be decoded in a Conway output.

## Budget, share of 16.5M mem and 10G cpu (`grid.py`)
| | organiser | ours |
|---|---|---|
| shop, 440 outputs to the seller | 63.6% 39.4% | 12.3% 14.3% |
| shop, 3 values of 5,000 bytes (1,250 names each) | 0.6% 0.3% | 0.6% 7.5% |
| swap, 440 outputs to the maker | 40.4% 27.1% | 14.3% 15.0% |
| swap, 60 values of 60 tokens | 7.1% 4.5% | 2.5% 9.0% |
| counter, 440 outputs or inputs | 16.6% 15.8% | 7.2% 8.4% |
`unValueData` counts nodes: 95,933 cpu each and only 1 for the square. 16,384 bytes hold about 8,000 nodes, so under 0.9G. We sometimes need more cpu than the organiser's, never close to the limit.

## Mutants
Shop 9, swap 9, counter 10: all caught, none missed in the end. On the first run "no redeemers check" was missed in all three, because my mutants were broken (a list `case` hands its branch the head and tail, so they still failed); repaired, they're caught within about 150 contexts.
Six are weak evidence, as they refuse everything: "opener ignores tags" (shop and swap), and "n stays n", "n-1", "datum compared with the coin's", "wrong value field" (counter). No mutant opens for another purpose, so that part rests on the 3,885 contexts per program in `grid.py` and on the argument above.

## Notes: datums of another shape (`notes.py`, confirmed on scalus)
The organiser's compiled shop and swap never look at the datum's tag; ours drop fields by it.
- `Constr 1 [seller, price]`, paid: the organiser's opens, ours refuses. Same for swap.
- `Constr 1 [anything, seller, price]`, paid: ours opens, the organiser's refuses. Same for swap.
- One field too many after the right ones: both open. Counter: no difference on bytes, record or list.
The described datum is Constr 0, so these aren't holes by the brief's rule. They would be if the judge ever tried such a datum.

## Not covered
- A real node or a submitted transaction. Costs are the judge's list.
- That each random transaction is fully valid: they balance and are sorted, but fees, minimum ADA, sizes and witnesses weren't checked.
- Certificates: 9 of the 11 kinds. Governance actions: 2 of 7. The hand argument covers the rest, since only tag and first field count.
- Which ledger version Preprod runs. Only the tags named above were read.
- Later protocol versions (Dijkstra's new purposes).
