# floor: the cheapest possible `secret` (Q130, session f4d10f, 30 December 2026)

**With 47 bytes paid whatever we do, the least a program can cost to run is 383.50, so 2,452. `run-floor-47.src` gets there; the old best (padded) is 2,454.** Under the ordinary price (44 a byte) 2,234 is the floor for programs without a shared function.

`run-floor-47.src`, 353 bits, 47 bytes, 4,833 mem, 1,451,218 cpu, 45 steps and the start:

    (\ c (case (case [#unConstrData c] (\ t #tailList)) (\ red r (case r (\ info n (case (case [#unConstrData info] #dropList) (\ some m
      (case [#equalsByteString [#sha2_256 [#unBData red]] [#unBData (case [#unConstrData some] (\ t #headList))]] [error 0] unit))))))))

`run-floor.src` is the same without padding (331 bits). `[error 0]` is the padding: `error` stops before the 0 is looked at.

**Checked:** price from our engine (2,452, against 2,454 for `readable/pad5`), 0 wrong of 10,002 quick cases for both files, 9,006 other uses all refused (unpadded file). keep.sh's quick look passes and then turns it away on the old price. **Not checked: any.sh never finished**; I stopped it when the machine was overloaded. Run `lab/c3/any.sh secret candidates/c3/x-f4d10f/floor/run-floor-47.src` before using it. The hex also needs the double wrapping `pad5.w.md` has, to reach 100 characters.

**Why it's exact.** It is best-2234 with two `[#headList l]` written as `(case l (\ x _ ..))`; both fail on an empty list and give the first element otherwise. So the reasons for best-2234 stand: `#dropList` by the purpose's tag leaves something only for a mint (its policy, bytes, so unConstrData fails) and a spend (the option); None has no field to take; an odd redeemer fails in unBData. No list from the transaction is read.

## 1. What can't be avoided
| | steps | builtins | lovelace |
|---|---|---|---|
| start, applying the program, `\ c` | 3 | 5.8 | 26.6 |
| `case` on the test, unit | 2 | | 13.8 |
| equalsByteString | 3 | 2.2 | 22.9 |
| sha2_256, unBData, the name `red` | 5 | 22.2 + 3.3 | 60.1 |
| unBData on the datum | 2 | 3.3 | 17.1 |
| unConstrData three times, the name `c` | 7 | 10.9 | 59.3 |
| context to its last two fields: `case`, `\ _`, tailList | 4 | 7.7 | 35.4 |
| name the redeemer and the rest | 3 | | 20.8 |
| purpose out of its list | 5 | | 34.6 |
| purpose's fields to the option: `case`, dropList, then `case`, two names, a mention | 7 | 8.8 | 57.3 |
| option to datum: `case`, `\ _`, headList | 4 | 7.8 | 35.5 |
| | 45 | 72.0 | 383.5 |

The first six rows (22 steps) are needed by any program: the hash has to be made and compared, both sides start inside Data, and the datum is three records deep. The other rows are the cheapest found by the search below, not separate lower bounds. Best-2234 differs only in using headList for the two one-element lists: one step fewer each but 7.84 more in the builtin, so 0.92 dearer. The third headList can't change: `case l (\ d _ ..)` there needs the fields named first.

## 2. Strange shapes
| Idea | Result |
|---|---|
| compare as Data | equalsData runs about 78 dearer than equalsByteString; everything it could skip (option to datum) is 54 |
| `case` for a head | 7 bits more, 0.92 less to run. Loses at 5.5 a bit, wins when size is free |
| one branch (`<` false when equal) | the ending saves 5 bits, but one `<` rules out one side only (wrong), and two cost far more |
| redeemer last, one name for two jobs, tags as numbers | all inside the search; none is cheaper |
| spare bits | 2,234 has 2 usable, not 3: one bit of padding is compulsory. A byte needs 311 bits |

## 3. The search (`dp/`, Rust)
Not a plain enumerator of terms. On the accepting run of a program where nothing is evaluated twice, price is a sum over nodes, so two terms with the same value and the same names in scope are interchangeable. `floor` therefore searches (names in scope, value) pairs, with the redeemer, datum and hash as symbols, and keeps only the cheapest (bits, run) pairs. Bindings and tests sit on a spine explored with Dijkstra; expressions between them are closed under all builtins. The normal form is: a binding or a test inside an argument can move out to the spine with the same nodes. A result counts only if the test ruled out both "less" and "greater".

The bound for what's left counts the builtins above that no value in hand makes unnecessary.

| Run | Result |
|---|---|
| planting, warm-up, told nothing: `warm-up --beat 2030 --cap 99 --tag` | **2,014.6** (279 bits), below best-2211. 0 wrong of 10,002 quick cases; any.sh not run. `warm-up-found.src` |
| secret, ordinary price, `--beat 2233.4 --cap 99` | finds best-2234 from nothing; nothing lower |
| same, `--cheaplet` (a let's application free, which covers binding many values at once with `constr`) | the same |
| secret, `--goal run --beat 383.6 --cap 99` | 383.50, nothing lower |
| same with `--cheaplet --tx` (the transaction can be opened, its fields opaque) | the same |
| same with `--build 1` (values made by mkCons, constrData, bData, iData, listData) | the same |
| control on the bound: `--beat 450`, 66 looser | the same |
| same with `--build 2`, through slot.sh, 252 s | finished: the same |
| ordinary price, `--build 2` | cut off at its limit: says nothing |

The 2,234 and 383.50 it prints match lab/c3's evaluator and lab/r2/engine.py.

## 4. What this proves, and what it doesn't
**Covers**, for the run cost: every program over the 23 builtins in the table at the top of `dp/src/main.rs`, any number of names, any order of opening, constructors two deep. Shared functions and recursion too, by an argument: copy each called body into the place of the call. That never adds a step, and only size grows, which the run-cost search doesn't limit. The cheapest has 331 bits, so the 360-bit limit doesn't bind.

**Doesn't cover:**
- Builtins outside the table. I ruled them out by hand: arrays need about 9 steps to reach a second field against 6; hashes as numbers, serialiseData, Values and signature checks each run dearer than the whole comparison; chooseList, ifThenElse and the like need more steps than `case`.
- What is inside the transaction. The redeemer is also in its redeemers map and the reference in its inputs, but reaching either costs more than the direct way (by hand, not searched).
- The step from "same value on the accepting run" to "correct": the search gives a lower bound, and exactness of the program found is argued and tested separately.
- At the ordinary price, programs with a shared function. Q121's count (two uses need a body over 56 bits, three over 36) looks right to me but is unchecked by machine: `slot.sh candidates/c3/x-f4d10f/floor/dp/run.sh 3000 secret --beat 2300 --cap 99 --fn --len 4`. For `secret` it no longer matters, since size is free.
- It's a computer search plus these lemmas, not a formally checked proof.

**Q121's paper floor:** its bit counts agree with the search, and its limit "records opened in order" can go. Its l7 and l8 are each half of the program above: each saved 0.9 and lost a byte. Together, with size free, they win 2.

## 5. For `owner` and `time-lock` (reasoning, nothing measured there)
**Carries over:** the opening as far as [redeemer, purpose] (25 bits, 4 steps, 7.7) and from the purpose to its option by `#dropList` (40 bits); option to datum by `(\ _ #headList)`; the ending at 21 bits; free bits are spare - 1; equalsData runs about 78 dearer than equalsByteString on a hash (not measured on key hashes here).
**Doesn't:** `case` for a head: at 5.5 a bit it loses 37.6 a time, unless its bits fall in padding already paid for, and then it wins 0.9. The floor itself: both loop over the signers, so a term is evaluated more than once and size counts, which is just where copying the body out isn't free. time-lock also shares an opener. A floor there needs `--fn` with the loop as the function.
