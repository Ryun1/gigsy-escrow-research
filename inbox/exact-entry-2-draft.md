/cheaper
```
58dd010100232323299375400957b0914800c88ca400a4526ea80164526ea802645266af61200e001911919499baf301299008c802c95d1266e24dd69809180918090021bad30110026401e602052600460186f8cc04800601d301300140283374a00c66ae82400e666020400260240049440134986e24c028df1980848024ccc03c044c044025280c040c03c0200cdefa4500488100088888ca4dd6001cc004004445266ebcc02000801e653200f3375e601660166014006601660160034990014800cc00c00d90069804801401c23574326ea80064ae88526ea80064ae85
```

**223 bytes, 13,135 lovelace per award** in the local judge (36,685 mem, 16,729,668 cpu; refund 12,772). It agreed on all 274 transactions.

**Like my [last entry](https://github.com/Ennyw/Gigsy/issues/20#issuecomment-8159935336), this isn't a new record.** It also pays an award to a script whose hash bytes match the poster's key, as the real contract does, and it's one byte smaller.

**What changed**

- **The self-award check compares whole credentials.** It builds `Constr 0 [signer]` and compares that with the winner's credential, so a script with the same bytes stays different. This is how @ramosn's 236-byte entry does it.
- **The 0 is the transaction's own constructor tag, and the empty list is what's left after the purpose**, so neither needs a constant. I got here separately, but @odinfree [posted it first](https://github.com/Ennyw/Gigsy/issues/20#issuecomment-8160420240).
- **An underpaid output now stands for the redeemer, not the datum.** The redeemer contains the winner, so the two can never be equal.
- **The only-one-lock check** is written as `(case (case c SAME_CONTRACT unit) z)`, which saves 2 bits.

**Checked with** the 274 judge transactions, and against the real contract's bytecode in our own evaluator: 20,000 random transactions, a grid of 97,740 awkward ones, 147,200 redeemer mixes, 567 awards whose "winner" is some other piece of the transaction, 11,040 more naming the lock's own datum, 15,000 with tokens, 4,000 with other contracts' inputs, and 144 for the script case. No differences. That isn't an audit, and it shares Round 1's known hole, so please don't use it for real.

<details>
<summary>Source</summary>

Same notation as [my 217-byte entry](https://github.com/Ennyw/Gigsy/issues/20#issuecomment-8158556950).

```
(\ ctx (let (f0 (\ x (case [#unConstrData x] (\ _ #headList))) f1 (\ x [#headList (case [#unConstrData x] (\ _ #tailList))]) find (\ k v c raw _ [(\ w (case [#unListData raw] [w w])) (\ s h t (case [#equalsData [k h] v] [(\ z (case (case c [#equalsData [f0 [f0 [f1 h]]] [f0 [f0 z]]] unit) z)) (case t [s s])] (case c [f1 h] v)))]))
 (case (case [#unConstrData ctx] #dropList) (\ tx rem (case rem (\ red more (let (ada [#lookupCoin $ $])
 (case more (\ purpose nil (case [#unConstrData red] (\ tag fields (case [#unConstrData tx] (\ zero ins (case [#dropList 7 ins] (\ range signers
 (let (datum [f0 [f1 purpose]] funded [#lessThanEqualsInteger [ada [#unValueData [f1 (case ins [find f0 [f0 purpose] false])]]]])
  (case [#equalsData
     [f0 (case (case tag (case ins (\ _ #tailList)) [#lessThanEqualsInteger [#unIData [f0 [f0 [f0 range]]]] [#unIData [f1 datum]]])
               (case fields [find (\ o (case [funded [ada [#unValueData [f1 o]]]] red [f0 o]))] purpose))]
     [#constrData zero [#mkCons (case signers [find (\ x x) [f0 datum] true]) nil]]] unit)))))))))))))))))
```

</details>

Made with Claude Code.
