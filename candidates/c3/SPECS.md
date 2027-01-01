# Lines for a .spec, by kind of check

The notation is at the top of `lab/c3/build.py`. Whole examples: `candidates/c3/practice/*.spec`. Lines marked * are tested on a practice contract; the others are only written down.

| Check | Line |
|---|---|
| only a spend | `(one @tag)`* |
| somebody named in the datum signs | `(find [#unListData @signed] x [#equalsData x @d.0])`* |
| that person signs, or something else holds | `(any [#unListData @signed] x [#equalsData x @d.0] ELSE)`* |
| a word whose SHA-256 is in the datum | `[#equalsByteString [#sha2_256 [#unBData @red]] [#unBData @d.0]]`* |
| not before a time (the start is always inclusive) | `[#lessThanEqualsInteger [#unIData @d.1] [#unIData @time.0.0.0]]`* |
| not after a time (the end is always exclusive; `<` or `<=` depends on the contract) | `[#lessThanEqualsInteger [#unIData @time.1.0.0] [#unIData @d.1]]` |
| only one contract runs | `(none [#tailList [#unMapData @redeemers]])`* |
| our own input, then more checks on it | `(first [#unListData @inputs] i [#equalsData @i.0 @own] THEN)`* |
| a payment to an address in the datum, of at least a price | `practice/sale.spec`* |
| a payment to a key in the datum | `[#equalsData @o.0.0 [#constrData 0 [#mkCons @d.0 nil]]]`* (any staking part), or `[#equalsData @o.0.0.0 @d.0]` with a check that the tag `@o.0.0^` is 0 |
| the ADA in an output | `(case [#headList (case [#headList [#unMapData @o.1]] (\ _ #unMapData))] (\ _ #unIData))`* |
| how many of a token | `[#lookupCoin POLICY NAME [#unValueData @o.1]]`* |
| pays back to itself, same value, new datum | `practice/count.spec`* |
| a new inline datum | `[#constrData 2 [#mkCons NEW nil]]`* |
| something looked at, not spent | `(find [#unListData @look] i ..)`, fields as an input's |
| minted or burned | `[#lookupCoin POLICY NAME [#unValueData @mint]]` |

Say a check two ways with `(alt A B)` whenever there are two. A rule with "or" between two searches: put the one that's likelier in the scored transactions first.
