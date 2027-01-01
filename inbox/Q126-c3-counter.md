# Counter, by hand (session c3-counter-0d26ba, 30 December 2026)

Start: 10,497. Best here: `W01.src`, **7,937** (127 bytes, 995 bits, 4 usable spare, 265 steps). It joins my `R0.src` (8,112)
with session f4d10f's `atlas/cw5.src` (8,046), found separately and nearly the same.

## W01, the final layout
```
J = \k x. open record x, give k its first field and the rest
W = [J (\key V k. loop)]     takes a record; key = its first field, V = its other fields. A hit calls k with
                             V's first, V's rest, the found record's second field, what follows it, then the rest of the list
[W info K1 inputs]           key = own reference, V = [Option datum]; K1 = [J (\n _ _ o _ _ ..)] so n comes out opened
G = [W o]                    key = our address, V = [value, ..]
[G K2 outputs], then [G unit] on the outputs after it
```
- From cw5: the search hands on the record's other fields, so neither own reference, address nor our value is named or fetched.
- New here: cw5 only uses its search as `[J W]`, so the opener goes inside W. 16 bits and 3 steps less.
- R0's `num` helper no longer pays: only the output's datum still needs it. R0's order (redeemers first, `unit` last) and
  cw5's (last search returns `[#dropList 6]`, redeemers last) cost the same, W01 and W11.
- `X1.src`: the redeemers check without tailList, `(case map (.. (\ _ [G unit])))`: 4 bits less, 10 steps more, 7,955.
- `W00.src`: `[W o]` written twice: 4 bits less, 10 steps more, 7,966.
- Another 4 bits off W01 at no extra step would save a byte. I didn't find them.

The table, facts and argument below were written for R0. The checks are the same ones in W01: S1, S2 and S3 are the three uses
of W, `(case opt num)` is K1's opening of the option, and a search that finds nothing still gives back a function.

## R0

```
op     = \k x. open record x, give k its first field and the rest      (6 uses)
num    = [op (\n _ _ [#unIData n])]       used as (case LIST num): the number in the record at the head of LIST
search = \key k. loop: open each element; first field = key ? (case b k), then the rest of the list : go on.  Empty list: k
[op [op X]] ctx      X gets inputs, rest of tx, [redeemer, info]
```
`search own K1 inputs`, `search addr K2 outputs`, then `search addr unit` on what's left. With `unit` as the continuation an
empty list gives unit (allowed) and a hit applies unit to an argument (fails). With a real continuation an empty list gives back
a function, which isn't unit, so the script fails. One helper serves all three searches.

## Where the money goes in R0
Lovelace is approximate: bits x 5.5 + steps x 6.93, builtins' own run cost extra (about 610 in total, 4 equalsData being about 330).

| Part | Bits | Steps in a scored transaction | About |
|---|---|---|---|
| version, header | 24 | 0 | 130 |
| op with its let | 87 | 9 calls, about 10 each | 1,100 |
| search with its let | 223 | 3 calls, 3 elements | 2,000 |
| num with its let | 59 | 2 calls (without op's part) | 370 |
| context and tx opened, X's names | 44 | 8 | 300 |
| info found and opened | 65 | 10 | 430 |
| one redeemer | 117 | 14 | 740 |
| S1 call | 63 | 10 | 420 |
| own output opened, S2 call | 120 | 22 | 810 |
| value the same | 73 | 9 | 460 |
| n + 1 | 90 | 11 | 570 |
| nobody else (S3 call) | 42 | 5 | 270 |

Bits are counted from the node sizes and add up to within 12 of 1,019 (shared lets). Steps per part are read off `prof.py` by hand and are rough: the last column
adds up to about 7,600 of 8,112. Use it to see where the weight is, not as exact prices.

## Facts that helped
1. An output datum's tag needs no check once its field is read as a number: a hash is bytes, so unIData fails; no datum has no
   first field. No constrData, mkCons, nil or equalsData: about 44 bits and 75 of run time.
2. `(case [#subtractInteger new old] error X)` is "new = old + 1": 0 fails, 1 goes on, anything else is out of range. No constant 1.
3. `unit` as a continuation: a search that must find nothing is the ordinary search with `unit`.
4. An opener that takes the continuation first chains: `[op [op X]]` opens the context and the transaction in 32 bits, and is
   itself the program, so the outer lambda goes too. It pays from about 5 uses. `(case LIST [op K])` opens the head of a list.
5. Opening with `(case [#unConstrData x] (\ _ f (case f k)))` is 3 bits more than `#sndPair` and saves 12 of run time a call.
6. `(case b k)` for a hit, not `[k b]`: 2 bits more in the loop, but the first field and the rest arrive separately.

## Facts that didn't
- Exactly one redeemer means ours is the only Plutus input, but a native script input has no redeemer and also has a script
  credential, so the reference comparison has to stay.
- n in our own output's datum: the input may hold it by hash, so n has to come from info.
- Own reference from the redeemers map's purpose: dearer than info, which must be opened for n anyway.
- Comparing value and datum as one list needs the actual reference script spliced in: about 39 bits more (counted, not built).
- `(case D #dropList)` in op: 5 bits less, but info has tag 1 and an inline datum tag 2, so both need their own opening (N00h, 8,327).

## Layouts
| File | Price | What | Why |
|---|---|---|---|
| R0 | 8,112 | above | |
| T1 | 8,112 | session f4d10f's order (the last search returns `[#dropList 6]`, applied to the rest of the transaction, redeemers checked last) with R0's num | same 1,019 bits; their own version, without num, is 8,244 |
| S_sa | 8,112 | `[search addr]` shared | 4 bits more, same bytes |
| S_numin | 8,139 | num opens by itself | 20 bits more, 11 steps fewer |
| S_snd | 8,221 | op with sndPair | run time |
| Q00 | 8,244 | datum and option opened into continuations, no num | 23 bits more |
| R_branch | 8,267 | loop as the branch of case | the empty list must give k, so k is needed twice: 35 bits more, 3 steps fewer |
| S_self | 8,311 | search gets itself as an argument | 44 bits more |
| S_loopin | 8,314 | loop opens records itself | 47 bits more, 9 steps fewer |
| S_vb | 8,317 | a hit goes on through the same loop with a new continuation; no third search | fewest bits (999), but it walks the other input too: 34 steps and a comparison |
| N00h | 8,327 | op with dropList | above |
| L000, L010, L111, L212 | 8,676 to 8,726 | search helper; no opener, opener, continuation opener | no chaining |
| M10100 | 8,665 | the same, info's fields as one list | |
| a1 | 9,099 | first search-helper layout | |
| C01 | 9,903 | best-10368's layout, loops as branches of case, and the number check of R0 | loops written out, 404 bits more than R0 |
| C00 | 10,479 | the same with its own datum check | the new loop form alone gains nothing there |
| b | 10,453 | the old best with 8 wasted bits gone | loops written out |

The other files are small variants of these; `g*.py` make and price them.

## Exactness, check by check
| ours.ak | R0 |
|---|---|
| `Some(count) = datum` | `(case opt num)`: None has no fields, so the case fails |
| one redeemer | `#tailList` of the map must be empty |
| find own input | S1, first field = own reference. References are unique |
| an output at our address | S2, whole address compared, staking part included. Not found: a function comes back, not unit |
| no second one | S3 over the outputs after the first |
| same value | equalsData on the value |
| inline datum n + 1 | fact 1 and 2. A whole number in the datum can only be inline |

The reference script of the output is not looked at, as in ours.ak. A reversed case (first output at our address wrong, second right)
fails at the first, and the reference refuses it because there are two.

**Other purposes.** info's first field must equal an input's reference, a record of 32 bytes and an index. Mint: a policy, bytes.
Withdrawal: a credential, one field. Certificate and proposal: an index, a number. Vote: a voter, one field. None can be equal, so S1
finds nothing and the result is a function, not unit.

**Odd shapes.** `attack.py`: 117 hand-built transactions (n from -2^200 to 2^200, every kind of datum, staking parts, reference scripts,
native script inputs, both orders, tokens, 400 inputs with 250 outputs, every other purpose), no difference from the organiser's
contract for R0 or W01, 37 allowed. `budget.py`: 200 outputs take 0.55M mem and 0.38G cpu, 400 take 1.08M
and 0.76G, wherever ours stands. The long one takes 1.74M mem and 1.2G cpu, far under the limit.

## The other session's designs
`attack.py` on ct3, q5, l12, cw5, counter11, k1 and counter-k: no difference from the organiser's contract on any of the 117.
ct3 8,287; k1, counter11, counter-k 8,244; l12 8,113; q5 8,112 (R0 with info opened another way); cw5 8,046.

## For a machine search
W01, W11, X1, W00 first, then cw5, R0, T1, S_sa, S_numin, Q00, S_vb, N00h. R0 loses a byte (44) with 4 bits less; I found no such 4 bits by hand.
