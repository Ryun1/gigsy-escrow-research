# What the other participants' entries taught us (Challenge 3, 30 December 2026, session 0d26ba)

66 entries up to 19:53 UTC, decoded into our notation in `candidates/c3/w-0d26ba-mine/subs/`, post texts in `posts/`. Four readers; memos in `words/` (write-ups, bot), `sign/` (secret, owner, time-lock), `pay/` (two-of-three, shop, swap), `big/` (counter, escrow). To refresh: fetch the comments into posts.jsonl, then collect.py and decode.py.

- **No rival part beat ours on any contract.** One trick was new for some of them: opening a tag-0 record as `(case [#unConstrData x] (\ _ f (case f K)))`, 5 bits more and 1.72 lovelace less.
- **Leads:** time-lock one bit from 4,994 (`sign/time-lock/ctx1-dat0-last-in-head.src`, `ctx0-dat1-last-in-head.src`); two-of-three k5 two bits from about 5,045; swap `pay/s1.src` at 6,320.011, 158 cpu from 6,320; escrow `early-w.src` one bit from 10,266.
- **Prices round up**, so compare before rounding.
- **Copying is fast:** 50 seconds to 11 minutes between rivals. Our 5,089 two-of-three was improved to 5,087 by ramosn in 6 minutes. They also reach our unposted prices alone within 24 to 42 minutes. So post a version when its own search has run dry, with the next one ready.
- **Bot:** the earlier comment wins a tie; each person's best counts; a program can't be entered twice; after a /bug hit there's no going back to an older entry, so keep an unposted spare; entries of 60 or more hex characters are seen.
- **Wrong entries seen (nothing posted):** Ennyw's owner 3,328 and time-lock 5,126 look only at the first two signers. quant-1-tom's and iamwilco's owner 3,307, ramosn's owner 3,349 and iamwilco's older two-of-three 5,159 run out of budget on huge batches.
