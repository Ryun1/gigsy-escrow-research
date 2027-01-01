# Escrow frames with one check left out (session c05188, e-relax, 31 December 2026)

**No find.** Every program below without UNSAFE in its name: 0 wrong of 17,418 (check.sh). Best frame against its plain cut: "one redeemer" left out, 9,934.20 against 10,173.47. Its check still needs 41 bits, exactly what's free. Of the right programs with a check put back, the nearest are `dl-r3.src` (10,204.48, the known 10,205) and `fc4.src` (10,272.11, escrow2's fc with one lambda less, 44 cheaper than fc).

`f1.py` to `f4.py` write and price everything (`lib.py`: fractions/price.py for the price, holes/facts.py for which rule each wrong answer breaks, all 17,418 cases: the set grew from 14,046 at 15:11 UTC and everything was run again, `f1.log` to `f4.log`). Every UNSAFE frame below lets out only what the missing check would refuse, unless it says otherwise.

## The frames
Room = bits and run left under 10,173.78 at 1,463 bits, then at 1,455. "Check" = the cheapest known form in that frame, measured as the difference to the best right program of the same shape.

| Left out | Plain cut | New frame | Bits, run | Room | Check needs |
|---|---|---|---|---|---|
| signature | 9,812.12 (9,788.89 with N named) | **9,760.69** `UNSAFE-sign-bN` | 1,427, 1,796.7 | 36 & 237; 28 & 281 | 51 & 268 here (alone-r1); 31 & 230 in the N-named cut, which has room for 32 & 209 or 24 & 253 |
| winner isn't the poster | 9,991.12 | 9,991.09 `UNSAFE-poster-a`: the cut itself | 1,434, 1,983.1 | 29 & 51; 21 & 95 | 29 & 51 |
| deadline | 9,925.76; 9,582.7 without a start (holes) | **9,575.71** `UNSAFE-dl-b`; 9,582.63 `UNSAFE-dl-a` | 1,366, 1,963.7; 1,363, 1,970.6 | 97 & 70, 89 & 114; 100 & 63, 92 & 107 | 138 & 80; 100 & 63 |
| one redeemer | 10,173.47 `UNSAFE-alone-cut` (#nullList for #tailList) | **9,934.20** `UNSAFE-alone-a` | 1,422, 2,014.2 | 41 & 19.6; 33 & 64; 25 & 108 | 41 & 19.6 (live); 57 & 30 inside this frame (fc4) |
| redeemer's tag | 10,155.37 | **10,124.67** `UNSAFE-tag-a`, `UNSAFE-tag-b` | 1,448, 2,028.7 | 15 & 5; 7 & 49 | 15 & 5 (live); 18 & 7 with a hole; 41 & 14 inside this frame |
| nothing after the winner | 10,173.78 | none cheaper: 10,173.78, 10,547.01 | 1,463 | 0 | 0 |
| winner a key | 10,173.78 | none cheaper: 10,173.78, 10,282.64 | 1,463 | 0 | 0 |

e-tag has UNSAFE-tag-b too, as its `UNSAFE-floor`.

**What each new frame is**
- `sign-bN`: both paths end in a comparison waiting for one value, false is right for both, the last case has one branch. Tag 0 gives the poster's key once the map has one entry, tag 1 the deadline. Without the signature the map is only read by an award.
- `alone-a`: the same, but tag 0 gives the poster's key at once and the signature's result is thrown away outside: `[(\ _ (case tag cre DL)) SIG]`.
- `tag-a`: the path gets the map, a refund throws it away and compares start and deadline itself. No choice by tag at all.
- `dl-a`: tag 1 gives the redeemer's own field list, a refund gives it back, [] is a good end. `dl-b`: tag first, then the fields; proves the tag by itself, so `kt` is only needed for the wallet.

## Checks put back by hand
| File | Price | Bits | How | Lacks (at 1,463) |
|---|---|---|---|---|
| fc4 | 10,272.11 | 1,479 | one redeemer: `(\ m (case tag (case [#tailList [#unMapData m]] error cre) DL))` | 16 bits |
| alone-r1 | 10,292.88 | 1,478 | the same, N named (signature back into sign-bN is this program too) | 15 & 31 |
| alone-r2 | 10,323.04 | 1,486 | empty tail and `false` share one case | 23 |
| alone-r6 | 10,359.71 | 1,490 | map opened by case | 27 |
| alone-r4 | 10,562.20 | 1,522 | #chooseList picks key against poster, or poster against poster | 59 |
| UNSAFE-alone-r3, -r5 | 10,353.24; 10,670.04 | 1,491; 1,538 | map check in the award's body; signature's #headList reads the refund's date | lets out wrong tags |
| UNSAFE-tag-r2 | 10,219.54 | 1,466 | a refund returns its tag (known hole) | 3 bits and two wrong answers |
| tag-r1, tag-r3 | 10,358.52 | 1,489 | `(case tag error ..)` in the refund; tag tested in the slot, or at the award's end | 26 |
| tag-r4 | 10,448.17 | 1,509 | tag first | 46 |
| UNSAFE-tag-r5 | 10,624.82 | 1,542 | deadline fetched as field `tag` of the datum | 79 |
| sign-r2, -r3, -r1 | 10,540.12; 10,540.17; 10,546.50 | 1,515; 1,519; 1,527 | its #headList used by both paths; it reads map or deadline; written out per path | 52 to 64 |
| dl-r3 | 10,204.48 | 1,463 | bound under the tag, opened by O: 10,205 again | 30.7 run |
| dl-r2, dl-r4, dl-r1 | 10,411.04; 10,411.04; 10,448.11 | 1,501; 1,500; 1,504 | comparison round the list given back; deadline under the tag; comparison in dl-b's refund | 37 to 41 |
| poster-r3, -r2, -r1 | 10,312.70; 10,316.17; 10,462.01 | 1,481; 1,483; 1,506 | bool turned into the tag; key's list fed to the payment's #headList; key read on its own | 18 to 43 |

## Other frames, all dearer than the ones above
| File | Price | Bits | Frame |
|---|---|---|---|
| UNSAFE-alone-e | 10,182.36 | 1,456 | the signature's #headList gives the refund its deadline; also lets out 154 others, by tag or fields |
| UNSAFE-alone-c, -d | 10,313.61; 10,320.53 | 1,480; 1,486 | tag as drop count into the datum's fields: poster's key for tag 0, deadline for tag 1. Also lets out 307 others |
| UNSAFE-sign-c | 10,053.63 | 1,480 | the same without the signature; also lets out 69 others |
| UNSAFE-dl-c | 9,738.21 | 1,416 | range never opened, [None] built: 152 less run, 53 bits more than dl-a |
| UNSAFE-dl-aN | 9,647.40 | 1,369 | dl-a with N named |
| UNSAFE-tag-c | 10,082.46 | 1,443 | path chosen by the fields after dropping TAG of them; lets out 795, fields too |
| UNSAFE-poster-c, -b | 10,451.35; 10,476.85 | 1,514 | every hit is #tailList, so the payment's result ends the award; value and map then cost 80 bits more |
| UNSAFE-wallet-a | 10,282.64 | 1,466 | winner opened by O twice |
| UNSAFE-extra-b | 10,547.01 | 1,522 | path by tag, winner by #headList |

## Why the room isn't enough (by count, for these frames only)
- **One redeemer:** #unMapData 11, #tailList 15 and their two applications 8 make 34 bits, so it can't fit 33. It has to be 41 bits with under 19.6 of run, and the live program is that.
- **Tag:** one mention is 12 bits, the next size leaves 7. Something of 5 bits must go with it.
- **Poster:** #equalsData, `cre` and two applications are 31 bits; the throwaway saves 8. 23 against 21 at the next size.
- **Signature:** `[W [#equalsData cre]]` is 43 bits and replaces at most N: 31 on both paths, against 24 or 28. In sign-bN only an award reads the map, so a refund needs it a second time or by name.
- **Deadline:** at the next size 92 bits have to hold the comparison, two #unIData and both reads. 100 is the best known.
- **Nothing after the winner, wallet:** they cost nothing, and leaving them out opened no cheaper frame here.

## Machine
Two runs of coord-f46f26/repair, through slot.sh (`m.sh`, `m.log`), --room 480 --slack 24.
| Start | Under | Range | Result |
|---|---|---|---|
| UNSAFE-alone-live, control: the live program with #tailList replaced by `(\ _ true)` (that opens the tag as well) | 10,173.9 | whole, 4 to 26 | passed: finds 10,173.781 |
| UNSAFE-alone-a | 10,173.7 | whole parts, 4 to 40 | 100 of 100 complete, nothing |

**Not run:** alone-a with one kept piece, tag-a whole and with one kept (the last three lines of `m-all.sh`). They were still queued behind other work, and I took them out of the queue. The control is an easy one, 15 bits in one place, so "nothing" for alone-a only covers short one-place repairs. No piece was given.

## Not checked
verify.sh, full check, batches, other purposes: no candidate. The counts under "why" hold for these frames, not for every frame. Whether a cheaper frame exists for poster, wallet or "nothing after the winner": I found none in two or three tries each.
