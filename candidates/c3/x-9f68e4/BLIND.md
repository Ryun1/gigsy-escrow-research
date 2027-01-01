# Extra rules for BLIND designers
You design from scratch, so that you aren't pulled towards what we have. Blind designers found our best structure in Round 1.

**Don't read**: anything in `candidates/` except the files named below, `.claude/skills/`, `inbox/`, `docs/`, `state/`, the memory folder, git history, `lab/r2/`. If you see something by accident, say so in your memo.
**Read**: BRIEF.md (its table of prices is your target; skip its "Read first"), `candidates/c3/NAME/ours.ak` (the organiser's contract), `candidates/c3/NAME/rules.js` (rules and scored transactions), the first 45 lines of `lab/uplc.py`, `third_party/Gigsy/scripts/cheaper/v3-costs.json`.

**Size of things, in bits**: variable 12; lambda, application, force, delay, error 4; `case` 5 + 1 a branch; `constr` 13 + 1 a field; builtin 11, plus 4 a force (one for the list builtins and #ifThenElse, two for #fstPair, #sndPair, #chooseList; the notation adds them); unit 10; true, false 11; a small integer 18. Every node visited is a step.
**The machine**: `case` also works on constants: a bool (false first, then true), an integer (branch n), a list (`(\ head tail ..)`, then nil), a pair (`(\ a b ..)`), unit. A missing branch, or a wrong type, fails. The result must be the unit constant. Builtins include dropList, lookupCoin, unValueData, valueContains and the bitwise ones.
**Way of working**: write at least five layouts that differ in *structure*, measure each, and push the best two as far as you can by hand. Be bold: odd control flow, partial builtins, failing on purpose, arguments left waiting on the stack, one value doing two jobs, one routine serving several lists.
