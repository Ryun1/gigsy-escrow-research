/cheaper
```
58c4010100323232300330032229001914800cc02088a400a601660164445266af61200c00b914c800cc03cdd7803245326ea80364520032293375e01926ea8c05800a5200357424ccc054c05c8a4cdd7801008d286400660324446660346ebccdd280499aba00073357406ae84008dd62610782d87980d87a8000901892ba100300286ae88dd58033266e24dd6980a180a180a0031bad3574201300216a4c011191c9bac002800800488a4c01400e72005001000c80046002440044526ea800645200300401
```

**11,472 lovelace per payout** (198 bytes), and 10,199 per refund.

**How it works**

- One `search` helper does all three lookups: the poster among the signers, the lock among the inputs, and the payment among the outputs. It hands whatever comes next straight to the following step.
- The payment is compared whole: the winner's address, the full locked value, no datum and no stored script. Building it with the redeemer's own number also proves the redeemer is an award.
- The last few checks share one `case`. An award ends with the rest of the redeemers list, which has to be empty, so nothing else is running. A refund ends with its own number, which has to be 1.
- The winner has to be a key, and not the poster's. A refund needs a start time strictly after the deadline.

**Checked:** the judge's 50,789 transactions, and 383,544 more of our own against your contract, with no differences. Preprod only, and not audited.

Thanks to odinfree and ramosn, whose published entries use some of the same ideas: feeding a list straight into a search, sharing one `case` between award and refund, and the short `[NoDatum, None]` constant.

<details>
<summary>Source</summary>

Untyped Plutus Core 1.1.0 in short notation: `[f x]` applies, `(\ a b ..)` is a lambda, `let` bindings are in order, `#name` is a builtin with its forces, and `(data ..)` is a Data constant in CBOR.

```
(let (open (\ k x (case [#unConstrData x] (\ _ fs (case fs k)))) first [open (\ a _ a)] search (\ test raw [(\ p [(case [#unListData raw] p) p]) (\ h t s (case [test h] [(case t s) s] (\ x x)))])) [open [open (\ ins txr cr (case cr (\ red more (case more [open (\ own opt _ (case opt [open [open (\ poster dl _ _ (case [#dropList 6 txr] (\ range g (case (case g [search [#equalsData poster]]) (\ rd _ (case (case [#unConstrData red] (\ tag fields (case fields (\ w extra (case [#equalsData poster (case [#unConstrData [first w]] (\ kt (case kt #headList)))] [search [open (\ r res (case [#equalsData r own] false (case res [open (\ _ money _ [search [#equalsData [#constrData tag [#mkCons w [#mkCons [#headList money] [#unListData (data 82d87980d87a80)]]]]] (case txr (\ _ #headList)) extra])])))] ins [#tailList [#unMapData rd]]])) (case [#lessThanEqualsInteger [#unIData [first [first [first range]]]] [#unIData [#headList dl]]] tag)))) error unit))))))]]))]))))]])
```

</details>

Made with Claude Code.
