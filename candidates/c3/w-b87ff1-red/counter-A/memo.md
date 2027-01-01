# Attack on counter-A.src (30 December 2026)

No hole found that the ledger allows. Nothing ran on a node. sha256 of the hex text: a2178ffb5815fce5fa42971db18e95b2cdacd47a491bda816d50a098d7cf4c74 (122 bytes and a 2-byte CBOR head).
Judged from the program and `ours.hex` alone; nothing else in x-398a15 was read.

## Trace, afresh
`J k x`: opens x, k gets the first field and the rest; no fields fails; the tag isn't read.
`W x _ k l`: key = x's first field, V = the rest, then a search over l with k:
- miss: drops the row's rest R, goes on with the tail t. Nothing is left waiting.
- hit: `(case V k) R t`: k gets V's head, V's tail, R, t. Then k decides.
- end: `(case k (\ w ..))`: k has to be a non-empty list, else it fails. w is its head, and its tail waits for the answer: w equal to V's pick gives #headList of that tail, unequal is `error`.
- the pick: `(case REDEEMERS (\ _ #chooseList))` on V's head and tail. One redeemer: V's head. More: V's tail, a list, and #equalsData fails on it. None: `case []` fails. It's field 8 of T, so the transaction's redeemers.

`unit` appears once, branch 1 of `case (new - old)`. The only route:
1. Inputs, key = the info's first field, k = a function. No hit: `case` on a function fails. So the other purposes don't return anything at all: their first field (bytes, a one-field record, an integer) never equals a reference.
2. Hit: k opens the option (None fails) and takes exactly five: n, [], [], [our output], the other inputs. Neither inputs before (dropped) nor after (dropped) reach anything.
3. Outputs, key = our whole address, V = [our value, datum, script], k = `\ _ _ S`.
   - 0 matches: the end finds a function: fails.
   - 1: S goes on over the tail with k = R = the match's [value, datum, script]. The end compares that value with the head of V, OUR output's, and returns the match's datum.
   - 2 or more: the hit applies the list R to our value: fails, whatever either match holds. The organiser's refuses two as well.
4. The datum opened: NoDatum has no field; a hash is bytes, #unIData fails; inline must be an integer; the difference must be 1.

## Run
`attackA.py N SEED CASES`, then `scalus.mjs CASES`. New groups for this layout: "A:" (every match with its own value, datum and script; four equal matches; neighbours at our address before and after with their own values; datums and withdrawals beside 1 or 2 redeemers).
Totals in `out-e1.txt`, `out-e2.txt`, `scalus-*.txt`. The one difference is the known one: an info with tag 0 (a mint) and a spend's two fields, which the ledger can't make.

## Mutants
All caught. The control (another search with every check kept) isn't caught, as it should be, so the rewritten searches are sound.
Eight open for nothing right, so they're weak: the pick from datums, withdrawals or mint; only a different value opens; the value against either datum's place; our output from the next input; the datum from the script's place.

## Not covered
A node; full validity (ADA may not balance, some extra redeemers match no purpose); 2 of 11 certificate kinds and 5 of 7 governance actions, by argument only; later protocol versions.
