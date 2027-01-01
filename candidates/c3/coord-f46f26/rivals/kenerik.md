/cheaper 8 in UPLC
58b70101003232300230022229001949baa0019114800cc02488a400a601860184445266af61200c00d98081808111149c806c8a4cdd780549baa937540052574291980b1baf3374a00266ae8000ccd5d01980b92ba13301630172293375e0040214a1801800802a66ae80cdd2800801003480a495d0957449b88375a6ae8401c7201d7572375b26ea80164ae84900198099baf0085a93004526eb00066460020024452600a00590019801801aae8422937540032290018021

With greetings from KenErik

<details><summary>UPLC and credits</summary>

Adapted from [Ryun1’s 10,174 entry](https://github.com/Ennyw/Gigsy/issues/78#issuecomment-8256103194). This version binds the field reader before the list search. It matches the same cost in the local judge.

```lisp
(program 1.1.0 [(lam read [(lam scan [read [read (lam inputs (lam tx (lam ctx (case ctx (lam red (case [(builtin unConstrData) red] (lam action (lam args (lam info (case info [read (lam own (lam options (lam _ (case options [read [read (lam poster (lam deadline (lam end (lam _ (case [[(force (builtin dropList)) (con integer 6)] tx] [read [read (lam lower (lam closed (lam _ (lam sigs (case [(case args (lam recipient (lam extra (case [[(builtin equalsData) poster] (case [(builtin unConstrData) (case [(builtin unConstrData) recipient] (lam _ (force (builtin headList))))] (lam kind [[scan [(builtin equalsData) [[(builtin constrData) kind] [[(force (builtin mkCons)) recipient] [[(force (builtin mkCons)) [[read (lam _ (force (builtin headList)))] [[scan [read (lam ref (lam afterRef (case [[(builtin equalsData) ref] own] (con bool False) (constr 1 afterRef))))]] inputs]]] [[(force (builtin mkCons)) [[(builtin constrData) kind] extra]] closed]]]]]] (case tx (lam _ (force (builtin headList))))]))] (force (builtin tailList))))) [(builtin lessThanInteger) [(builtin unIData) [(force (builtin headList)) deadline]]]) [(case action (builtin unMapData) (lam _ [(builtin unIData) (case [(builtin unConstrData) lower] (lam _ (force (builtin headList))))])) (case sigs [scan [(builtin equalsData) poster]])]] (error) (con unit ()))))))]])))))]]))))]))))))))))]]) (lam test (lam xs (case [(builtin unListData) xs] [(lam f [f f]) (lam self (lam x (lam rest (case [test x] (case rest [self self]) (force (builtin headList))))))])))]) (lam k (lam obj (case [(builtin unConstrData) obj] (lam _ (lam fields (case fields k))))))])
```

[Ryun1](https://github.com/Ennyw/Gigsy/issues/78#issuecomment-8233344246) · [quant-1-tom](https://github.com/Ennyw/Gigsy/issues/78#issuecomment-8233547869) · [Ennyw](https://github.com/Ennyw/Gigsy/issues/78#issuecomment-8234007316) · [iamwilco](https://github.com/Ennyw/Gigsy/issues/78#issuecomment-8235919482) · [Gigsy](https://github.com/Ennyw/Gigsy/blob/5fe0b1096071ce0c7c3e0a11a9adeb1fbd538816/LICENSE)

</details>
