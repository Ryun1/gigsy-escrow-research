# SECRET: routes of the blind plants (for 47753 only until 370e7f's runs have ended)
All end at candidates/x0/base-11038.src. Prices from lab/r2/price.py; exact = 0 wrong of 143,416 in fast.sh, single runs, 29 Dec, about 18:00 UTC. Rebuild 3 and 4 with make.py here. old/ holds rejected drafts.
plant-blind3 starts 536 above its target, a little over the 500 asked for.

## plant-blind3 (11,574; 1,568 bits; 307.8 steps; target 11,038)
Kind: every caller hands the search a function k, and a hit gives k the matching item. Work on the own-input search's result sits in k, outside its test.
1. Own-input search, two edits that only work together. The test goes from `[open (\ r _ [#equalsData r own])]` to `[open (\ r res (case [#equalsData r own] false (constr 1 res)))]`, and k from `[open (\ _ #headList)]` to `(\ _ #headList)`. -> 11,691, exact, DEARER by 117.
   Test only: fails awards. k only: fails awards.
2. k is now the same at all three callers, so drop the parameter: `[k h]` becomes `#headList`, and each caller loses its first argument. Definition and callers must change together. -> 11,038.

## plant-blind4 (11,356; 1,564 bits; 284.8 steps; target 11,038)
Kind: the "nothing left over" check moves from the two branches to the shared ending, and the award's two checks become one. `range` is handed in from outside throughout, because p3 already tests that.
1. Refund ends in `fields` instead of `(case fields error unit)`, award in `(\ ft rt rg (case rt error ft))` instead of `(.. (case rt error (case ft error unit)))`, and one shared `(case .. error unit)` goes round both. -> 11,224, exact.
   Award only: refuses refunds. Refund only: fails awards.
2. Swap the award's two checks: `(case ft error rt)`. -> 11,224, exact, no gain.
3. `(\ ft rt rg (case ft error rt))` becomes `#chooseList`. If ft isn't empty it returns range, which isn't a list, so the shared `case` fails. -> 11,038.
Nothing exact on this route is dearer; step 1 needs three places changed at once, and step 2 gains nothing.

## plant-blind2 (11,823; 1,628 bits; 299.8 steps; target 11,038)
1. A hit returns `#headList` instead of `(\ z z)`, and all three callers drop their outer `#headList`, in one step. -> 11,453, exact.
   Definition only: fails awards.
2. Poster search: `(\ sg sr [search T sg sr])` becomes `[search T]`. -> 11,191, exact.
3. Payment search: `(\ kt kf [.. kf])` becomes `(\ kt [..])`. -> 11,038, the same source as base-11038.
Steps 2 and 3 are independent, so either order should work; only this order was priced. Nothing whole on this route is dearer: the obstacle is step 1, four places that must change at once.
Note: one caller updated without the definition also fails awards. The definition with only some callers updated was not priced.
