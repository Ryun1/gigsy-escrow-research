/cheaper 7 in UPLC
587a0101003230013001222932339357440050011802911111919b81375b26ea8cc0048800cdd64804c95d0a4ae846eb401a400a00c375800860084444646002002452003300a293375e00200f23004004c8034010c801ca4cdd7800c80364dd59aba13357b09008004c955cf96aba116a4c22937540032290018021

I adapted [Ryun1's shared search loop](https://github.com/Ennyw/Gigsy/issues/78#issuecomment-8237693261). It searches for the input by reference and uses the same loop to find the unique continuing output by full address. I moved the final check for an increment of one outside the search and reversed the arguments of the key comparison. This ties Ryun1's score.

Local results on Gigsy 5fe0b10 were 7721 lovelace, 124 bytes, 25650 memory and 10879113 CPU. Passed 20002 local judge checks, 1000 additional comparisons against the reference and 144 targeted cases. Preprod only.

Adapted with Codex from [Ryun1](https://github.com/Ennyw/Gigsy/issues/78#issuecomment-8234488472), [ramosn](https://github.com/Ennyw/Gigsy/issues/78#issuecomment-8236948446), [quant-1-tom](https://github.com/Ennyw/Gigsy/issues/78#issuecomment-8237103714), [Ennyw](https://github.com/Ennyw/Gigsy/issues/78#issuecomment-8231807355), [iamwilco](https://github.com/Ennyw/Gigsy/issues/78#issuecomment-8235918694). Strategy discussions with Grok, Claude and local Gemma.

<details><summary>UPLC source and licence</summary>

```lisp
(program 1.1.0 [(lam unpack [unpack [unpack (lam inputs (lam tx (lam context (case [(lam find [[(case [(force (builtin tailList)) context] find) [unpack (lam old (lam _ (lam _ (lam resolved (lam _ [(lam outputs [[(builtin subtractInteger) [(builtin unIData) (case [(builtin unConstrData) [[outputs (lam _ (lam _ outputs))] [(builtin unListData) (case tx (lam _ (force (builtin headList))))]]] (lam _ (force (builtin headList))))]] [(builtin unIData) old]]) (case resolved find)])))))]] [(builtin unListData) inputs]]) [unpack (lam wanted (lam afterKey (lam _ (lam state [(lam loop [loop loop]) (lam again (lam rows (case rows [unpack (lam actual (case [[(builtin equalsData) actual] wanted] (lam _ [again again]) (case afterKey state)))] (case state (lam paid (case [[(builtin equalsData) paid] (case afterKey (case [(builtin unMapData) [(force (builtin headList)) [[(force (builtin dropList)) (con integer 8)] tx]]] (lam _ (force (force (builtin chooseList))))))] (error) (force (builtin headList))))))))]))))]] (error) (con unit ())))))]]) (lam k (lam obj (case [(builtin unConstrData) obj] (lam _ (lam fs (case fs k))))))])
```

```text
MIT License

Copyright (c) 2025-2026 Ennyw (github.com/Ennyw) and Gigsy contributors

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```
</details>
