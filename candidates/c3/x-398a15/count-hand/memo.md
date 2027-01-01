# H10 and H11 on the counter, by hand (count-hand, session 398a15, 30 December 2026)

Best: `u0.src`, **7,720.39** before rounding, 975 bits (none usable left), 250 steps. The best before it, ramosn's `r7734.src`, is 7,733.43 at 974.
All prices are from `moves.sh --check`; every file in the tables is right on all 10,002 test transactions. `v.py` holds the layouts, `./c.sh NAME..` builds and prices them.

## u0: the whole test moves to the end of the third walk
```
J  = \k x. open record x, give k its first field and the rest
W  = [J (\key V _ k. loop)]          hit: (case V k), then the element's other fields r and the rest of the list t
end of the list: (case k (\w (case [= w (case V PICK)] error #headList)))       PICK = (case MAP (\_ #chooseList))
S  = (case r W)                       the search for our address; V = [our value, ..]
D  = [S (\_ _ S) OUTS]                the first hit starts S again with the output's own fields as its k
answer = (case [- first number in D, n] error unit)
```
1. A hit on the outputs does no work: `\_ _ S`, 20 bits instead of 100. S takes the output's fields as its new k and walks the rest.
2. Only the third walk can get through the end of the list, because only there k is a list. In the other two k is a function and `case` refuses it. So the end may hold any work that needs k, and it still sees key and V. The values are compared there.
3. Our value has to be taken out of V there, by a #headList. So the one-redeemer pick goes there: 16 bits over the #headList. The datum is then opened by a plain `case`, without J (7 bits more than J with the pick, 62 less run).

| ours.ak | u0 |
|---|---|
| `Some(count) = datum` | J opens it; None has no first field |
| one redeemer | a second one makes the pick V's tail, a list, and #equalsData refuses it |
| own input | info's first field is an input's first field, whole. No hit: the end opens K1, a function, and fails |
| an output at our address | none: the end opens `(\_ _ S)`, a function, and fails |
| no second one, right or not | the hit applies our value to a list, r: fails |
| same value | false is an error |
| inline datum, n + 1 | a hash is bytes, so #unIData fails; no datum has no field; the difference must be exactly 1 |

The output's reference script isn't read. Our own input's datum isn't read either (n comes from info), so a hash is fine there. Native-script inputs are only passed over.
Mint, withdrawal, certificate, vote, proposal: info's first field is a policy, a credential, an index or a voter, never an input's reference, so no hit.

Checks on u0: --check 0 of 10,002; `w3-0d26ba/attack.py` 117 and `attack2.py` 72, no difference; 400 inputs with 250 outputs take 1.73M mem and 1.20G cpu. Full check: passed, run by the orchestrator (kept as `counter/best-7721.src`). I stopped my own queued keep.sh, so it printed nothing.

## H10: right, and it wins
| File | Before rounding | Bits | What the third walk or the end gives | Why it won or lost |
|---|---|---|---|---|
| **u0**, u1 | **7,720.39** | 975 | the output's datum; values compared and redeemers counted at the end | above. u1 swaps #equalsData's arguments |
| u5 | 7,787.62 | 991 | u0, the loop takes k, so the third walk needs no new start | 16 bits for 3 steps |
| u4 | 7,800.17 | 973 | u0, W applied twice, S not named | 2 bits less, our output opened twice, about 11 steps |
| u2 | 7,811.77 | 995 | u0, the old datum opened without J | 20 bits more, 40 less run |
| u6 | 7,992.02 | 991 | u0, k before the record, one skip for both leftovers | S has to be rebuilt as a function of k |
| t1 | 7,751.63 | 965 | as u0, our value named by W, J and the pick open the datum | 10 bits less, 75 more run |
| u7, u8 | 7,914.70, 8,330.85 | 999, 1,061 | u0 with a second search that needs no name | see "The next byte" |
| t0 (= t0b) | 7,782.70 | 968 | as t1, our value by #headList at the end | one bit over the byte |
| x1 to x4 | 7,774.86 | 969 | the new datum, its number as Data, the number, the difference | all the same bits and steps: work moves in or out of the third walk for free |
| e1 | 7,860.40 | 981 | the end gives #unIData, which the hit needs; the loop is handed to the hit | naming the rest of the list costs 20 bits, sharing `[z z]` 20 more |
| k1, k2 | 7,817.94 | 976 | the datum list, opened by J with a continuation; pick on the final unit | J is about 9 steps dearer than a plain `case` |
| k3 | 7,811.02 | 979 | the same, pick on the leftovers | 3 bits more |
| k4 | 7,824.82 | 973 | the redeemers' tail walked by the output search | 3 bits less than k1, one more walk |
| g2, g3 | 7,904.40 | 989 | the output's fields as a value, W hands over our value and the loop | W's callers get longer |
| g1 | 8,197.67 | 981 | the inputs too | walks the inputs after ours: about 335 |

## H11: loses
| File | Before rounding | Bits | What | Why |
|---|---|---|---|---|
| h5 | 7,823.78 | 992 | b976 with k as a loop argument, one start for walks two and three | 16 bits for about 3 steps |
| h3, h4 | 7,969.17, 7,974.09 | 993, 1,012 | the hit is handed the loop and gives it a new k, so S has no name | 24 to 36 bits more |
| s1 | 8,109.67 | 961 | the hit's answer becomes the loop's state and the walk always goes on | fewest bits of all, but it walks the inputs after ours: about 335 |
| s2 | 8,285.67 | 997 | s1 with two branches | |
| h1 | 8,515.48 | 1,084 | one body, the number of fields left tells input from output | `(case r (\x xs (case xs OUT IN)))` is 45 bits, W its own fixed point about 40, the old number has to travel in k |
| h2 | 8,844.26 | 1,136 | one loop carrying key, fields and state | a miss puts four arguments back |

Telling the phases apart by field count is the dear part: two handlers and one search cost less than one body with a test.

## Counted by hand, against u0 (975)
| Idea | Bits | Why |
|---|---|---|
| ramosn's hit, which opens r too, with u0's end | not possible | the third walk needs r whole as its k; a hit that opens r has to be undone |
| the hit gives k only its value, `[k [#headList V]]` | +9 | 17 in the loop, one `\ _` less in each handler |
| the hit gives k all of V, `[k V]` | +16 | 6 less, but the input handler has to open V and the option |
| k as the hit alone, so S is its own handler (`[S S OUTS]`) | about +70 | the old number then has to be fetched from info, which must be opened apart from W |
| S with two unused arguments, so the hit can call it bare | +29 | saves the `\ _ _`, but the first call needs two dummies and W can't use up the leftover [] |
| pick where W takes our value | +10 | W runs twice, and the info has no value there |
| one opener for both datums | +12 to +21 | |
| the third walk returns the whole tail (t7756's way), values at the end | +27 | the end has to name or rebuild the tail |

## The next byte from u0 (967 bits with 43 to spend, or 0.39 less run at 975): not found
Naming and restarting the second search is `[(\ S [S (\ _ _ S)]) (case r W)]`, 74 bits. Without a name the floor is `[(case r W) K]`, 34 and K.

| Idea | Bits against u0 | Built? | Why |
|---|---|---|---|
| One-state idea for the outputs alone: the hit hands over the loop, first k = `(\ _ _ I)`, so `[z z] r t` runs by itself | +24 | u7: 999 bits, 7,914.70 | the restart does come free (S let -40 with K at 24), but the loop then has to carry k: +36 in miss and hit, +4 in the input handler, +4 the `I` |
| The search skips our value and its tail itself, so it is its own first k: `[S x y S OUTS]` | +86 | u8: 1,061 bits, 8,330.85 | the leftover [] of `(case r W)` can't fill one of the skips, because the hit needs S with none filled. Both starts need two dummies, and our records a #headList |
| W applied twice, no name | -2 | u4: 973 bits, 7,800.17 | our output opened twice |
| k under the list instead of round the loop, so a miss carries nothing | about +60 | no | the hit must take r, t and the old k off and put t and r back in the other order |
| `(\ z [z z])` itself as the starter (then the hit must be plain `k r t`) | +56 | no | saves 66 in loop and handler, but the old number has to be reached apart from W. The cheapest whole layout that way (address and V opened by the caller) counts 1,031 |
| s1's state with an early way out for the inputs | +24 | the same as u7 | leaving early means the handler decides about t, so it has to get the loop |

s1 itself (961 bits) stays 335 too dear: both scored transactions have an input after ours, and passing over one costs a J, an #equalsData and a restart.
Still 0.39: same-size swaps known to me (#tailList for #headList 0.107, one place less in #dropList 0.141) have no place left in u0; a `case` for a #headList saves 0.92 for 7 bits.

## Does it carry over? (counts only, nothing built)
The trick pays where a search must reach the end of its list to prove "no other". Then the end is run exactly once, on the good path, with the key record and k both in scope.

**Escrow (best-10289): no.** Its three searches (signer, input, output) only ask "is it there". None is allowed to reach the end, so `W`'s loop has no end branch at all, `(case t [s s])`, and an empty list fails for free.
| Part | Bits |
|---|---|
| an end branch, at the start and at the miss | +26 or more (or +2 to +6 with the named-list loop, and about 3 steps a walk) |
| k in the loop, and a hit that goes on with a new k instead of `#headList` | +28 or more |
| work saved: each check is already made once, in the hit or by `tag` | 0 |
| run | three rests of lists more; one input passed over is about 335 on the counter |
The place has 22 lovelace to spend for one bit. What could carry over is only "swap the pick for a #headList that is there anyway": the escrow's pick already closes over the time test and costs no #headList.

**Two-of-three (best-5087): no.** It already works at the end of the list: a key nobody signed goes on to the next key there, `(case v14 v15)`. Its hit returns the remaining keys, and "two" is that search run again.
| Part | Bits |
|---|---|
| saved: the second start `(case .. v9) v9` and `(\ v10 unit)` | -52 |
| k as a further argument of the search, passed on at a miss | +20 |
| the hit applies k to the remaining keys instead of returning them | +16 |
| first k, which restarts with a second k that gives unit | +68 |
Together about +52. Both hits may also leave early, so nothing is proved by an end.

**Shop and swap: no**, for the escrow's reason: one search, "at least one such output".

## What would have to change
- s1 (961) would win if the inputs after ours weren't walked. Letting the handler leave early costs 32 bits (h3).
- u0's next byte is at 967, 8 bits away. t1 has 965 with 2 to spare; it needs 31 less run to pass u0.

## Not checked
No machine search of mine: my moves.sh run on u0 never got a slot, and I stopped it. Tom's step for the context's list and the `case` on #dropList weren't tried on u0: 7 bits each and none are free.
