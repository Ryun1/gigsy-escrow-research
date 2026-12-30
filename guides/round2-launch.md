# Round 2 launch checklist

Trigger: the organiser publishes the Round 2 contract. Blind agents must not read this file.

1. Update third_party/Gigsy to the new commit. Read the contract, the judge and the priced awards.
2. Make a config for it in lab/r2/. Confirm check.py calls the compiled reference EXACT, and catches copies with one check removed.
3. Point goal.yaml, bin/probe-target and bin/measure at Round 2.
4. Fill in the template in guides/clean-room-brief.md: contract, prices, careful points, agreement rule.
5. File one entry per blind agent. Set one stop time (UTC), about 40 minutes after launch.
6. Send session 49797: the filled-in brief, its three entry ids, the checker's path with the proof from step 2, and the stop time.
   - Its agents: r2-blind-b1, r2-blind-b2, r2-blind-b3. Ours: r2-blind-a1, r2-blind-a2, r2-blind-a3. Folders of the same names under candidates/.
   - Fresh general-purpose agents, not forks. Paste the prompt; don't point them at the file.
7. During the blind phase nobody shares prices or ideas between the halves.
8. At the stop time, collect every exact shape, dearer ones too, and run --full on each. Then cross them, and seed the optimiser.
9. This session closes entries and does the posting, and only with Ryan's yes. Ask about timing: ramosn built on our Round 1 post within ten minutes.

If the Round 2 contract takes a position as its redeemer: `dropList` costs more as the number grows, so above about 5.1 million a compact program runs out of budget where a plain Aiken one doesn't. `check.py --full` reports this as EXACT EXCEPT FOR BUDGET. Fix it before entering.

Head starts for small patches of Round 1: the table in inbox/Q37-likely-fixes.md (crossing phase only, never shown to blind agents).
