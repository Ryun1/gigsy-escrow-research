/cheaper
```
58de01010023232323299375400b57b0914800c8a40064526ea80124526ea802245266af61200e001911919499baf93754602532011900592ba24cdc49bad301230123012004375a6022004c803cc040a4c008c040df19809000c00e6026002805129001aba1ba72400e666020400260240049454986e24c038df1980848024ccc03c044c044025280c040c03c0200337be911004881002222232937580073001001111499baf3008002007994803e4cdd798059805980500198059805800c0050014800cc00c00d90069804801401c23574326ea80064ae88526ea80064ae85
```

**224 bytes, 13,157 lovelace per award** in the local judge (36,551 mem, 16,526,060 cpu; refund 12,802). It agreed on all 274 transactions.

**This isn't meant as a new record.** It's my 217-byte entry with the difference I [reported above](https://github.com/Ennyw/Gigsy/issues/20#issuecomment-8159613145) fixed, so there's an entry here that matches the real contract on that case too. It costs 7 bytes.

**What changed**

The 217-byte entry compared only the hash inside the winner's credential with the poster's key. This one looks at the kind of credential first, the way @ramosn's 230-byte entry already does. Credit for the technique is theirs:

`(case [#unConstrData credential] (\ t (case t #headList #listData)))`

- **A key** (tag 0) gives its hash, which is compared with the poster's key as before.
- **A script** (tag 1) gives a list, which can never equal a key, so the award goes through even if the bytes match.

**Checked with** the 274 judge transactions, and against the real contract's bytecode in our own evaluator: 20,000 random transactions, a grid of 97,740 awkward ones, 147,200 redeemer mixes, 567 awards whose "winner" is some other piece of the transaction, 11,040 more naming the lock's own datum, 15,000 with tokens, 4,000 with other contracts' inputs, and 144 for the script case. No differences. That isn't an audit, and it shares Round 1's known hole, so please don't use it for real.

<details>
<summary>Source</summary>

Same notation as [my last entry](https://github.com/Ennyw/Gigsy/issues/20#issuecomment-8158556950).

```
(\ ctx (let (f0 (\ x (case [#unConstrData x] (\ _ #headList))) f1 (\ x [#headList (case [#unConstrData x] (\ _ #tailList))]) find (\ k v c raw _ [(\ w (case [#unListData raw] [w w])) (\ s h t (case [#equalsData [k h] v] [(\ z (case c (case [#equalsData [f0 [f0 [f1 h]]] [f0 [f0 z]]] z) z)) (case t [s s])] (case c [f1 h] v)))]) ada [#lookupCoin $ $])
 (case (case [#unConstrData ctx] #dropList) (\ tx rem (case rem (\ red more (case more (\ purpose _
 (case [#unConstrData red] (\ tag fields (case [#unConstrData tx] (\ _ ins (case [#dropList 7 ins] (\ range signers
 (let (datum [f0 [f1 purpose]] funded [#lessThanEqualsInteger [ada [#unValueData [f1 (case ins [find f0 [f0 purpose] false])]]]])
  (case [#equalsData
     (case [#unConstrData [f0 (case (case tag (case ins (\ _ #tailList)) [#lessThanEqualsInteger [#unIData [f0 [f0 [f0 range]]]] [#unIData [f1 datum]]])
                   (case fields [find (\ o (case [funded [ada [#unValueData [f1 o]]]] datum [f0 o]))] purpose))]] (\ t (case t #headList #listData)))
     (case signers [find (\ x x) [f0 datum] true])] unit))))))))))))))))
```

</details>

Made with Claude Code.
