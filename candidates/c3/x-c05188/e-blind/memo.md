# Blind escrow designs (x-c05188/e-blind)

Best: `L6.src`, 10,749.36, 1,548 bits, 0 of 14,046 quick cases wrong. That is 576 above the price to beat (10,173).
Nothing here is under it. Only `check.sh` was run, not the full judge.

## Ten ways to see it
1. The program is a waiting function: `[H [H K]]`, no `\ctx`. Used.
2. Award and refund both answer with "something true": an empty list, or the redeemer's own tag 1. One `case X error unit` reads both. Used.
3. A finished search is still a function, and takes the list tail that the `case` or opener was about to pass. That tail is then what must be empty. Used.
4. The output search sits inside the input search's predicate, so the locked value needs no name. Used.
5. The lower bound's `closed` is always True = Constr 1 [] = None, so the tail of the lower bound's fields is the `[None]` that ends the expected output. Used.
6. Integers proved by building: redeemer tag as the output's tag, owner tag as NoDatum's tag. Used.
7. Outputs searched first, and the redeemer rebuilt from the address found. Counted.
8. One search with a state: a hit returns `constr 1 nextPredicate nextList`. Counted.
9. A right fold in place of a search. Counted.
10. The redeemer tag as a dropList count, so the wrong tag picks a wrong kind. Counted.

## Measured
| file | price | bits | award / refund run cost | what makes it dear |
|---|---|---|---|---|
| L1 | 11,454.13 | 1,702 | 2,537 / 1,451 | search passes itself around at each use; constant for [NoDatum, None]; each emptiness test is its own case |
| L2 | 11,255.54 | 1,625 | 2,890 / 1,493 | search ties its own knot; [None] from the range. Award now opens the range |
| L3 | 11,116.62 | 1,604 | 2,890 / 1,479 | both branches give nil, true or 1 to one case; signatures last |
| L4 | 11,024.70 | 1,587 | 2,882 / 1,479 | search takes what to return on a hit |
| L5 | 10,830.98 | 1,554 | 2,840 / 1,486 | what to return comes last, so list tails flow in by themselves |
| L6 | 10,749.36 | 1,548 | 2,785 / 1,465 | search keeps its list as Data |
| V-const | 10,899.03 | 1,593 | 2,557 / 1,465 | L6 with a constant list, range opened by the refund only |
| V-sndpair | 10,858.12 | 1,545 | 2,906 / 1,562 | L6 with the opener through sndPair: 3 bits fewer, dearer to run |

L1 to L6 are steps along one line, not six independent designs. The different designs are the counted ones below.

## Counted by hand only, never built (bits against the layout of the time)
- Opener that takes a list and passes field lists: about +165. Values then need headList, and inputs need a second opener.
- Outputs first, redeemer rebuilt from the address found: about +150, and one more equalsData.
- Search with a state: about +100. The last hit needs its own branch, and the tails are no longer checked for free.
- Right fold: about +90. Every predicate has to carry the rest.
- Opener that also passes the tag, last: about +14, and dearer to run. Gives hash and both tags in one nest, but every other opening pays a lambda.
- Opener for "second field, opened": +16 to +22. Only two or three places use it.
- Redeemer tag as a dropList count for the deadline: about +17, and the datum's list needs a name.

## Where L6's bits are
version 24, opener 87, search 207, context to datum 182, range + signatures 182, final case 21, redeemer 60, owner 133,
input search 163, one redeemer 37, output search 85, expected output 217, refund 150.

## Why L6 should be exact (reasoned, plus the quick check)
- Redeemer tail: returned by the input search, must be empty. Redeemers map tail: returned by the output search; if not empty the input search goes on, and fails because our reference is there once.
- Redeemer tag: 0 in an award, or the expected output has a tag no output has. In a refund the tag itself is the answer: 0 is an error, 2 or more has no branch.
- Owner tag 1 makes the datum Constr 1 [], which no output holds.
- Ledger rule used: the lower bound is always closed.
- Mint, withdrawal, vote: info has one field, so the second is missing. Certificate: the "poster" would be our own script hash, which can't be in the signers. Proposal: its first field is a number.

## Wrong on purpose
- `UNSAFE-L5.src` (6 wrong; `L5-first.txt` is the same program): NoDatum was built from the owner tag and the redeemer's tail together, so Constr 0 [script winner, hash] matched an output with a datum hash. Closed at no cost in L5.
- `UNSAFE-unit-two-branches.src` (589 refused): a case on unit takes only one branch.

Helpers: `pr.sh` (brackets, price), `bad.py` (shows wrong cases), `cost.py` (run cost of award and refund), `bal.py`.
