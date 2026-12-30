/cheaper
```
58d70101003232323232300530052229001914800cc02888a400a601a601a4445266af61200c00b911948014c040dd78038cc048c04c8a4006602a602a444445266ebc02004665266ebc00401e002390028008007326ea804e45320053574402f337126eb4c068c068c068030dd69aba100f640064520036c99baf01293754603800529001aba1ba726036603e45266ebc00801294266e26402a03e900180f85261006001c046008445260080073900280080064930c00c8800888ccdefa450048810037c600444726eb000600400222937540032290018021
```

**217 bytes, 12,701 lovelace per award** in the local judge (36,088 mem, 14,841,921 cpu; refund 11,952). It agreed on all 274 transactions.

**This is @ramosn's [217-byte entry](https://github.com/Ennyw/Gigsy/issues/20#issuecomment-8162120222) with its definitions in a different order.** It costs the same, so it isn't a new record, and the credit for this version is ramosn's. Theirs builds on [my 218-byte entry](https://github.com/Ennyw/Gigsy/issues/20#issuecomment-8161858577).

**Checked with** the 274 judge transactions, and against the real contract's bytecode in our own evaluator: 20,000 random transactions, 144 script-winner cases, 216 with extra redeemer fields, 567 fake winners, 11,040 naming the lock's own datum, and 2,000 with other contracts' inputs. No differences for any whole transaction. That isn't an audit, so please don't use it for real.

<details>
<summary>Source</summary>

```
[(\ open [(\ walk [(\ value [(\ first [(\ search [open [open (\ ins txr rem (case rem (\ red more (case more [open (\ own opt _ (case opt [open [open (\ poster dl _ _ (case [#dropList 6 txr] (\ range sg [(\ _ (case sg [search [#equalsData poster]])) [walk [open (\ ref res (case res [open [open (\ lock _ money _ t s (case [#equalsData ref own] [(\ z (case [#equalsData z lock] z)) [(case t s) s]] (case (case [#unConstrData red] (\ tag fields (case (case tag [#tailList txr] [#lessThanEqualsInteger [#unIData [first [first [first range]]]] [#unIData [#headList dl]]]) (case fields (\ win extra (case extra error (case [#equalsData poster (case [#unConstrData [first win]] (\ kind (case kind #headList #listData)))] [search [open (\ a p (case [#equalsData a win] false [#lessThanEqualsInteger (case money value) (case p value)]))]]))) unit)))) lock)))]]))] ins]])))]]))]))))]]) (\ g [walk (\ h t s (case [g h] [(case t s) s] (\ _ unit)))])]) [open (\ a _ a)]]) (\ v _ [#lookupCoin $ $ [#unValueData v]])]) (\ step raw [(case [#unListData raw] step) step])]) (\ k x (case [#unConstrData x] (\ _ fs (case fs k))))]
```

</details>

Made with Claude Code.
