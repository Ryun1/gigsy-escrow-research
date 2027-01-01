# Escrow, new layouts and the two repairs (session f4d10f, 30 December 2026)

**Find: `m1.src`, 10,289 (1,471 bits), against 10,301.** It is x18/UNSAFE-d1 (10,188) with its hole closed for 17 bits. All of candidates/y11/verify.sh passes (exit 0). For the full check see the last section.
Prices are from `moves.sh escrow FILE --check`, 0 wrong of 14,046 unless it says otherwise.

## Not blind
Before I measured anything, I printed `planner/out-escrow.txt`, which holds the whole 10,301 program. So layouts 1 to 7 were designed knowing it. I opened best-10301.src itself after measuring five right layouts.

## m1: how the hole was closed
d1 lets one descent serve both paths: it opens the redeemer (award) or the time range (refund) three deep, and compares what it finds. An award's third opening loses the credential's tag, so a script could win.
m1 opens the range once for everybody and gives the refund the **lower bound** in place of the range. The descent is then one level shorter: two openings end at the start time itself on a refund, and at the winner's credential on an award. The award opens that by hand and has its tag, which goes into the payment's constructor, a slot that was filled by the redeemer's tag before. Cost: 20 bits for opening the range outside, 3 saved in the descent.
Naming the tag inside the old descent costs 36 bits or more, in each of four spellings I counted; x18/c3 (10,374) is one of them.

| Check | Enforced by |
|---|---|
| redeemer's tag 0 or 1 | two `case tag` with two branches |
| award: one field, one redeemer | `chooseList extra tail fields` gives [] only if both are empty; otherwise it gives the fields, which aren't empty |
| refund: no fields | the lower bound's rest is never empty, so chooseList gives the fields, and only [] passes the last case |
| winner is a key | its tag is the payment's constructor, and outputs have tag 0 |
| winner isn't the poster | one branch for false |
| exact value, no datum, no script | payment compared whole, the last two fields a constant |
| start after the deadline | integers; no start is a record without fields and fails |
| poster signs | before anything else, on both paths |
Other uses: mint, withdrawal and vote have one field, so there is no option to open. A certificate's credential has one field, so there's no deadline for a refund, and its index equals no input's reference for an award. A proposal's first field is a number, which can't be opened. A refund never walks the inputs.

## Layouts
| File | Price | Bits | Idea | Why it lost |
|---|---|---|---|---|
| l7 | 10,341 | 1,472 | our structure, winner named | 1 bit over |
| l4 | 10,440 | 1,493 | the tag decides, the fields wait | opening the waiting fields costs 22 bits |
| l1 | 10,672 | 1,543 | counter's walker for inputs, search by equality for the rest | a second loop costs 72 bits; the exception it replaces costs less |
| l5b, l5 | 10,932; 10,976 | 1,572; 1,581 | the rest of the award inside the own input's test, where the empty tail of the redeemers picks the hit | a hit is left idle and leftovers must be named |
| l2 | 11,189 | 1,598 | a hit gives the element back | the input's test loses 44 bits, but the redeemers and the winner's key no longer come for free |
| l3 | 12,235 | 1,790 | one first-field walker for inputs and outputs, signers by themselves | a payment that fits by address only must walk on, and the signers need their own loop |
| UNSAFE-l6 | 10,491 | 1,494 | the opener returns the tag when there are no fields | dearer, and the award's tag isn't proved (25 let out) |
| m1b | 10,545 | 1,511 | m1 with NoDatum built | two constants pad worse than one |
| m1c | 10,333 | 1,475 | m1, equalsData's arguments swapped | padding 7 bits in place of 3 |
| m1d | 10,397 | 1,483 | m1, `(\ _ #headList)` named | two uses don't pay |
`combo.py` sizes 128 combinations of known spellings (sizes only, no search): 1,471 is the least with the redeemers' tail waiting, 1,480 with the whole map waiting. Those 1,480s are 10,340 at best, one bit over a byte.

## o1-trap: not repaired
It has 5 bits of room, or 13 with 36 of steps. One more mention of a variable costs 12 bits plus the node that holds it, 16 as an argument, so a proof has to replace something. The three unknowns (redeemer's tag, credential's tag, leftover fields) have two places in the payment. Counted, not built: dispatch on the tag +19 to +22, `#chooseList` with a third value +2 and a slower refund (that is 10,301's own ending), dropping by the credential's tag +15 (a1). That the datum always has two fields makes `dl` a safe third value, but it has to be pushed (16 bits) just as `bnd` is.

## What carries over
- Two paths can share one descent if each starts at a record of its own depth. If one path needs a tag on the way, start the other path one level lower.
- m1 has 1 spare bit and needs 8 fewer for the next 44. Its constant has 3 bits of padding, 2 of which could go. It is a new starting point for a search; none was run.

## Full check
m1.src passed keep.sh's full check at 19:23 UTC and is saved as candidates/c3/escrow/best-10289.src. The other files here had only --check.

# Second round: under 10,223, or under m1 (same evening)

**No gain. m1 (10,289) stays the cheapest exact program here.** All prices by `moves.sh --check`, 0 wrong of 14,046 unless it says otherwise; none of the new files is under m1, so none went to verify.sh or keep.sh.

## The posted 10,223 isn't exact
Traced by hand and confirmed: `UNSAFE-ennyw.src` is wrong on 6 stored transactions, and verify.sh fails it on fast.sh, trap2, witness and hostile. It accepts `Constr 0 [script address, 32-byte hash]` when the output goes to that script with that datum hash. It's the hole of candidates/w16/UNSAFE-a4-ktslot.src.

## Built
T = redeemer's tag, K = credential's tag, F = leftover fields.
| File | Price | Bits | Idea | Result |
|---|---|---|---|---|
| m5 | 10,315 | 1,484 | T by dispatch, K outside, slot T F, map waiting for `#tailList` | r2-steps/a2 again; 5 bits over a byte |
| m4 | 10,318 | 1,487 | the same with the map's tail named and returned | ties quant-1-tom's |
| m5s | 10,336 | 1,483 | m5, `(\ _ #headList)` named, four uses | 1 bit for 3 steps |
| m2 | 10,363 | 1,469 | m1, with the payment's last two fields made by opening the lower bound again, not by a constant | 2 bits less, 75 lovelace of steps more |
| m3 | 10,509 | 1,499 | only the last opening shared: winner or start's bound, then the tag decides | w and the leftovers can't both stay in scope |
| m6 | 10,552 | 1,519 | T by dispatch, fields and tail waiting, both paths end in `#chooseList` | the refund needs its own opening |

## Counted, not built (bits against the organiser's 1,469 unless it says m1)
| Way | Cost |
|---|---|
| K by `(case [unConstrData c] #dropList)`, outside T, slot T F | +15, the least found. With the waiting map this is a1, 1,481, or 1,480 slower |
| `(case K T)` outside, slot K F (tom's) | +18 |
| dispatch on T | +18 |
| `[#dropList T closed]` as the payment's tail: too few fields unless T is 0 | +35 |
| the returned value `[#dropList T F]` | forces F only, and the map's tail is then unproved |
| K and T compared, since both are 0 on an award and 1 on a refund: open winner's credential or start's bound in one place and let its tag decide | +68 |
| F and the map's tail in one waiting `#chooseList` | needs a third value that isn't []: 16 pushed. An unused [] there is the nil-third hole |
| m1, leftovers named and each path returning its own list | m1 +27 |
| m1, one dispatch in place of two, the descent named | m1 +42 to +60 |
| m1, dispatch on the fields, descent named | m1 +32 |
| `[open (\ a _ a)]` named as "first field", two uses | 4 bits less, but each use runs the opener: about 70 of steps for a byte of 44 |

## Why the unused empty lists don't help
They arrive last, after everything the ending must look at. An ending that eats them must hand back a function, and `#chooseList` hands back one of its own arguments. As its refused value an empty list is accepted by the last case, which is the hole above.

## Where the room is
| Start | Needs | Would give |
|---|---|---|
| m1 | 8 bits | 10,245 |
| a1 (`combos/combo-a1-6.src`) | 2 bits | 10,275 |
| m5 | 5 bits | 10,271 |
Under 10,223 from m1 takes 8 bits and 22 lovelace of steps, or 16 bits.
