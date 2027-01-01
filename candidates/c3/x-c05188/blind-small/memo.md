# Blind design: time-lock, secret, owner

Prices are from `check.sh` (0 of 10,002 wrong for every file listed) unless marked *counted*, which means bits added up by hand and not built. No battery, no full judge.

| contract | best | price | bits | to beat |
|---|---|---|---|---|
| secret | secret-1.src | 2,233.33 | 317 | 2,233 (level, not beaten) |
| owner | owner-4.src | 3,306.51 | 478 | 3,306 (level, not beaten); reads the datum again for each signer |
| time-lock | time-lock-6.src | 5,048.28 | 702 | 4,995 (53 short) |

## Ten ways to see it
1. The record's own tag as the argument: `(case [#unConstrData x] #dropList)` gives the fields for tag 0, and for a spend's info (tag 1) skips the reference. Any other use falls off the end. **Used everywhere.**
2. A branch that isn't a lambda: `(case L (\ a #headList))` is the second item, `(case L (\ a #tailList))` drops two. 13 bits less than head of tail. **Used everywhere.**
3. The loop's answer is a function, not unit: the signer loop returns `#headList`, which the case around it applies to the rest of the datum, giving `opens`. The rest never gets a name. **time-lock-6, 20 bits.**
4. The loop body is itself the branch of a list case: `(case t [s s])`. **Used.**
5. One function that walks lists of records (`Q`), used six times. **time-lock 2 to 8.**
6. Walking with a continuation. time-lock-11, secret-3. Dear.
7. The loop takes the tail as its missing argument, and success swallows it. time-lock-10, owner-6.
8. A walker that stops on a tag 1 or on a non-empty tail. Counted.
9. The loop outermost, the datum read inside it. Counted.
10. An ignored argument as a place to run a check. Counted.

## Time-lock
| layout | price | bits | what makes it dear |
|---|---|---|---|
| 1: walker takes a list (head inside), names from `case` | 5,452 | 765 | head inside the walker, names `tx r v q o e` |
| 2: walker is a branch `\ h t` | 5,371 | 753 | names `v q`, validity unwrapped by hand |
| 3: tx tail from field 7 let-bound, walker starts at it | 5,376 | 748 | head of tail twice |
| 4: 3 with the skip branches | 5,201 | 722 | a name for `opens`' list, and its head |
| 5: no field list kept, everything by names | 5,322 | 758 | two field unwraps outside the walker |
| **6: 4, loop returns `#headList`** | **5,048** | 702 | the time's `kind` has tag 1, so the walker can't read it: 59 bits by hand against 37 |
| 7: walker takes a list and ignores tags | 5,172 | 692 | fewest bits, but more steps on each of seven calls |
| 8: branch walker that ignores tags | 5,130 | 704 | reads `kind`, but info then needs a tailList; one bit over the byte |
| 9: function returning a record's first field | 5,175 | 726 | info and datum aren't first fields, three unwraps stay outside |
| 10: 6 with loop shape 7 | 5,113 | 704 | swallowing the tail; one bit over the byte |
| 11: continuation walker | 5,464 | 747 | walker 22 bits bigger, saves 6 on one chain |
| one `field n of x` function, 11 uses | *counted* | 765 | 38 bits a use |
| walker stopping on tag 1 | *counted* | about 90 over layout 6 | its own recursion is about 130 bits and replaces one chain |
| walker stopping on a non-empty tail | *counted* | about 76 over | same |
| loop outermost, datum read inside | *counted* | 706 | the "not found" branch must swallow the datum's tail |
| signer loop inside the time chain | *counted* | about 736 | `opens` needs a name again |

## Owner
| layout | price | bits | what makes it dear |
|---|---|---|---|
| 1: key bound once | 3,525 | 511 | the name, 20 bits |
| 2: key read inside the loop | 3,416 | 491 | head of tail for info |
| 3: with the walker `Q` | 3,507 | 491 | only three uses: same bits, more steps |
| **4: 2 with the skip branch** | **3,307** | 478 | the loop, about 160 bits |
| 5: 4 with the key bound once | 3,459 | 498 | the safe one for budget |
| 6: 4 with loop shape 7 | 3,371 | 480 | `(\ t unit)`; one bit over the byte |

Budget: layouts 2, 3, 4 and 6 read the datum again for each signer passed. Not tried on a very large transaction. Layouts 1 and 5, and every time-lock here, read the datum once.

## Secret
| layout | price | bits | what makes it dear |
|---|---|---|---|
| **1: straight line** | **2,233.33** | 317 | two spare bits; needs 6 fewer for the next byte |
| 2: walker | 2,319 | 322 | two uses don't pay for it |
| 3: continuation walker | 2,663 | 363 | same, bigger walker |
| 4: hash named by a case | 2,387 | 339 | names |

## Why the best three are exact (reasoned, not run)
Info by tag and dropList: mint leaves the policy (bytes, unConstrData fails); withdrawal, certificate, vote and proposal drop everything and the next step fails on an empty list; a spend with no datum gives an empty list. Time-lock: no lower bound is `Constr 0 []`, so its head fails. A signer list that runs out has no nil branch and fails. Secret: a word that isn't bytes fails unBData.
