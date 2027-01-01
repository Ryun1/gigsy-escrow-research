# two-of-three, session 0d26ba (30 December 2026)

Best: `n5kb.src`, **5,116** (91 bytes, 710 bits, 144.0 steps). It was 5,446.

    ks   = the datum's list, read once
    go   = \ e x m: is x one of ks? yes: answer m (the signers after x). no: go on with m, failing if m is empty
    main = [(\ _ unit) (case (case SIGNERS [go go]) [go go])]     two hits are one search run twice

## Where the money goes (n5kb)
Bits and steps counted by hand; they add up to the tool's 710 and 144. Lovelace are rounded.
| Part | Bits | Steps, average | Lovelace, about |
|---|---|---|---|
| version, start | 24 | 3 | 150 |
| open the context: `(case [#unConstrData c] #dropList)`, tx and the rest | 66 | 10 | 445 |
| the datum's keys, only for a spend | 155 | 23 | 1,050 |
| the signers (field 8) | 108 | 14 | 720 |
| `go` twice, and the unit | 94 | 12 | 600 |
| outer loop: x, m, start the inner one | 66 | 20 (2 signers) | 500 |
| one comparison, on bytes | 92 | 48 (4 comparisons) | 870 |
| next key | 47 | 10 (2 misses) | 330 |
| next signer (never runs when scored) | 46 | 0 | 250 |
| hit | 12 | 2 | 80 |

Scored transactions: sorted, the three keys are alice 177f.., bob 6727.., carol 9c69.., the datum's own order. Comparisons: alice+bob 1+2, bob+carol 2+3, alice+carol 1+3, so 4 on average, whatever fixed order the keys are tried in. Steps 127, 161, 144.

## Budget: a hole in the cheap programs that compare Data
Put many cosigners between the first key that signs and the second, with the third key missing. Theirs scans them twice, ours works through each of them once, with three comparisons. equalsData costs about 1.1M cpu a time. `worst.py` tries every place; `w-0d26ba-orch/batch.py` agrees.

| Program | One more cosigner there | Fullest batch of ours | |
|---|---|---|---|
| theirs | 6,260 mem, 1.81M cpu | | |
| n5 (5,121) | 5,999 mem, 4.43M cpu | 110% | FAILS: 22 locks and 111 cosigners fit theirs (16.41M mem), ours needs 11.0G cpu |
| n5k (5,160) | 5,103 mem, 4.17M cpu | 104% | FAILS |
| n5b (5,121) | 7,391 mem, 1.48M cpu | 112% (mem) | FAILS |
| u5 (5,271) | 3,167 mem, 4.01M cpu | 99.8% | fits alone; dearer in cpu than theirs from 5 cosigners on |
| best-5446 | 3,035 mem, 3.91M cpu | 97.3% | fits alone |
| **n5kb (5,116)** | 6,495 mem, 1.22M cpu | 98.4% | fits, and never dearer than theirs in mem or cpu for one lock |

Because one lock of n5kb never costs more than one of theirs, no mix of locks or other scripts can fit theirs and not ours.
Also failing worst.py: n1, n2, a2, n3, n4, n4k, om5, f5, f5b, v3. Passing: u1, u2, u5, s5, n5kt, v1, v2.

## Layouts
| File | Price | Bits | Steps | What |
|---|---|---|---|---|
| best-5446 | 5,446 | 758 | 113.7 | loop over signers, three tests, "next" carried and applied on a hit |
| u1, u2 | 5,404, 5,386 | 746, 748 | 111.7, 109 | the same, context and datum opened cheaper |
| n1, n2 | 5,331, 5,292 | 698, 685 | 140, 146 | the three tests become a loop over the keys |
| a2, n3 | 5,290, 5,311 | 673 | 152, 155 | "next" outside the recursion; n3 also shares the self-application |
| n4, n4k | 5,204, 5,243 | 669, 682 | 146, 140 | no "next": a search returns the rest of the signers and is run twice |
| n5, n5k | 5,121, 5,160 | 667, 680 | 134, 128 | both loops are the branch of `case`; k = keys read once |
| **n5kb** | **5,116** | 710 | 144 | n5k on bytes: 30 bits more, 73 lovelace less for each comparison's builtin |
| v1 | 5,116 | 710 | 144 | n5kb with the inner self-application written the other way round |
| n5b | 5,121 | 697 | 150 | n5 on bytes |
| n5kt | 5,227 | 730 | 142 | the signer's bytes opened once |
| u5 | 5,271 | 731 | 103.7 | three tests, not a loop, in the n5 form: fewest steps |
| s5 | 5,311 | 660 | 159 | keys outside, signers inside: fewest bits, 4.33 comparisons |
| om5 | 5,142 | 671 | 137 | n5 with self-application shared: 4 bits more, not less |
| f5 | 5,292 | 708 | 128 | one recursion for both loops |
| v2 | 5,157 | 710 | 150 | the tail handed on without a name |

The ideas session reached the same programs on its own: `x-f4d10f/inversion/tt11.src` is n5k and `x-f4d10f/budget/tb1.src` is n5kb, equal in bits, steps, mem and cpu (`ref-tb1.src` here is a copy).

## Leads settled
- Keys outside or signers outside: signers outside. Keys outside compares 4.33 times and reads the signers for every key.
- "Still needed" as a function: loses to a search that returns the rest and is run twice (16 bits less).
- Counting misses: every key has to be looked at to the end, 5 comparisons. By hand only, never built.
- Taking a found key off the datum's list, or trying the rest of the keys first: would save 1.33 comparisons, but a datum that isn't sorted needs a second pass for the same signer. By hand, over 100 bits, never built.
- equalsData or bytes: even in price with one comparison in the code and 4 runs, and bytes are what makes the budget safe. With three tests written out, equalsData is cheaper.
- One helper for membership and outer loop: dearer by hand in every form counted; the flattened one is f5.

## Why it's exact
- Two of the keys sign: the signers are sorted and never repeat (ledger), so two hits are two different signers, each equal to a key in the datum, so two of the three keys. With fewer than two, a search meets an empty list and a `case` with no second branch fails.
- **Repeated keys** (not the described datum): theirs counts [a, a, b] signed by a as two and opens. Ours wants two different signers and refuses.
- Only a spend: info's fields are dropped by its own tag. Spend (1) leaves the Option datum. Mint (0) leaves the policy, bytes, and unConstrData fails. Withdraw (2), certificate (3), vote (4), proposal (5) have at most two fields, so nothing is left and headList fails. No datum: None has no fields, headList fails.
- The redeemer is never read. Several locks: each run stands alone, as theirs. Reference scripts, staking parts, amounts: never read by either.

## For a machine search
`n5kb.src` (703 bits is the next byte, 7 fewer), `n5kt.src`, `v2.src`, `u5.src` (727), `s5.src`. A find has to pass worst.py or batch.py as well as keep.sh.

## Correction, 30 December (from the attacker, candidates/c3/w-0d26ba-red/sign/memo.md)
"One lock never costs more than theirs in mem or cpu" is false as a general statement: from 147 strangers between the two signing keys, one lock of 5,116 takes more mem than the organiser's. It's safe because only about 123 signers fit in 16,384 bytes. If the transaction size limit grows, check it again.
Datums that repeat a key ([a, a, b] signed by a) open with theirs and not with ours; the described datum rules them out.

## Later the same day: 5,089 and 5,087
A second designer found a different layout, keys outside and signers inside with one miss allowed: 5,089 (`candidates/c3/two-of-three/w2-0d26ba/memo.md`), then 5,087 with a cheaper opening of the context. Both attacked by an agent that wrote neither: 9,870 contexts each, no hole, endless refusals run to the full budget on scalus (`candidates/c3/w-0d26ba-red/sign/k5/memo.md`). 5,089 was posted at 19:44 UTC; ramosn posted their own 5,087 at 19:50.
