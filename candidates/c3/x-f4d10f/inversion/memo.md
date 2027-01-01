# Inverted control flow (session f4d10f, 30 December 2026)

Values wait as arguments and the code consumes them in order. It worked on all five contracts, most on the counter.
Prices are measured with `moves.sh --check`. "Full" means `any.sh` or `keep.sh` ran as well.

| Contract | Before | Now | File | Bits | Steps |
|---|---|---|---|---|---|
| counter | 10,497 | **8,244** | `ct6.src` (`ct3.src`, 8,287: full, exit 0) | 1,503 to 1,042 | 207 to 270 |
| shop | 6,601 | **6,033** | `sh8.src` | 927 to 807 | 152 to 159 |
| swap | 6,822 | **6,321** | `sw9.src` (`sw7.src`: 6,364) | 974 to 862 | 144 to 158 |
| two-of-three | 5,446 | **5,160** | `tt11.src` | 758 to 680 | 114 to 128 |
| time-lock | 5,168 | **4,996** | `tl9.src` | 726 to 699 | 126 to 119 |

## Rules
1. **A hit hands back a builtin, and the list it needs is already waiting.** Time-lock: open the datum with a one-binder branch, so the rest of the datum waits under the whole signer search. A hit is `#headList` and the search returns the deadline. 20 bits. Shop and swap: the transaction's fields after the outputs wait, a hit is `[#dropList 6]`, and the search returns the redeemers map. 20 bits. It pays when the waiting list is used once, after the search; a list the loop needs on every round has to be named.
2. **Continuation-style opener**, `(\ k x (case (case [#unConstrData x] #dropList) k))`: 82 bits with its binding, 20 a call. It pays from about five records on, because `[open K]` is itself a function:
   - the program is `[open K]`, with no name for the context;
   - `[open [open K]]` opens the context and its transaction, with the redeemer and the purpose still waiting;
   - `[open [open [open K]]]` on the purpose reaches the datum's fields. It leaves one [] waiting for each record passed through (here two), 4 bits each to drop;
   - a loop body can be `[open K]`, so the element never gets a name (17 bits).
   With `#dropList` the tag is what's dropped, so a purpose that isn't a spend runs out of fields. Without it, `(\ _ fs (case fs k))` is 3 bits less and needed when field 0 of a tag-1 record is wanted (the counter's own reference).
3. **`(case rest act)` in place of `[act rest]`**: 2 bits more in the helper, and every action becomes the branch, with head and tail as its arguments. An action that opens the next record is just `[open K]`. 87 bits on the counter.
4. **A search that returns its own action when the list ends.** One loop then does three jobs, by what it's given: find the own input (an action), find the one output that comes back (an action), prove there's no second (`[#dropList 6]`). In the last, a hit applies it to an output's value and fails; the end of the list returns it, and the waiting transaction fields go into it.
5. **`case` on a difference**: `(case [#subtractInteger new old] error THEN)` goes on only for exactly 1. No `#addInteger`, no `#constrData`. The new datum's tag needs no check: no datum has no field, and a hash isn't a number.
6. **A search that returns the rest of the list** can be run twice: `(case (case SIGNERS [s s]) [s s])` is "two of them", without a counter or a continuation (16 bits less than passing one).
7. **Loop as the branch of `case`, tail named once**: `(\ s x r (case TEST (case r [s s]) HIT))`. With the loop last, `(\ x r s .. [(case r s) s])`, the bits are the same, and when the body starts with `[open K]` it needs no lambda and is evaluated once: 1.5 steps on the shop, nothing on the swap.
8. **Skip one field with `#tailList`**: `(case [#tailList t] (\ x ..))` is 7 bits less than two nested cases and 12 less than `[#dropList 1 t]`, whose number alone costs 18. The search found it in `ct3`; I then used it in the shop and the swap.

## Overtaken while I wrote (19:10 UTC)
Session 0d26ba went further on three of them: counter 7,937, shop 5,990, two-of-three 5,116; it also has a swap at 6,321, the price of `sw9`. Two of its moves belong in the rules:
9. **Opener built into the search**: `W = [J (\ key V k LOOP)]` takes a record, uses its first field as the key and spreads the next two into the action with `(case r (case V k))`. The purpose and our own output go straight in.
10. `(case [#tailList ri] [open K])` in place of `[open K (case ri (\ _ #headList))]`: 4 bits less, one more [] to drop, so level alone; it wins when a check can stand in front, `(case (case CHECK error [#tailList ri]) ..)`.

I put rule 1 into the 7,937 counter (`ct7.src`): 7,937 again, 995 bits either way; the next byte starts at 991. The shop's new layout moved to the swap (`sw11`, `sw12`): 6,321, 862 bits as `sw9`; the next byte starts at 855.
Searches (`moves.sh`, 100 to 180 s each, on a machine under heavy load, so they saw less than usual): nothing under `tt11`, `tl9`, `ct6`, `ct7` or `sw9`; the shop to 6,033 with 806 bits. They found rule 8.

## What lost
| File | Price | Why |
|---|---|---|
| `tl5` time-lock, context opened twice in place of naming its parts | 5,049 | 4 bits less, 6 steps more |
| `tl7`, `tl8` time-lock with the opener | 5,444; 5,335 | the deadline chain gives the opener nothing; `g` (second of a list, or first field of a record) already does the datum and the time |
| `tt3` two-of-three, three keys tested in line | 5,386 | 61 bits more, 24 steps fewer than `tt2` |
| `tt8` two-of-three with the opener | 5,308 | 16 bits less, 27 steps more |
| `tt9` as `tt8`, ending in a `case` on the list | 5,389 | the two-way ending costs 17 bits |
| `sh1` first ADA out of the map by hand | 6,420 | `#lookupCoin $ $` (`sh2`) is 13 bits and 6 steps less |
| `sh6` shop with the opener that keeps the tag | 6,213 | the purpose has to be opened by hand, 25 bits |
| `sw6` swap, loop on a named list | 6,385 | 2 bits less than `sw5`, 3 steps more; naming the tail (`sw7`) beats both |
| `sh9`, `sh10` shop with rule 8, the second with the comparison turned round | 6,034; 6,034 | 806 and 804 bits, and the next byte starts at 799 |
| `ct1` counter, `[act rest]` | 8,819 | see rule 3 |
| `ct2` counter, helper that reads a number | 8,314 | `ct3` uses the opener: 8 bits less, 7 steps more |

## Where the bits went (counter, before and after)
binders 148 to 136, mentions 552 to 444, applications 204 to 148, cases 144 to 83, builtins and forces 352 to 174, constants 67 to 28. Most of the gain is builtins: one opener and one loop took the place of sixteen. Fewer names was the smaller part.

## Why they're exact
- **Counter.** One redeemer: the map's tail must be []. A mint, withdrawal, vote, certificate or proposal has a policy, credential, voter or index where the own reference is; none equals an input's reference, so the search ends and returns its action, which then gets the transaction's fields, tries to open a list as a record and fails. A first search of the outputs that finds nothing returns an action that still waits for more, and `#headList` of that fails. The hit compares the whole value, then the new datum minus the old must be 1; a second output at the address fails (rule 4).
- **Shop, swap.** Only tag 1 with two fields leaves the datum after `#dropList`. A mint leaves its policy, which isn't a record; the others leave nothing. No matching output: `case` on [] with one branch fails. One redeemer as above.
- **Two-of-three.** The purpose as for the shop. Signers are sorted without repeats in the ledger, and the second search starts after the first hit, so two hits are two people.
- **Time-lock.** A mint has no second field. A certificate's first field is a credential with one field, so there's no deadline to read. A proposal starts with a number, and opening it fails. A vote or withdrawal has one field.
- Long lists cost a few steps a cell; no loop is nested except the three keys.

## The escrow: no gain
The best (10,301) already works this way: it's where rule 1 and the opener come from. All three of its searches end in `#headList` or feed it, and one `#chooseList` eats the leftover fields, the redeemers and the time bound as they wait.
| Try | Price | Why |
|---|---|---|
| `e1` loop last (rule 7) | 10,301 | same bits, same steps: the loop body starts by naming the cell, so there's nothing to evaluate once |
| `e2` search by equality alone, inputs with their own loop | 10,662 | 70 bits more, 5 steps fewer |
| `UNSAFE-e3` opener that drops by tag | 10,623 | 49 bits more, 10 steps fewer. Datum chain 26 bits shorter, but the own reference and the time bound sit in tag-1 records and have to be opened by hand (about 36 each). It also refuses 3 good test transactions; not looked into, as it's dearer |
Not written, counted only:
- *One loop returning its action* (rule 4): the search for the payment must go on after an address that fits with a wrong value, and signers aren't records, so the counter's loop can't serve all three.
- *Handing back `[#dropList 6]`*: the redeemers already stand right after the signers, and `#headList` (15 bits) picks them up. `[#dropList 6]` is 33.
- *`case` on a difference* (rule 5): only equality by one gains from it. The deadline is an inequality, and its false branch already returns the tag.
- *Own reference from the redeemers map's key*: safe in an award only, where there's one entry; 46 bits against 26 saved by the opener that drops.
Searches that pick up a waiting list work the same for each signer as the best does, so batches of refunds aren't affected.

### Award and refund as separate functions (fourth skeleton)
All three have 0 wrong of 14,046 on `--check`; no `verify.sh`, since they're far too dear. The best is 1,471 bits and 250 steps.
| File | Price | Bits, steps | What's shared |
|---|---|---|---|
| `g1` | 12,429 | 1,867, 241 | only the opener and the search; each path opens the transaction and the datum and finds the signer |
| `g2` | 11,440 | 1,695, 238 | the transaction and the datum too |
| `g3` | 10,980 | 1,605, 241.5 | the signer search too; only the refund opens the time range |
Splitting saves 9 to 12 steps on average (60 to 85) and costs 134 to 396 bits (740 to 2,180). Each thing moved back into the shared part makes it cheaper, and that road ends at the present best. What `g3` still pays over it: [None] built by hand because the award no longer opens the range (68 bits), and two endings in place of one `#chooseList` and one last `case`.

The other three skeletons went to session 0d26ba before I measured any. One was counted: the payment worked out first, then handed the redeemers map as a `case` branch, comes to about 26 bits more than the best for next to no steps saved, so roughly 10,440.
