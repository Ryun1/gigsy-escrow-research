# u1design: other joinings of the two-of-three (session 9ee18e, 31 December 2026)
**No find. The best result is two wrong drafts with one place to mend, both well under the live 5,000.38, for f46f26's repair tool:**
- `UNSAFE-endless.src` 4,801.58, 653 bits, run 1,105.6 (the older UNSAFE-endless-lazy: 4,911.27)
- `UNSAFE-asc.src` 4,844.67, 660 bits, run 1,104.7 (the older UNSAFE-asc-d: 4,964.65)
Best exact new program: `n1.src` 5,063.12, 693 bits, run 1,147.1 (same idea before: gap-after-d 5,183.11, r1d 5,117.42). It's further from the price than u1, but in a different family.

Measured: check.sh (10,003 cases), run by prof.py on the scored transactions, endless/fair.py (720 cases and strangers). Prices before rounding. Everything called exact is 0 wrong in both. Not run: people.mjs, attack.py, batches, the full check, any search.

## The new frame
u1's unit trick and w go. The program runs straight through, `[(\ _ unit) [E B nil S t]]`:
- `nil` (E's dummy) is the tail left by opening the option; `t` is the tail left by opening the signers' field with `(case FIELDS (\ s ..))`, 3 bits. Neither is written.
- t counts: a hit is `(\ m t GO-ON)`. The second hit finds no t, stays a closure, and the wrapper takes it (blind1's counter). So w (8) and its two uses (36) go, and the unit (14).
- The keys are dug out once, by E at the start. E digs again only for a stranger or a failed guess, never in a scored run.
- GO-ON tries the next signer on the keys after the match first (8 comparisons for 12).

| Part of n1 | Bits |
|---|---|
| version, context opened, tx and r | 90 |
| wrapper | 18 |
| signers' field opened by `case`, #unListData | 115 |
| option opened, o | 83 |
| let of E, `[E B nil` | 24 |
| E 64, KEYS 67 | 131 |
| B: names 16, comparison 50, let g 8, g = `[(case n h E) h]` 59, miss `[g y]` 28, hit 71 | 232 |

## What's wrong with the two drafts, and where a fix would sit
**UNSAFE-asc** (refuses 1,082 of 10,003, 60 of 720; lets nothing out). Hit = `(\ m t (case m g))`. The next signer y' is tried on the later keys only; when they run out E drops him. So it refuses when the only second signer comes directly after the first and his key stands earlier in the datum. The place: the hit (38 bits), or E's 64 round KEYS. n1 is the known mend, in the hit alone: `(case m g)` 30 -> `[g [#headList m] m]` 63.
To win: at most 27 bits more with 23 more run, 19 with 67, 11 with 111, 3 with 155. n1's mend is 33 with 42.
Control for the tool: from UNSAFE-asc under 5,063.2 it must find n1, by the hit alone.

**UNSAFE-endless** (refuses 1,297 of 10,003, 264 of 720; lets nothing out). E = `(\ h y [(case KEYS h) h y])` tries the same signer again on all keys, for ever: right after a failed guess, wrong for a stranger, before or after the first hit. The place: E (58 bits round KEYS, 147 with it), or the hit.
To win: at most 34 bits more with 22 more run, 26 with 66, 18 with 110, 10 with 154.
What a fix must know is one fact: has this signer seen all the keys? E sees h, y, m; h and n are the same both times, so by hand the fact can only stand in m or below it.

## Built
| File | Price | Bits | Run | Joining | Part to blame |
|---|---|---|---|---|---|
| **n1** | 5,063.12 | 693 | 1,147.1 | above. Needs 14 bits less at 25 more run, or 6 bits and 19 run less | hit 71 |
| u3e | 5,063.91 | 671 | 1,279.9 | u3, E opens the walk when it gets its dummy, before the list. Digs once without the unit | the extra let, 20 bits; needs 64 less run |
| n1c | 5,081.59 | 693 | 1,165.6 | n1, each key's level closed over the next one, the chain built once | a level built for nothing |
| n1t | 5,107.12 | 697 | 1,147.1 | n1, the comparison picks what to do with g | one more name |
| n1b | 5,121.51 | 723 | 1,029.5 | n1 on bytes | too few comparisons to pay 30 bits |
| n1h | 5,172.81 | 706 | 1,168.8 | the counter is #headList itself | 16 for the counter, saves 3 |
| n0 | 5,182.02 | 670 | 1,398.0 | the new frame, all keys again after a hit: hit `(\ m t [E h t m])` | hit 68, digs twice |
| v1 | 5,217.41 | 648 | 1,521.4 | u3 with one opener u for all four records, `[u [u (\ _ t r ..)]]`, neither c nor tx named | u costs about 21 steps |
| v2 | 5,259.37 | 690 | 1,343.4 | n1 with u | the same, and only 3 bits saved |
| j1 | 5,349.90 | 721 | 1,257.9 | one knot: walk over a list or its end, started through the end with the spare nil | `[j j ..]` three times, dummy and unit |
| n2 | 5,801.22 | 682 | 1,929.2 | a hit goes on as a miss with the counter taken (y can't match twice) | 3 keys for every signer |
| n3, n4 | wrong | 898, 728 | | broken tries: walk keeps the whole list; any later signer as the guess (n4 leaves two counters) | dead on bits anyway |

## Counted by hand, not built (logic only, against n1's 345, u1's 331 or u3's 303)
What must be passed on: x and n to the next key; the walker to itself; y to the next key, not to the end; m to the end and to the hit; the keys to the end; one fact, "one hit already", to the hit; with guesses, "this signer has seen all keys" to the end.

| Joining | Bits against its base | Why |
|---|---|---|
| 1. E and B one function on a list, u1's start | +24 | self-application 28 a use; the E let is only 36 in all |
| 2. the same, keys named, no dummies | +32 | name 20, 28 for each start |
| 3. start through B's own next-key round, `case [#tailList r] b` giving (Data, nil) | +34 to +60 | both extra matches and a second name |
| 4. main as the continuation: `[m START]` for `(case m START)`, so the unit goes | +50 | the end must turn m into a function, 66 for the 16 saved |
| 5. phase in the walker: B takes what a hit does (`[E [G T] ..]`) | +55 | two walkers to write |
| 6. hit as a variable z, `G = (\ z ..)`, main `[G [G (\ _ unit)] S]` | 0 on u3 | same 58 + 16. A different program at 651 bits, but the spare nil then needs a name |
| 7. count misses, not hits: accept when the keys run out | +100 | a state that is always there |
| 8. count by folding from the right | +75 | second knot, keys dug for each signer |
| 9. t (y, m in the closure), counter below, end and hit the same `(case m [t t])` | +7 on t-so-0-d | 38 for the hit, 31 saved in main |
| 10. the same with that end named once | +7 | the name costs what it saves |
| 11. one round for hit and miss, `[g (case EQ y [#headList m]) m]` | -40 before counting | nothing left to count with: the counter has to be taken in tail position, which brings g's second use back |
| 12. E takes a list to walk, hit `[E n h _ m]` | +40 | loses y' as asc does, or passes him whole |
| 13. y held as a list with him at its head | 0 | 19 in the comparison, 33 in E, 52 saved |
| 14. keys unrolled, one level a key | +76 | the end needs its own knot |
| 15. opened walk kept on the stack for the hit | +20 on u1 | hit 38 for 16, main saves 2 |
| 16. fail over at the end of the signers: go round what's left after the first hit for ever | +34 at least on asc | 2nd counter 14, hit 20, before the branch itself |
| 17. any signer as the guess, not the next one | +35 on n1 | hit saves 19, the signers' list needs a name and a second opening, 54 |
| 18. tail of the signers' field as u1's unit or dummy | no | it's a list, `case` hands its cells on as a signer |

## New against the memos
- Two spare tails at once, as dummy and as counter, each for 3 bits. It drops the older later-keys-first programs by 110 to 120.
- One opener for the whole context, `[u [u (\ _ t r ..)]]`: 3 bits less in all for the two-of-three, 143 to 196 dearer to run.

## Worth a machine search (none started)
1. repair from UNSAFE-asc.src under 5,000.38: the hit whole, E whole with KEYS as a kept piece; control under 5,063.2.
2. repair from UNSAFE-endless.src under 5,000.38: E whole with KEYS kept (or as a piece), then the hit.
3. ordinary parts search from n1.src (14 bits at 25 run) and u3e.src.

## Mending UNSAFE-endless in E alone: what I tried by hand (count)
E may cost any run there, up to 92 bits round KEYS. The second try never gives a first hit, so whatever E puts in m's place is free to be a mark.
- m wrapped, `(constr 2 m)`, told apart by `case m`: both starts, the mark and the test come to about 130 bits.
- h changed for the second try: the walk needs it to go on being the walker, and E can only apply it, so E can't tell the two apart.
- the mark made in the hit is n1 itself: the whole m is `(constr 0 y' m')` for nothing.
So a mend here must fold the test into the start; I found none.

# Second round on the n1 / UNSAFE-asc frame (31 December, after the coordinator's message)
**Still no find.** Five more programs built, 4 exact, none under n1. By hand the hit in n1 is the smallest right one while the hit is counted by one spare value; a win needs 14 bits elsewhere, or another way to count.

## Why the hit alone can't be mended for less than 33
In this frame the end of the keys sees h, y, and what's below: m, then t before the first hit, nothing after it.
1. After the first hit nothing extra may stay below m, or the second hit, `(\ m t ..)`, finds a t and goes on, which fails on the last signer. So a mark below m needs a hit of three names and a second counter: 4 + 14, before the mark itself. That's 34 with `[(case m g) m]`, and the end that uses it is another 50 or more.
2. So the mark stands in y or m. With `(case m g)` the end gets (y', m'), exactly what it gets for a signer who has seen every key. It can only try him again, with a second kind of end, so that this one stops. Two kinds of end: 60 or more (`h` can't tell them apart, see above).
3. So m goes along whole, and the hit must write m twice and y' once: `[g [#headList m] m]`, 63. The other forms of the same: `(case m (\ a _ [g a m]))` 70, `(case m (\ a [g a m]))` 66 but it leaves m' as a new counter (wrong).
This agrees with f46f26's runs v6-asc-w1 and v6-asc-k1: all 43 whole parts complete, the hit's `(case m g)` to 58 bits, nothing.
**So another one-place repair of UNSAFE-asc in the hit is not worth running.** Open: hit and end changed together, or a cheaper program with n1's answers (parts search from n1).

## Three facts that widen what's right (each checked by a program here)
- **The guess after the first hit may be any signer at all**, before or after, or any Data that's in nobody's keys: a match with a later key is always another person. Only the list handed to the end has to be the whole m. (m1)
- **After a hit on the first key no second try is needed**: the later keys are all the others. Only hits on the second and third key lose anything (three different keys, by the datum's promise).
- The option's cell (o, nil) and the transaction as a signer start the walk at the end of the keys by themselves: tx never equals o, which lies inside it. (m2)

## Built
| File | Price | Bits | Run | What | Part to blame |
|---|---|---|---|---|---|
| m5 | 5,263.58 | 713 | 1,215.6 | y is the head of a list, so the hit is `[g m m]` | 19 in the comparison, 20 at the start, 19 saved |
| m3 | 5,303.90 | 729 | 1,167.9 | E knows itself, B written inside it, the end is `[e e]` | self-application 28 a use for h's 12 |
| m1 | 5,332.40 | 732 | 1,196.4 | t is the second signer, the hit `(\ m t _ [g t m])`, 56 for 71 | naming the signers and opening them twice, 54 |
| m2 | 5,491.50 | 721 | 1,399.5 | no let of E: it stands in the end of the keys, start as in the third fact | start 68, `[h h]` twice, one comparison and a round more |
| UNSAFE-m4 | 5,228.35 | 707 | 1,224.3 | guess turned round: next key against all later signers, `[(case m h) h [#headList n] m]`, no let of g | refuses a first hit on the last key (n empty), 1,393 of 10,003; dear anyway |
My hand counts were right to the bit on m1, m2 and m5, so I trust the table of counts below.

## Counted, not built (against n1)
| Idea | Bits | Why |
|---|---|---|
| t = #headList, or the keys' list | +13, + a name | n1h; the end can't reach t after the hit |
| keys walked as a b c a b, so no second try ever | +60 or more | no append; a second round by a second end is twice-self |
| second walk with the inner list changed (next key against m, for ever) | +150 | five values handed on at three places |
| hit and miss in one call, `[g (case EQ y [#headList m]) m]`, no let of g | -40 | nothing takes t, so nothing counts, and it fails on the last signer |
| hit and miss in one call by `case` on unit: `[(case (case EQ unit m) g N) y m]` | -42 + N | see below |
| go round from the first hit's list when the signers run out | +75 | second counter, three-name hit, start written twice |

**The one new form I'd still look at: `[(case (case EQ unit m) G N) y m]`** (B with five names, 190 bits + N, against n1's 232). A miss gives unit, so G gets y and m. A hit gives the list m, so G gets the next signer and the rest, and y and m stay below as the record of the hit. G stands once, no let. The signers run out in N, with (t) below after no hit, (y m t) after one, (y m y m t) after two. N must refuse the first, go round m again on the second (that's also the second try UNSAFE-asc lacks) and accept the third. My N is 182 bits; it may cost 28 at n1's run plus 25 (693 - 42 + N = 679), or 20 at 69 more. And the end of the keys can run out of signers too, so E needs N as well, or a way to reach it. Far off, so I didn't build it. The wrapper with a partly filled B takes the leftovers for 12 bits; telling one hit from two is what costs.

## Not checked
Same as above: no people.mjs, attack.py, batches or full check, no search started. The argument for 33 covers this frame (E, B, one counter, second hit left waiting), not all programs.
