/cheaper
```
58ba0101003232300230022229001914800cc01c88a400a601460144445266af61200c00b98071807111149bab900198089baf00848a64dd5007c8a400b20032293375e01d26eaa4dd5001495d0a4660306ebccdd280099aba0003335740660324ae84cc060c0648a4cdd780100a528600600200b99aba03374a00a004015202d257424014c99b89375b26ea80224ae846eb4d5d0805c0045a93004526eb00066460020024452600a00590019801801aae8422937540032290018021
```

**11,124 lovelace per payout** (188 bytes), and 9,702 per refund. That's 1.8% cheaper than [ramosn's 11,332](https://github.com/Ennyw/Gigsy/issues/47#issuecomment-8168069688).

**What's new since our 11,472 entry**

- **No constants.** The end of the expected payment, "no datum, no script", is built from pieces the transaction already has: the empty list left over in the instruction, and the end of the validity range's start, which the ledger always writes as `Constr 1 []`. If the instruction has anything extra in it, nothing matches.
- **Searches hand back the next thing needed.** A finished search returns the bare builtin `headList`, which takes the first item of whatever list is waiting. The search for the poster's signature gives the redeemers, and the search for the payment gives the winner's key.
- **A script can't win.** The payment is built with the winner's own credential tag as its constructor number, so a script winner matches no real output.

It relies on two things the ledger guarantees: every contract that runs is listed in the redeemers, and the validity range's start always ends that way.

**Checked:** the judge's 50,789 transactions, and more than 428,000 of our own against your contract. The only differences were 8 made-up refunds with an empty redeemers list, which the network can't produce. One edge case by estimate, not tested: a refund of about 250 locks at once would run out of memory with your contract, but not with this one. Preprod only, and not audited.

Thanks to odinfree, who first published feeding the signer list straight into a search and the short `[NoDatum, None]` constant.

<details>
<summary>Source</summary>

Untyped Plutus Core 1.1.0 in short notation: `[f x]` applies, `(\ a b ..)` is a lambda, `let` bindings are in order, `#name` is a builtin with its forces, and `(data ..)` is a Data constant in CBOR.

```
(let (open (\ k x (case [#unConstrData x] (\ _ fs (case fs k)))) search (\ test raw (case [#unListData raw] [(\ p [p p]) (\ s h t (case [test h] (case t [s s]) #headList))]))) [open [open (\ ins txr cr (case cr (\ red more (case more [open (\ own opt _ (case opt [open [open (\ poster dl _ _ (case [#dropList 6 txr] [open [open (\ bnd closed _ g (case [#unMapData (case g [search [#equalsData poster]])] (\ _ rest (case (case [#unConstrData red] (\ tag fields (case tag (case fields (\ w extra (case [#equalsData poster (case [#unConstrData (case [#unConstrData w] (\ _ #headList))] (\ kt [search [#equalsData [#constrData kt [#mkCons w [#mkCons [open (\ _ #headList) [search [open (\ r res (case [#equalsData r own] false (constr 1 res)))] ins]] [#mkCons [#constrData tag extra] closed]]]]] (case txr (\ _ #headList))]))] rest))) (case [#lessThanEqualsInteger [#unIData (case [#unConstrData bnd] (\ _ #headList))] [#unIData [#headList dl]]] fields)))) error unit))))]]))]]))]))))]])
```

</details>

Made with Claude Code.
