# Techniques from other fields, translated to UPLC (x0-lit, 2026-12-28)

Base: `candidates/x0/base-11253.src`, 1529 bits, 298.8 steps, 11,253. Nothing here beats it. Files: `candidates/x0/lit/`.
[R] = read at the source, [I] = inferred or computed here, [S] = search summary only. "Quick" = `check.py` without `--full`.

## Where the base's run time goes (`prof.py`, average of the 12 awards) [I]
Lovelace: var 560, lam 546, equalsData 542 (4.67 calls at 65 or more), app 414, case 283, builtin 187, everything else about 180.
`open` runs 8.5 times. One step off its body is worth about 59 lovelace (11 bits). One equalsData fewer is worth at least 65 (12 bits).

## Priced translations
| file | idea | price | bits | steps | exact |
|---|---|---|---|---|---|
| `a-droplist` | winner check `headList (case (unConstrData cred) dropList)` for `\kt. case kt headList` | 11,262 | 1529 | 298.8 | not run |
| `e-inner-check` | same check, wrapped round `tag20` inside the payment | 11,262 | 1528 | 298.8 | quick |
| `b-selflast` | loop gets itself last: `(case t s) s` | 11,253 | 1529 | 298.8 | not run |
| `c-lbnone` | `[None]` read from the validity range, no Data constant | 11,408 | 1517 | 331.8 | quick |
| `d-lbnone-nofirst` | the same without `first` | 11,431 | 1521 | 328.8 | quick |

### 1. Padding (Plutus flat; `pad.py`)
- The base has 1 bit of filler before its constant and 7 at the end. Two bits fewer AFTER the constant save a byte (44).
- The dropList check is 3 bits smaller but sits BEFORE the constant, so the filler eats it, and dropList costs 9 more to run.
- `e` is one bit short of 193 bytes, which would be about 11,218. It needs 1 bit less after the constant, or 1 to 2 bits (mod 8) moved from after to before.
- Tried on paper: swapping `search`'s arguments moves 49 bits (1 mod 8), but the signer search then loses its partial application (+16).

### 2. Constants found in the environment (sizecoding.org, "Need a constant?") [R]
- http://www.sizecoding.org/wiki/General_Coding_Tricks : look for the constant in bytes you already have.
- The ledger always builds a lower bound as `LowerBound x True` [R: `transValidityInterval` in cardano-ledger's Alonzo TxInfo.hs; `lowerBound`, `to`,
  `always` in PlutusLedgerApi/V1/Interval.hs]. So the tail of its fields is always `[Constr 1 []]`, which is `[None]`.
- The tails left on the stack by the `Just` and the purpose are `[]`, so `constrData tag20 u14` is NoDatum. Constant 98 bits, replacement 78.
- Net -12 bits and 2 bytes, but two more opens per award (+33 steps): +155. It pays only in a design that opens the lower bound on awards anyway.
- With no start time the lower bound's fields are exactly `[NoDatum, None]`. NOT usable: an award may carry a start time.

### 3. Loops (Tromp's AIT repository) [R]
- https://github.com/tromp/AIT/blob/master/lists/reverse.lam : `R = \x\xs\t. xs R (..)`. The list calls the recursion, which is itself the branch.
- https://github.com/tromp/AIT/blob/master/ait/int.lam (162-bit self-interpreter): `(\x. x x)` shared, `skipvar = \l. l l _` passes a spare argument.
- Strict form: `[(\p [(case L p) p]) (\h t s ..[(case t s) s]..)]`. Same bits and steps as `[(\p [p p]) (\s h t ..)]`: 0 saved.
  Its only gain is freedom: the self argument arrives after head and tail, so a branch may drop it or put something else there.
- Y is 25 bits in BLC against `x x` at the call; in UPLC a named Y costs more than the 36 bits of `[(\p [p p]) ..]`.
- Recursion on raw Data (`s s test t`), tie outside the test: +11 and about +36 bits [I].

### 4. Library learning (Stitch, babble, Scalus)
- Stitch https://arxiv.org/abs/2211.16605 [R, via a page summary]: utility = corpus saved minus the abstraction's cost; no higher-order abstractions.
- babble https://arxiv.org/abs/2212.04596 [R, abstract]: anti-unification over an e-graph, so equal programs with different text can share.
- Scalus has the one-hole version, CommonContextExtraction.scala [R].
- `mine.py`: all pairs, up to 3 holes, holes may take binders. Best new abstraction: -11 bits (a loss) on the base, -5 on 11,307.
  So neither has syntactic sharing left. The "modulo theory" part (rewrite first, then mine) was not run.

### 5. Combinators, directors, jot and iota
- Blynn, https://crypto.stanford.edu/~blynn/compiler/golf.html [R]: records come from choosing the basis and flipping the booleans to fit it.
- In UPLC a named B costs 64 bits and saves 4 a use (`[B f g]` 20 against `\x. f (g x)` 24), so it needs 17 uses. Iota and jot: 16 bits a leaf. Dead [I].
- What does carry over is a builtin as the director. `dropList` replaces `\_ fs. fs` in `open` for 15 bits against 20, when the tag is 0.
  It breaks here: the purpose and `Finite` have tag 1, and the reference accepts a datum with any tag. Repairs cost over 40 bits.

### 6. Plutus sources
- Plutus 1.62 to 1.73 release notes [R]: hoisted polymorphic builtins, LetFloatOut, ApplyToCase, EvaluateBuiltins, CollapseCase (list cases into dropList).
  Hoisting headList is -11 bits; ApplyToCase costs 10 more bits at three arguments; CollapseCase on `case txr (\u headList)` is 72 bits against 37 [I].
- Folding `unListData (data ..)` into a `list data` constant: about +13 bits, -18 lovelace of run time. Loses about 50 [I].
- Plutarch 1.11 to 1.15 changelog [R]: `case` on bools and pairs beats ifThenElse and fstPair/sndPair; `pfix` unhoisted for speed. Nothing new.
  `sndPair` in `open` is 3 bits less and about 12 lovelace more a call: loses about 85 [I].
- `case` on constants [R]: https://plutus.cardano.intersectmbo.org/docs/delve-deeper/casing-constants . Agrees with what we use. `case` on Data is PV12.
- UPLC-CAPE [R, file list]: still Plinth, Scalus, Pebble, Plutarch and OpShin output; submissions were not decompiled.

### 7. Check scheduling
Every check passes on a priced award, so order changes only the padding. Nothing transfers.

## Not covered
codegolf.stackexchange.com refused the fetch, so no JavaScript, Haskell or Clojure tips pages were read. LC.pdf and arXiv 1910.03217 came back unreadable.
No SundaeSwap or Anastasia Labs note at UPLC level was found. DreamCoder, slotted e-graphs, optimal sharing, Pebble, CIP-117/133/138/153/156 weren't read;
Plutuz only as a file list. Aiken: top of the changelog only.
