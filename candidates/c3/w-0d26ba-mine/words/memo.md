# What the others wrote about their Challenge 3 entries (read 30 December 2026, up to 19:49 UTC)

Read: all 54 `/cheaper` posts, the bot's answers, `/clan`, `/bug`, and the posts up to 19:45:34 from the public thread. None of their code was run or built, only priced and evaluated as compiled programs in our engine and the organiser's `rob()`.
Nothing here beat our best, so nothing was handed in.

## Per person
| Who | How they work | Evidence |
|---|---|---|
| ramosn | Ada/SPARK predicate from a private compiler, then a hand-written UPLC adapter (Codex). `link.py` matches the compiled text and drops in the hand-written parts, so the compiler decides almost nothing. Reads every new entry and names what they took | posts from 19:11 on have the script; "I also reviewed iamwilco's Rust entry" |
| quant-1-tom | the UPLC tree written by hand in Rust with the `uplc` crate (Codex), from 19:32 a prototype in Rust or "a small Forth dialect" and a Brainfuck port for the language crown. Doesn't mention a search | sources |
| iamwilco | own Rust compiler (`uplc.rs`, `cardano.rs`), small macros, many named variants of each contract tried with switches (`mode`, `hoist_fa`, `op_fn`). One silent block of work, all eight posted in 28 seconds. Then a compiler in SQL | leftovers in the posts: `c7_opo2_tail_fa_sp`, `4z3`, `7z4`, `c5_eta_dl_align6` |
| Ennyw | the organiser, with Claude Code; hand-written UPLC. Plays for fun, can't win | their posts, bot.mjs `HOST` |
No post mentions a machine search over programs. We can't rule one out.

## Timeline (UTC, price, step)
- **secret** 18:42 ramosn 2,618; 19:08 quant 2,612 (purpose tag picks the field); 19:11 ramosn 2,531 (double wrapping, 48 bytes); 19:13 quant 2,510; 19:18 ramosn 2,496 (length in two bytes, so 47 bytes are still seen); 19:19:21 quant 2,466; 19:31 iamwilco 2,452 (tailList for the context; says 44 bytes would be 2,320); 19:35 ramosn 2,429 (46 bytes, after the bot's fix); 19:36 quant 2,234; 19:44 iamwilco 2,234.
- **owner** 3,370 ours; 18:43 ramosn 3,349 (loop as the branch); 19:12 quant 3,307 (tail named once: they say 4 bits); 19:13 Ennyw 3,328 (wrong, see below); 19:31 iamwilco 3,307.
- **time-lock** 5,168 ours; 18:44 ramosn 5,149; 19:13 Ennyw 5,126 (wrong); 19:14 quant 5,105 (tail named once); 19:31 iamwilco 5,182 (opener for everything); 19:43 ours 4,996.
- **two-of-three** 5,446 ours; 18:44 ramosn 5,425; 19:04 quant 5,382; 19:13 Ennyw 5,404; 19:21 quant 5,349 (b and c share one success branch); 19:31 iamwilco 5,159 (keys in a second loop, two passes over the signers); 19:42 quant 5,116 (iamwilco's, on bytes); 19:44 ours 5,089.
- **shop** 6,601 ours; 18:43 ramosn 6,528 (lookupCoin with two empty names); 19:04 quant 6,218 (one opener for context and transaction); 19:13 Ennyw 6,294; 19:14 ramosn 6,197 (loop as the branch, the item straight to the opener); 19:18 quant 6,153 (true/lessThan so that the empty strings align); 19:32 iamwilco 6,076 (transaction's tail kept whole, #dropList 8); 19:36:03 ramosn 6,045 (two empty strings, not one shared); 19:36:34 quant 6,044; 19:43 ours 5,990.
- **swap** 6,822 ours; 18:43 ramosn 6,570; 19:04 quant 6,494; 19:18 quant 6,473; 19:20 Ennyw 6,679; 19:32 iamwilco 6,321 (= ours, unposted since 19:08).
- **counter** 10,497 ours; 18:47 ramosn 9,401 (one search for both lists, with the rest of the search delayed); 19:04 quant 9,250; 19:13 Ennyw 9,127 (no check of the datum's tag); 19:16 ramosn 9,071; 19:18 quant 8,765 (purpose check gone: the reference must match an input); 19:32 iamwilco 8,848; 19:32:54 quant 8,558 (new - old picks the branch); 19:43 ours 7,937.
- **escrow** 10,301 ours; 19:13 Ennyw 10,223 (taken off by /bug at 19:39:58); 19:24 quant 10,318; 19:32 iamwilco 10,451.

## Techniques
`[new]` = not in BLOCKS.md.
1. **[new] Unique find by state** (iamwilco, `c7_uf`, only in the source, not entered). State `false`; a hit gives `(case st (constr 1 rest))`, so a second hit has no branch; the end gives the state. One pass, no "nobody else" search. Theirs priced here: `ct-uf0.src` **9,141** (1,107 bits, 334 steps) against the 8,848 they entered (1,143, 281): 36 bits less, 53 steps more. In our layout `ct-uf1.src` **8,958** against 7,937: 102 bits and 50 steps more. It must walk both lists to the end.
2. **[new wording] "This tag must be 0, and give me X"**: `(case tag X)`, 6 bits and a step. quant's escrow: `(case kind action)` as the tag of the payment, which closes Ennyw's hole. Our escrow gets it from `constrData kt` against a constant tail.
3. **[new, no use now] Padding by envelope**: `59 00 2f` or a second wrapping makes a short contract visible to the old parser. Not needed since 19:19.
4. **Delayed rest** (ramosn, quant): a hit returns `(\ k (case V [k (~ search the rest)]))`, `(! (! rest))` proves nobody else. About 27,000 mem. Ours (continuation, `unit` for nobody) is cheaper.
5. **One shared empty string** (iamwilco): `(\ e .. e e) $`. Dearer than two (ramosn and quant dropped it).
6. **Shared success branch** (quant): `(case (case [m b] [m c] true) MISS HIT)`. Known in time, overtaken by keys in a loop.
7. Known in BLOCKS.md: opener that takes what's next first, dropping by the tag (`op_dl_raw`, ramosn's "zero ledger record tag with dropList"); the purpose's tag as an index; the search as the branch; tail named once (`has_unit`); no tag check on the inline datum; new - old as a case index; two passes that hand the tail on; `sr_hd` (search whose hit is headList) and `constr 1` as a hit are in our escrow since Round 2; `c_tl`, `c_drop`, `c_hd`, `snd_elem`, `assert_len1` are the plain projections.

## Who uses what where (x = uses it, - = could and doesn't, blank = doesn't fit)
| | secret | owner | time-lock | 2of3 | shop | swap | counter | escrow |
|---|---|---|---|---|---|---|---|---|
| opener, next first | | | iamwilco | | all, ours | all, ours | all, ours | all, ours |
| drop by own tag | all, ours | all, ours | all, ours | all, ours | all, ours | all, ours | ramosn | - |
| search is the branch | | ramosn quant iamwilco ours | ramosn quant iamwilco ours | iamwilco quant ours | ramosn quant iamwilco ours | quant iamwilco ours | ramosn quant | all, ours (as an argument) |
| search gets itself last | | - | ours | ours | ours | - (tried here) | - | - |
| tail handed on unnamed | | | ours | | | | | ours (fields) |
| bytes, not Data | all | - (3 runs or fewer) | - | quant ours | | | | |
| cell caught, `(\ s _ ..)` | | | | ours | | | | |
| new - old picks a branch | | | | | | | quant iamwilco ours | |
| unique find by state | | | | | | | - (tried here) | |

## Gaps priced
| File | Price | Bits, steps | Against | Why |
|---|---|---|---|---|
| sw-a.src, sw-b.src | 6,321 | 862, 158 | swap 6,321 | shop's and time-lock's self-last loop: same lambdas and variables, moved. (w2-0d26ba found the same plateau) |
| tl-a.src | 5,029 | 687, 136 | time-lock 4,996 (699, 119) | iamwilco's opener for all records, with our tail trick and loop: 153 under theirs, 33 over ours. Same as p3 in time-lock/w-0d26ba |
| ct-uf1.src | 8,958 | 1,097, 315 | counter 7,937 | above |
| ct-uf0.src | 9,141 | 1,107, 334 | iamwilco's 8,848 | their unposted variant |
Bits only, not built: owner on bytes +52 bits for 2 runs or fewer; the redeemer map's tail as the search's answer (escrow's trick) in shop and swap: 10 bits more.

## Two entries on the board are wrong
Ennyw's **owner 3,328** and **time-lock 5,126** only look at the first two signers. After a miss they call `[self unit]` and `[self (\ _ error)]`, so the third turn has no search left.
`signers.py`: from two other signers in front, both refuse; the organiser's and everybody else's accept. `rob.mjs` (the organiser's own `rob()`) gives broke = true, e.g. for the owner:
`{"spend":[{"lock":100,"datum":{"key":"carol"}},{"wallet":"dave","ada":300}],"signed":["alice","bob","carol"]}`, for the time lock the same with `"datum":{"constr":0,"fields":[{"key":"carol"},{"time":0}]}` and `"from":60`.
Neither holds a crown. A `/bug` post is Ryan's to decide.

## How fast ideas travel
| Idea | From, to | Time |
|---|---|---|
| length in two bytes | ramosn, quant | 50 s |
| integer datum needs no tag check | Ennyw, ramosn / quant | 2:48 / 4:39 |
| wrapping twice | quant 19:08, ramosn 19:11 / quant 19:13 | about 2 to 3 min |
| loop entered by the list's case, shop | ramosn 19:14:41, quant 19:18:36 | 3:55 |
| #dropList 8 on the whole tail, shop | iamwilco, ramosn / quant | 4:02 / 4:33 |
| tailList for the context, secret | iamwilco, ramosn / quant | 4:11 / 4:52 |
| purpose tag as an index, secret | quant 19:13:10, ramosn 19:18:31 | 5:21 |
| keys in a second loop, 2of3 | iamwilco, quant (better by 43) | 10:44 |
| our seven of 18:17, no source given | ramosn (credits us on owner, time-lock, 2of3, swap) | 25 to 30 min |
Within a session of theirs an idea is back, improved, in 1 to 11 minutes, source or not. ramosn's time-lock is our layout with its helper; the bytes are enough.
**Holding back didn't protect us either**: prices we had and hadn't posted were reached without us: owner 3,307 in 42 min (18:30, 19:12), swap 6,321 in 24 min, two-of-three 5,116 in 35 min, secret 2,234 in 80 to 100 min.

## Bot and rules (posts, and bot.mjs / game.mjs on the public main branch at 19:45)
- Order: comments one at a time, 30 to 60 s for the first, then about 10 s each. The time that counts is when the comment was made.
- Tie: the earlier comment has the crown. A tie still counts in full for your total.
- The same program (hash of the bytes without the wrapping) can't be entered twice by anybody, **you included**. Only each person's best is kept. So whoever is hit by `/bug` loses the contract, counts at the organiser's price, and can't go back to their older safe entry with the same bytes: keep an exact spare that was never posted.
- `/bug N` and one transaction on the next line: tried on every entry on the board for N, wrong ones come off, and it's added to the judge for good. The datum has to be the described shape. 30 a day; 60 entries a day.
- The 20,000 transactions are seeded by the entry's own bytes. A quarter start from the scored ones.
- Contracts of 60 or more hex characters are seen since 19:19:38 (commit 83c1a54c); before it was 100.
- Ennyw is on the board, takes crowns and counts in places, and is left out only when the winner is named (commit 20c83be5, 19:12). Their escrow 10,223 fell to ramosn's /bug 8: script winner, an extra redeemer field, payment with a datum hash. Ennyw's own entries aren't replaced yet.
- "Taken from" and "New crown" mean strictly cheaper.

## Our total
Posted total 50,921, third; quant-1-tom 47,155, iamwilco 47,578. Secret 2,234 and swap 6,321 aren't posted because they take no crown, but they'd take 4,683 off: 46,238, first. The bytes differ from the entries already in, so the bot would take them. Needs Ryan's yes.

## Not checked
- Whether their other entries are exact, beyond the signer test on owner, time-lock and two-of-three (the three program readers do that). quant's escrow 10,318 and iamwilco's 10,451 weren't run through verify.sh.
- Batches (budget) of their entries.
- Their profiles or repositories: the posts link only to each other and to Blood.
- Uptake of our four posts of 19:43: nothing had been posted by 19:49.
