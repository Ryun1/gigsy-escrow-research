# Fresh red team on snap5 (posted at 11,038), 29 Dec: HOLDS

Read cold, before the earlier notes. Tests and logs: candidates/x-red/fresh/. Source links: L = cardano-ledger ee2f7091, P = plutus f239a9af (both `main`).

**Only two shapes make the programs differ. The ledger makes neither.**

| Fact ours needs and the reference doesn't | Proof |
|---|---|
| Every output is Constr 0 (this is what proves the winner is a key) | P plutus-ledger-api V2/Tx.hs:162; L Babbage/TxInfo.hs:158 |
| In a refund, the redeemers field is a non-empty map | L Alonzo/Rules/Utxow.hs:251 (a missing redeemer is rejected before scripts run), called at Babbage/Rules/Utxow.hs:372, reached from Conway/Rules/Utxow.hs:209; Babbage/TxInfo.hs:215 |

**Protocol 11:** `case` works on bool, integer, list, pair and unit, and refuses Data below protocol 12 (P Common/Eval.hs:148). If it ever opened Data, the range is Constr 0 and picks our error branch. dropList is allowed (P Common/Versions.hs, batch6).

**Tests**
- bend.py: 145,868 bent contexts, 89,745 open in both, 359 differences, all from the redeemers field. One was printed as OTHER because my sorter failed on it; its redeemers field is not a map.
- tagcheck.py: a Constr 1 output with a script winner opens ours only.
- ledger.py: 51,341 ledger-shaped cases, 8,188 allowed, 0 differences.
- arena-new.mjs, new seed: 60,000, 27,858 allowed, 0 differences. fast.sh: 143,416, 0 wrong.
- grow.py: ours never costs more than the reference, nor grows faster.

**Not proved:** the node's own evaluator was not run. The budget gap already noted in x-red-round2.md (about 250 refunds) stays: `rob` can't express it.
