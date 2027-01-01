# Blind design memo: secret, owner, time-lock

I read only what BLIND.md allows. I listed `x-f4d10f/` once and saw file and folder names, no contents. All sources come from `gen.py` in this folder, except `secret-1..4`, `owner-1..5` and `time-lock-1..2`, which were typed by hand.
"Price" is what `moves.sh --check` prints. Every layout below had 0 wrong answers of 10,002.

## secret (up to 360 bits cost the same, so only run cost counts)
| File | Bits | Price by true size | Run cost | Note |
|---|---|---|---|---|
| secret-1-lambdas | 381 | 2653.5 | - | every pair and list opened with `(\ z f ..)`; too many variables |
| secret-2-tagdrop | 347 | 2454.3 | - | `case (unConstrData x) dropList`: the tag is the number of fields to skip |
| secret-4-shared | 333 | 2406.1 | - | shares the head/open/drop step; two uses don't pay for the binding |
| secret-3-lamhead | 317 | 2233.3 | 385.3 | `case pair (\ z headList)` where the tag is no help; the smallest |
| secret-5-onecase | 324 | 2276.4 | 384.4 | one `headList` replaced by a `case` that names the head |
| secret-6-twocase | 331 | 2319.5 | 383.5 | two replaced; cheapest to run, so best under the 47 byte minimum |
| secret-7-inner | 331 | 2319.5 | 383.5 | same cost, other nesting |

With 47 bytes charged, secret-6 is 47 x 44 + 383.5 = about 2451.5 (my sum, not a tool's output), 1.8 under secret-3.

## owner
| File | Bits | Price | Note |
|---|---|---|---|
| owner-5-nolet | 553 | 3842.7 | opens the context twice |
| owner-4-bytes | 521 | 3548.0 | compares bytes; two extra unBData |
| owner-3-bound | 511 | 3524.9 | datum bound outside the loop; the scored signer is found first, so binding never pays |
| owner-2-classic | 509 | 3524.9 | usual `s s t` recursion |
| owner-7-Q | 487 | 3506.3 | shared "open the first element" helper; too few uses |
| owner-1-caseself | 491 | 3416.1 | `case t (s s)`: the loop is itself the list's case branch |
| owner-8-caseQ | 478 | 3397.2 | helper as a case branch; same bits as owner-6, more steps |
| **owner-6-casehead** | 478 | **3306.5** | owner-1 plus `case r (\ red headList)` for the second element (25 bits, was 38) |

The next byte needs 7 bits fewer (471). I didn't find them.

## time-lock
| File | Bits | Price | Note |
|---|---|---|---|
| time-lock-8-KJctx | 767 | 5598.7 | two helpers, partly inlined |
| time-lock-6-KJi | 752 | 5532.2 | two helpers |
| time-lock-5-KJ | 747 | 5531.5 | two helpers; the nested calls cost more steps than the bits save |
| time-lock-2-inline | 797 | 5457.1 | no helper |
| time-lock-10-Qtx | 745 | 5413.8 | list helper, but tx and the rest named separately |
| time-lock-7-J | 752 | 5386.8 | helper "first field after the tag's drop" |
| time-lock-1-shared | 765 | 5384.9 | helper "first field" |
| time-lock-9-Q | 725 | 5331.2 | helper takes a list, opens its first element, returns a list |
| time-lock-4-ctxtwice | 746 | 5327.4 | opens the context twice, through the helper |
| time-lock-3-casehead | 752 | 5319.4 | time-lock-1 plus the second-element trick |
| **time-lock-11-caseQ** | 722 | **5201.0** | the helper is a case branch, `Q = \ h t. case (unConstrData h) dropList`, used as `case list Q` |

`case list Q` gives Q its two arguments with no apply steps and no headList, so sharing costs no more than inlining. Six uses: info, option, datum, tx, range, lower bound. The next byte needs 3 bits fewer (719). I didn't find them.

## Why they are exact
- **Purpose.** owner and time-lock drop as many scriptInfo fields as its tag. Spending (1) leaves the datum option. Minting (0) leaves a bytestring policy, which unConstrData refuses. Rewarding (2), voting (4), certifying (3) and proposing (5) have at most that many fields, so nothing is left and headList or the one-branch case fails. secret-3 and secret-6 use the same drop.
- **No datum.** `None` has no fields, so the next head or case fails.
- **secret.** The word and the hash both go through unBData; the hashes must be equal, otherwise the branch is `error`. A redeemer that isn't bytes fails.
- **owner.** Each signatory is compared as Data with the datum. The end of the list has no branch, so it fails. The redeemer is never read.
- **time-lock.** An infinite lower bound has no field, so headList fails. `start < opens` gives true, which has no branch. The owner search is the same loop. Like the organiser's, it ignores whether the bound is inclusive.
- **Limit.** These rely on the described datum shape. The organiser's typed `expect` also refuses malformed datums (for example a wrong tag in `Later`); I didn't try to match that.
- owner-6 reads the datum again for each signatory, so a long list costs more to run. I didn't measure how long a list fits the budget.

## Checks, as they stand
| File | Quick check | Full check | keep.sh |
|---|---|---|---|
| secret-6-twocase | 0 wrong | any.sh exit 0, 2320 at its true 44 bytes | not kept: compares true size, "we have 2234" |
| secret-3-lamhead | 0 wrong | any.sh exit 0, 2234 | not submitted |
| owner-6-casehead | 0 wrong | any.sh exit 0, 3307 | exit 143, no output: something stopped it from outside. Not run again |
| time-lock-11-caseQ | 0 wrong | **never completed**: I stopped it when any.sh was banned | not kept, before the full check: "we have 4996" |
| time-lock-3-casehead | 0 wrong | any.sh exit 0, 5320 | not submitted |

keep.sh told me the best prices for secret and time-lock after my designs were finished. I haven't seen the programs.
keep.sh ignores the 47 byte minimum for secret, so it turns down the file that is cheaper under that rule.
