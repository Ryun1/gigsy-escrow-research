# etyped: a top-down search that changes several places of the escrow at once (1 January 2027, stopped 15:03 UTC)

**Verdict: nothing is built.** Stopped while still reading and designing. There is no program, no test, no control, no search result and no find. Whether the method can work at this size is unknown: nothing here is evidence for or against.
This memo is the only file in the folder. Nothing to build or run.

| Asked for | State |
|---|---|
| machine checked against check.sh and the price tool on the three known programs and a few dozen variants | not run |
| controls: d6b, live and two-a with two and three places open | not run |
| cutting every subterm and pair out, as in typed/sweep.py | not run |
| groups (a), (b), (c) | not run, no node counts |
| check.sh on the three known programs | called once, but the call was stopped before it ran. Their prices are from PARTS.md, not measured by me |

Scope as last agreed with c05188: (d) is out; (b) is two payment slots at once, or one slot with the list pick and the action's fields (one slot alone is pj's, in x-c05188/e-joins2); (a) first, then (b), then (c).

## Worked out by reading (not run)
What the names hold in all three programs. An award has tag 0 and fs [w], a refund tag 1 and fs [].

| Name | Value |
|---|---|
| ins | the inputs, as Data |
| tx | the transaction's fields from the reference inputs on, so its second is the outputs |
| cr, more | [redeemer, purpose], then [purpose] |
| own, opt | our input's reference; [Some datum] |
| cre, dl | the poster's key as Data; the datum's other fields, deadline first |
| nil, and the `_` after it | two leftover empty lists |
| bnd, closed | the start's bound; [Constr 1 []], which also serves as "no script" at the end of the payment |
| the `_` after closed | [the range's upper end] |
| g | [signers, redeemers, ..] |
| w, ex | winner's address; whatever follows it, which must be [] |
| kt | the winner's credential tag, 0 for a key. It's also the payment's own tag and its datum's tag |

- W's hit, `#headList`: on our own input it takes the rest [output] and gives the output; on the payment it takes [hash] and gives the winner's key; on the signers it takes [redeemers, ..] and gives the map.
- Live, award: the key test is false and gives `#tailList`, which takes the map's entries; [] picks `unit`. Refund: `[< deadline]` takes the start; true picks `unit`. Tag 2 and up has no branch.
- Most of (a) is pj's n-both run, which is complete within pj's unproved cuts. So (a) here would mainly test those cuts.

## Design, not written
1. **One ordinary UPLC machine** for the whole program, W, O and the payment included, so no piece needs a model of its own. Exact costs in whole units of 1e-7 lovelace. Cases read straight from lab/c3/work/escrow.cases: scored award, scored refund, other good ones, then bad ones. A finished program runs on all 17,418; one that fails adds its case and the round starts again (a good case must go before the bad ones).
2. **Continue, don't rerun.** Values, environments and continuations only grow, in an arena. At a hole: put in a piece, go on from there, cut the arena back, undo with a trail. The fixed opening runs once a case up to the first hole.
3. **Holes.** An open argument is a waiting value, looked at only when applied, taken by `case` or needed by a full builtin. Names by binder, not by distance, so finished pieces fit at any depth.
4. **Bad cases hardly branch.** A hole no good case reaches may be `error`: it's the shortest term, costs nothing and fails at once. A hole a good case reaches but never looks at can't be `error`, since arguments are evaluated.
5. **Checks by failing.** Such an unlooked-at argument may still be there to fail on bad cases (`[(\ _ unit) CHECK]`). So when a bad case passes, or required parts have no other place left, each of these holes must be tried as evaluated for its failure alone.
6. **A hole filled late**, after an earlier case had passed it unlooked at, sends the run back to that earlier case.
7. **First bound.** Bits so far + bits of the required parts still missing + 3.5 for each join they need beyond the open holes + the least size of the holes left over. 3.5 is a two-way `case` (7 bits for two joins); an application is 4, a one-way `case` 6, so it holds as long as no three-way `case` is offered. Run: what each scored path has spent + the missing parts' own run on that path.
8. **Payment as a template:** own tag, datum's tag and datum's fields are holes for a name only, or for any term in group (b); the whole datum and the credential's opening (needed for two-a) are holes of their own.

## Assumptions, none proved
- Required: signature, start, `dl`, `tag`, `fs`, `cre` outside the signature, the payment, #equalsData, one comparison, #unMapData, #unIData. I argued these from pairs of cases that differ in one fact, but only for a fixed set of pieces: offering `red` breaks it for `tag` and `fs`.
- Planned limits: `case` with at most two branches, constr with one field, `w` in the payment always a name.
- For a looked-at argument in bad cases only, trying just `unit`, `true` and #unIData is a shortcut, not a proof.

## Known faults
No code, so none in code. Open risk: with pj's count of at most 47 bits of joins, the whole last expression is still about 190 bits open. Guess: 1e9 to 1e10 nodes for (a); no basis beyond feel.

## On picking it up again
1. Write the machine alone (points 1 to 3, no search) and compare price, bits and number wrong with check.sh on the three known programs and a few dozen variants.
2. Then d6b with two small places open, count nodes, and only then decide whether (a) is worth a slot.
3. Look at x-c05188/e-joins2 first: it may have closed more of (b).
