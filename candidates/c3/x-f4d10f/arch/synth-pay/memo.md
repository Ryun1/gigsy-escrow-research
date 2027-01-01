# synth-pay: shop and swap from nothing (f4d10f, 30 December 2026)

**Nothing cheaper for either.** From nothing, the search finds programs at the known best prices, and nothing below them in the class described here.

| Contract | Best known | Cheapest the search finds | Next one with the plain opener (cheapest for its size) |
|---|---|---|---|
| shop | 5,934.71 (moves.sh: 5,934.68) | 5,934.68, 789 bits | 5,977.77 |
| swap | 6,229.18 | 6,229.18, 847 bits | none under 6,275 |

Predicted and measured price agree to 0.01. I ran no any.sh or keep.sh, as nothing beat the best.

## Programs (`found/`), all 0 wrong of 10,002 with --check
| File | Bits | Price | |
|---|---|---|---|
| shop-5935 | 789 | 5,934.68 | the best one's layout, with the one-redeemer pick on the price's list and not on the output's value. A bit more, from the alignment of the empty strings |
| swap-6230 | 847 | 6,229.18 | the same layout, with the pick on the token name |
| shop-counter-loop-6010 | 792 | 6,009.84 | cheapest with the counter's loop. stack/shop-z1 is the same thing one byte better aligned, 5,965.84 |
| swap-counter-loop-6294 | 849 | 6,293.95 | the same price and bits as stack/swap-z1 |

**Why the first two are exact.** Same tests as the best, on the same values. With a second redeemer the pick gives the tail of its list, and that goes straight into unIData (shop) or unBData (swap), which fail on a list. The pick sits after the address test; if no output has the address, the list runs out and the program fails anyway. The way to the datum is the best one's.

## Your three requests
- **The loop inside the argument** was open to the search (a whole loop may run while a value waits). It isn't in any program at or under the best: both the address and what follows it are needed inside the loop, so nothing is left to wait.
- **The counter's loop** is dearer: 31 on the shop at the same alignment, 65 on the swap. 2 bits more, 3 more steps on a hit.
- **The one-redeemer check**: a pick wherever a head is taken from two values, and the plain test anywhere. The pick wins in all four.

## What's new in the model (`loopdp/`, made by `build.py` from ../synth/loopdp)
- Costs are sums over the two scored transactions. The shop's second one has a miss, at whichever test on an output comes first. What a round does up to there runs 3 times in all; the rest twice. The swap has no miss.
- The two tests on an output are one bool, `(case T1 false T2)`. They may only lead to a miss, never to a failure, or a wrong output before the right one would refuse a good transaction.
- An empty string starts on a whole byte. The search assumes the best alignment, so "nothing" holds for every order of the terms.

## Class
Any order of openings and tests, any naming, records opened as often as wanted, values waiting through anything. Up to 6 names at once (7 in one control run each).

**Searched, nothing under 5,934.6 or 6,229.1**
| Helpers | shop | swap |
|---|---|---|
| none | yes | yes |
| one opener, chain to 3, through several records too | yes | yes |
| one value helper, chain to 2 | yes | yes |
| value helper and opener, to 2 each | yes | yes |
| value helper to 3 and opener to 2 | yes | **not run** |
| two value helpers | 3 of 6 parts | not run |
| the counter's loop: none, one opener to 3, value helper and opener to 2 each | yes | yes |

`not-run.txt` has the sets I dropped when the machine was needed.

**Left out**
- Two miss branches in place of one bool: 17 bits more for at most two steps, by count.
- The loop form with itself first: never cheaper than itself last, by count.
- Other ways to read the amount (walking the value's map, valueContains, comparing whole values).
- Helpers with a number as parameter, that call each other, or that hold the miss (`*-m` in arch/stack tried that); an opener that hands itself on (`*-self` there).
- Building Data, arithmetic, loops that carry a value.
- As before: a search on accepting runs with lemmas, not a checked proof.

## A mistake in the bound, found and corrected
The bound for one record assumed every wanted field costs at least a name (73). An opener can swallow a field for less, so with openers or helpers through several records it could be too high and hide programs. **That also affected my first report on owner and time-lock.** Both tools are fixed.
- `control.sh` in both folders: all known programs found again.
- `audit.sh` compares the bound at every step of every program found with what the program really still spends, with the bound loosened so it can't hide them: 0 too high in about 2,600 steps. It counts nothing for runs without a helper.
- The first report's sweep on the corrected bound: done for 30 of its 33 parts, plus the single runs with openers to 4 and the miss limit. All the same answers. **Not re-checked:** a value helper to 3 with an opener to 2, for owner (all) and time-lock (2 of 4 parts). Take those two entries of the first table as open.

## To get below
Shop needs 783 bits at the best alignment for at most 44 more to run; swap 839. With the plain opener the second-best shop is 43 dearer. So a gain has to come from the list of what's left out, not from moving parts.
