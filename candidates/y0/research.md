# Outside ideas for a 1500-bit UPLC term (y0, 28 December 2026)

Files are in `candidates/y0/research/`. "Code bits" leave out the 24 header bits and both fillers.
A step is about 1.25 bits, and a byte (8 bits) is 44. `S` below is the payment search.
base-11153.src appeared while this ran, so savings are given against both bases.

**Result: `research/n4.src` prices at 11,124** (193 bytes, 1502 code bits, 281.8 steps, refund 9,983).
That is 129 under base-11253 and 29 under base-11153. The trap test refuses it, as the
reference does. Quick test: EXACT on everything the chain can produce (2 differences on a transaction it can't).
`--full` was not run. The judge run was still queued at 23:27 UTC; it will write `research/n4-judge.txt`.

## Ideas, ranked by saving

### 1. Two fillers, not one: move bits across the data constant (-44, tested)
The constant's bytes must start on a byte boundary, so the program is rounded up twice: before the
constant (1 to 8 bits) and at the end (1 to 8). The two fillers add up to either p or p+8 for the same code.
- Fewest bytes for c code bits: `ceil((c + 26) / 8)` + 2. If a file is above that, a free reordering may win a byte.
- Moving k bits from after the constant to before it changes the fillers by k mod 8 each, in opposite directions.
- Free moves here: swap the arguments of `equalsData` (poster: 12 bits); put `case rest error ..` outside or
  inside the winner check (22 bits). Neither changes the code bits or the steps.
- n1 had fillers 3 + 7. Both moves together (22 - 12 = 10, which is 2 mod 8) give 1 + 1: 11,168 -> 11,124.
      old  (case [#equalsData poster KEY] (case rest error extra))
      new  (case rest error (case [#equalsData KEY poster] extra))
- `research/pads.py FILE..` prints both fillers. Run it on every candidate before calling it a loser.
  base-11153 is already at its minimum (1493 bits, fillers 2 + 1).

### 2. Drop `first`, with a chain for the refund and an eta-reduced field read (-10 steps, +12 bits)
`first` costs 44 bits to define, and an award pays steps to build it but uses it once.
      refund start  [[open [open [open (\ s _ _ _ (case [#lessThanEqualsInteger [#unIData s] ..] tag))]]] range]
      credential    (case [#unConstrData w] (\ _ #headList))      40 bits + w; no call to `open`
- The second line is the general cheap "first field" when it's used once: `(\ _ #headList)` is 19 bits and
  takes the fields list directly, so nothing has to be named.
- On w1 (idea 3): 1490 -> 1502 bits, 294.8 -> 281.8 steps, 11,162 -> 11,168. With idea 1 it becomes 11,124.
- X5 has the chain too (`h-nofirst`, 11,220) but reads the credential through `open`, which costs 10 more steps.

### 3. Let the search's hit eat the credential's fields (-3 bits; +8 for `dropList`)
base-11153 checks two tags (redeemer and credential) and pays `case tag` for one of them. Instead:
      [S (case [#unConstrData CRED] #dropList)]      S returns headList, which takes the key
- `dropList` empties a script's fields, so `headList` fails. The payment then uses the redeemer's own tag as its
  constructor number, which proves that tag is 0 (ledger outputs are always Constr 0). `case tag A B` goes.
- 1493 -> 1490 code bits. Alone it prices at 11,162 (`w1.src`); it pays only together with 1 and 2.

### 4. Second field by a partly applied opener (-7 bits on base-11253, tested)
      old  (case res [open (\ _ money _ X)])  with  [#headList money]           77 bits
      new  X  with  [open (\ _ #headList) [#headList res]]                      70 bits
- `v1.src` is 1504 -> 1497 code bits. With the `dropList` key (`v2.src`): 1494 bits and 11,219, or -34.
- base-11153 already has this form. The enumerator (idea 6) finds nothing shorter than 70.

### 5. A builtin in place of a binder used once at the end (-1 bit each)
`\ extra .. extra` costs 4 + 12 = 16; ending with bare `#nullList` costs 15 and accepts only the empty list:
      (case fields (\ w (case .. (case rest error #nullList))) ..)
- `w2.src`: 1489 code bits, but the fillers go wrong (11,213). Keep it for when one bit decides a byte.
- General rule (eta): look for `\ x` whose only use is the last argument of a builtin or of a case branch.

### 6. Enumerate fragments by type and size (method; cheap and conclusive)
Generate every term of a given type in order of bits and test it on examples. Types cut the numbers enough that
Python does 1.7 million terms in 43 s. `synth.py TARGET MAXBITS`; `linear.py` uses each free variable once.
| Fragment | Shortest found | Bits | Searched to |
|---|---|---|---|
| outputs from `txr` | `(case txr (\ _ #headList))` | 37 | 60 |
| start time, with `first` named | `[first [first [first range]]]` | 60 | 62 |
| value from the input's rest | `[open (\ _ #headList) [#headList res]]` | 70 | 72 |
| body of `open` | as now (71); `(case [#sndPair [#unConstrData x]] k)` is 68 | 68 | 79 |
| winner's key, with `first` named | `[#headList (case [#unConstrData [first w]] #dropList)]` | 83 | 84 |
| both lists empty, then unit | `(case (case rest error extra) error unit)` | 56 | 56 |
| the same plus the winner check | 30 terms tie, none shorter | 74 | 74 |
- So these pieces are finished, within the builtins and types the tool knows. The `sndPair` opener saves 3 bits
  but costs about 12 lovelace on each of some 9 calls.
- Not settled: the redeemer split with both checks (about 124 bits) and the loop (about 185) ran out of time.
  A compiled version with the same types is the best next use of this method.

## Worked out on paper, and lost
- **Opener for a list's head**, `\ k l (case l [open k])`: saves 22 at each of two sites, costs 62. Needs three.
- **Naming `[open [open _]]`**: costs 56, saves 16 a site, and there are two. Needs four.
- **Opener that hands over the fields list** (so an endless time range doesn't fail): about +5 bits.
- **Opener built on `dropList`** (5 bits shorter, checks tag 0): the spending purpose and a finite time are
  Constr 1, so both need their own code. About +10 bits.
- **`[#constrData tag extra]` as the NoDatum**, which would prove `extra` is empty: about +30 bits.
- **All endings return false** (`case R unit`, 5 bits shorter): the two extra checks cost 10.
- **Loop hit returns the element** (12 bits, not 15): the input search gets 8 bits shorter overall, but the
  signer search then loses the rest of the fields and needs about 63 more.
- **`tag` for `false` in the input test**: 12 bits against 11.

## When a helper pays (section 4 of the task)
For a context of B bits (holes not counted) with m holes, used n times:
`saving = n(B - 12 - 4m) - (8 + B + 16m)`. This is Stitch's utility formula with our prices.
| Uses | no hole | 1 hole | 2 holes |
|---|---|---|---|
| 2 | B > 32 | B > 56 | B > 80 |
| 3 | B > 22 | B > 36 | B > 50 |
| 4 | B > 18 | B > 29 | B > 40 |
- Add 16 a site when the site is `\ x C[x]`, because the binder and its use both go.
- Add steps: about 3 to build the helper and 3 for each call made in an award. A use that only a refund runs is free.
- Checked by hand on base-11153: `[#equalsData poster]` twice (27 bits, no hole) misses by 5 bits, and
  `(\ _ #headList)` twice (19 bits) misses by 13. I found no context that pays.
- Lambda dropping (use the outer variable, don't pass it) always wins here, as a variable costs 12 at any depth.
  Lifting never pays on size. GHC's lifting rules are about heap use and don't carry over.

## Sources
Useful:
- Stitch: https://ar5iv.labs.arxiv.org/html/2211.16605 (the utility formula)
- Observational equivalence, and why open terms break it: https://people.csail.mit.edu/asolar/SynthesisCourse2020/Lecture3.htm (search summary only)
- Lambda dropping: https://brics.dk/RS/99/27 (abstract only) and selective lifting: https://ar5iv.labs.arxiv.org/html/1910.11717

Read, nothing new for us:
- Aiken's shrinker (the four passes we hadn't seen: carry args to branch, split body lambda, case-constr apply,
  builtin currying is by name only): https://github.com/aiken-lang/aiken/blob/main/crates/uplc/src/optimize/shrinker.rs
- Scalus passes, by their doc comments (common context extraction is the one-hole case of the table above; let regrouping
  pays from 5 bindings): https://github.com/scalus3/scalus/tree/master/scalus-core/shared/src/main/scala/scalus/uplc/transform
- Plutus `ApplyToCase` (3 or more arguments) and the pass list: https://github.com/IntersectMBO/plutus
- UPLC-CAPE: smallest now are two_party_escrow 1,040 bytes, linear_vesting 652, htlc 553, all Scalus output: https://github.com/IntersectMBO/UPLC-CAPE
- A hand-written 2026 contract with `case` and `dropList` (same loop as ours, longer openers): https://github.com/Ryun1/improve.blue
- September 2026 Plutus update (case on Data is for a later protocol version): https://updates.cardano.intersectmbo.org/2026-09-09-plutus-core
- Combinator golf: https://crypto.stanford.edu/~blynn/compiler/golf.html . Its gains come from 2 to 5 bit combinators; ours cost 12 a mention.
- Busy beaver for lambda terms: https://wiki.bbchallenge.org/wiki/Lambda_calculus ; SectorLambda: https://jart.dev/lambda/ (self-application in place of Y, as we do)
- Plutonomicon optimisations: https://plutonomicon.github.io/plutonomicon/optimisations ; a 92-byte search contract: https://gist.github.com/nau/b8996fe3e51b0e21c20479c5d8548ec7
- Code golf by LLM loop (the gains came from new shapes, found by hand): https://yuchen-mao.vercel.app/blog/google-code-golf and https://github.com/SakanaAI/google-code-golf-2025

Only searched, or read by commit titles, with nothing on small terms found: Plutarch, Plutuz (an evaluator in Zig),
Anastasia Labs, SundaeSwap, babble, Kiselyov's bracket abstraction, the Google code-golf paper.
Not read: Tromp's paper (the PDF didn't extract), STOKE, Souper, egg.
