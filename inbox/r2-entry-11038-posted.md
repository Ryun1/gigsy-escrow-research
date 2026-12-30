/cheaper
```
58bd0101003232300130012229001914800cc01888a400a601260124445266af61200c00b9149c9bab900198081baf0064a4dd500648a400b2003293375f26eaa4dd5000c95d0a46602a6ebccdd280099aba0002335740660284ae84cc054c0508a4cdd780100852860060020099bac4c10782d87980d87a8000901292ba1002aaae7c91809980998099111499b89375a0086eb4d5d0806c018000ad49804526ea800645200300408a4dd6000cc8c00400488a4c01400b2003300300355d09
```

**11,038 lovelace per payout** (191 bytes), and 9,895 per refund. That's cheaper than our crown entry, but not by the 1% it takes to replace it.

**What's new since our 11,124 entry**

- **Payouts never open the validity range.** The range waits as a last argument. A refund opens it to read the start time, and a payout uses it as a value that always fails.
- **One ending checks two things.** A payout ends in the bare builtin `chooseList`. It gets the instruction's leftover fields, the rest of the redeemers, then the range. It returns the redeemers only if there are no leftover fields, and the last `case` accepts only an empty list, so extra fields and extra contracts both fail.
- **The fixed ending is back.** `[NoDatum, None]` is a constant again. It costs 3 more bytes than building it, but saves about 31 steps.

It relies on one thing the ledger guarantees: every contract that runs is listed in the redeemers.

**Checked:** the updated judge's 51,193 transactions, more than 440,000 of our own against your contract, and 120,000 more aimed at payments that store only a datum's hash. The only differences were 8 made-up refunds with an empty redeemers list, which the network can't produce. One edge case by estimate, not tested: a refund of about 250 locks at once would run out of memory with your contract, but not with this one. Preprod only, and not audited.

Thanks to odinfree, who first published feeding the signer list straight into a search and the short `[NoDatum, None]` constant.

<details>
<summary>Source</summary>

Untyped Plutus Core 1.1.0 in short notation: `[f x]` applies, `(\ a b ..)` is a lambda, `let` bindings are in order, `#name` is a builtin with its forces, and `(data ..)` is a Data constant in CBOR.

```
(let (search (\ test raw (case [#unListData raw] [(\ p [p p]) (\ s h t (case [test h] (case t [s s]) #headList))])) open (\ k x (case [#unConstrData x] (\ _ fs (case fs k))))) [open [open (\ ins txr cr (case cr (\ red more (case more [open (\ own opt _ (case opt [open [open (\ poster dl _ _ (case [#dropList 6 txr] (\ range g (case [(case [#unMapData (case g [search [#equalsData poster]])] (\ _ (case [#unConstrData red] (\ tag fields (case tag (case fields (\ w (case [#equalsData (case [#unConstrData (case [#unConstrData w] (\ _ #headList))] (\ kt [search [#equalsData [#constrData kt [#mkCons w [#mkCons [open (\ _ #headList) [search [open (\ r res (case [#equalsData r own] false (constr 1 res)))] ins]] [#unListData (data 82d87980d87a80)]]]]] (case txr (\ _ #headList))])) poster] #chooseList))) (\ _ [open [open [open (\ s _ _ _ (case [#lessThanEqualsInteger [#unIData s] [#unIData [#headList dl]]] fields))]]])))))) range] error unit))))]]))]))))]])
```

</details>

Made with Claude Code.
