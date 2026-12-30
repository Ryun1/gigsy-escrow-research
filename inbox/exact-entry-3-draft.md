/cheaper
```
58d80101003232323232300530052229001914800cc02888a400a601a601a4445266af61200c00b911948014c040dd78038cc0408c0508a4006602c602c44445266ebc01c04665266ebc00401a002900198040043326ea804e452005900191499baf01293754603c00529001aba1ba73326ae880666036603e45266ebc00801294266e26402603e900180f88008c99b89375a6038603860380186eb4d5d0807c0045a00a003808c00888a4c01000b2003300300349261149bac0019801001088ccdefa450048810037c60046002440044526ea80064520030041
```

**218 bytes, 12,755 lovelace per award** in the local judge (36,238 mem, 14,865,921 cpu; refund 11,993). It agreed on all 274 transactions.

**This isn't a new record:** it's 0.8% cheaper than my 217-byte entry, and a record needs 1%. It's a new design that, unlike that entry, also matches the real contract on the script-winner case I [reported earlier](https://github.com/Ennyw/Gigsy/issues/20#issuecomment-8159613145).

**How it works**

The award and refund checks happen during one walk over the inputs, and the poster's signature is checked after it.

- **At our own lock** it does the award or refund check, then returns the lock's own payment credential.
- **At every input before it**, it checks that the input's credential is different from the one returned. If two locks from this contract are spent together, the later one's run fails, and that refuses the whole transaction.
- **An output has to match the winner's address first**, and only then is its amount compared. Some earlier designs, mine included, swapped an underpaid output for a placeholder, which then had to be something no redeemer could name as the winner. Here there's no placeholder.
- **The self-award check** opens the winner's credential. For a key it compares the hash with the poster's; for a script it compares the wrapped field list, which can never equal a key hash. So a script with the poster's bytes can still be paid, as in the real contract.
- **One small loop does all the list walking**: the inputs, the signers and the outputs.
- **Reading the ADA**: the function that reads it takes a list's head and tail, so it can be used directly as a branch of `case`, with no `headList`.

**Credits:** three of these ideas were posted first by @ramosn, in their [221-byte entry](https://github.com/Ennyw/Gigsy/issues/20#issuecomment-8160557332): the function that opens a value and passes on its fields, checking only the inputs before our own, and choosing between `#headList` and `#listData` by the credential's tag. It builds on work by @iamwilco, @Ennyw, @Posada-bot and @odinfree too. Thank you all.

**Checked with** the 274 judge transactions, and against the real contract's bytecode in our own evaluator: 20,000 random transactions, a grid of 97,740 awkward ones, 147,200 redeemer mixes, 567 awards whose "winner" is some other piece of the transaction, 11,040 more naming the lock's own datum, 15,000 with tokens, 4,000 with other contracts' inputs, 56,214 red-team cases, and 144 for the script case. No differences for any whole transaction. That isn't an audit, and it shares Round 1's known hole, so please don't use it for real.

<details>
<summary>Source</summary>

`[f x y]` applies, `(\ a b …)` is a function, `#name` is a builtin with its forces, and `$` is an empty bytestring. `(case x A B)` on a boolean is false then true, on a list is not-empty (given the head and tail) then empty, on a whole number counts from 0, and on a pair has one branch. A branch that isn't there fails.

```
(let (open (\ k x (case [#unConstrData x] (\ _ fields (case fields k))))
      first [open (\ a _ a)]
      value (\ v _ [#lookupCoin $ $ [#unValueData v]])
      walk (\ step raw (case [#unListData raw] [step step]))
      search (\ test [walk (\ self head tail (case [test head] (case tail [self self]) (\ _ unit)))]))
 [open [open (\ ins txrest ctxrest (case ctxrest (\ red more (case more
  [open (\ own option _ (case option [open [open (\ poster deadline _ _
   (case [#dropList 6 txrest] (\ range signers
    [(\ _ (case signers [search [#equalsData poster]]))
     [walk (\ self [open (\ ref resolved (case resolved [open [open (\ lock _ money _ tail
       (case [#equalsData ref own]
         [(\ found (case [#equalsData found lock] found)) (case tail [self self])]
         (case (case [#unConstrData red] (\ tag fields (case tag
            (case fields (\ winner extra
              (case [#equalsData poster (case [#unConstrData [first winner]] (\ kind (case kind #headList #listData)))]
              (case (case [#tailList txrest] [search [open (\ address paid
                  (case [#equalsData address winner] false [#lessThanEqualsInteger (case money value) (case paid value)]))]]) extra))))
            (case [#lessThanEqualsInteger [#unIData [first [first [first range]]]] [#unIData [#headList deadline]]] fields))))
          error lock)))]]))]) ins]])))]]))]))))]])
```

</details>

Made with Claude Code.
