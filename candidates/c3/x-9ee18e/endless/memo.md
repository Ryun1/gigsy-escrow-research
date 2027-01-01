# endless: "running until the budget is gone is a refusal" (9ee18e, 31 December 2026)

**No find, no near miss.** Endless orders that need no memory bit and are right for strangers do exist (two new families, 8 right files), but the cheapest is 5,996.87. The best right repair stays `x-398a15/two3/gap-after-d.src`, 5,183.11.
**Counter and escrow: nothing to gain.** A refusal there costs nothing (a missing branch) or 5 bits (`error`), and no loop is that small.

Prices are measured (`p.py` of two5), before rounding, on Data, as written by `gen.py`: no search was run on any of them. "Wrong" is of check.sh's 10,003.

## Built
| File | Price | Bits | Run | Wrong | Principle | Part to blame |
|---|---|---|---|---|---|---|
| twice-self | 5,665.74 | 782 | 1,265.7 | 0 | every signer goes round the keys twice, SELF = C(C(next, SELF)); after a hit he has one full round left. A shorter two5/twice-env (794, 5,684.51), not a new family | the end as a parameter plus two knots, 96 bits over asc-d |
| **swap2-bca** | 5,996.87 | 783 | 1,596.9 | 0 | keys as three things on the stack, signers go round for ever. Two of three always include one of any two keys, so only two keys can be the first hit; the wrap swaps the top two of the stack, a hit drops one | unpacking three keys (about 71 bits), four extra trips to the signers |
| swap2-far | 6,010.62 | 803 | 1,478.6 | 0 | the same, a hit goes to the third key first | the same, two extra trips |
| swap2-natural | 6,129.04 | 783 | 1,729.0 | 0 | the same, keys in datum order | the same |
| swap2-bca-s, swap2-far-s | 6,034.68, 6,042.75 | 803, 823 | 1,502.7, 1,422.8 | 0 | the same, signers named | 20 bits for the name, saves 94 and 56 to run |
| **transpose** | 6,161.43 | 873 | 1,233.4 | 0 | a hit swaps the lists: first (each signer) x (all keys), then (later keys, then all keys for ever) x (signers after x) | four values handed on at three places, 529 bits of logic against 299 in UNSAFE-endless |
| transpose-e | 6,158.52 | 845 | 1,406.5 | 0 | the same, common part named | |
| transpose-ko | 6,218.29 | 873 | 1,290.3 | 0 | the mirror image: keys outside first, then (signers after the hit, then all for ever) x (later keys) | the same |
| UNSAFE-comeback, -s, -1 | 5,814.24, 5,846.38, 5,596.70 | 762, 782, 730 | 1,502.2, 1,446.4, 1,460.7 | 404 | a key that isn't signed is put back under the stack | loses the middle key when it's signed by somebody earlier than the first key's signer |

UNSAFE-comeback refuses good pairs, for example keys 40, 20, 60 with signers 20 and 40. It lets nothing wrong out in the tests.

**fair.py** (0.2 s a file): all 6 key orders x all sorted lists of up to 5 signers from 3 keys and 4 strangers, 720 cases. Every file called right above has 0 wrong. Controls: UNSAFE-asc-d 60 wrong, UNSAFE-endless-lazy 264, g668-5002 none. It counts anything over 0.8M mem as a refusal; the dearest right run was 0.056M. With 100 strangers the right ones need 0.47M to 1.30M mem and 0.36G to 0.84G cpu, g668-5002 0.76M and 0.48G. transpose is lighter there than g668-5002, because it digs each list out once.

## Why the endless run doesn't pay for itself
The second phase must reach every pair (signer after x, key) and must start with (next signer, later keys). At the end of the keys the program holds the signer y, the rest m, and nothing else. So y either stays (stuck on a stranger) or goes (his earlier keys are lost); no order that depends on (y, m) alone can be fair. Endlessness removes the stop, not this choice. What's left, by argument and not by exhaustive search:

| Way out | Extra | How known |
|---|---|---|
| the hit leaves y once more in the list (gap-after-d) | 33 bits | measured |
| the hit leaves m below, `(\ m _ _ [(case m q) m])` | 20 bits, 14 for one more `unit`, then the wrap has to take it | counted; two5/two-lists is the built form (758 bits) |
| every signer twice | 96 bits | twice-self |
| roles of the lists change at a hit | about 160 bits (transpose-e over asc-d) | measured |
| the finite set (3 keys) goes round instead, signers for ever | about 97 bits over asc-d, and more trips | swap2 |

The orders you named:
- **Dovetailing, order changing each round.** Needs y put back behind the others: #mkCons alone is 47 bits with its arguments, and putting him back one place only ever alternates two signers.
- **Restart when the signers run out.** From the full list, x comes again: either he's counted twice (wrong) or the count starts again and the second pass repeats the first exactly. From the hit's own list, that list must be kept (20 + 14 above), and the end needs a second branch.
- **Two coprime cycles** (next key and next signer together). The signers' cycle has to restart after x, so m must be kept again, and it fails whenever the number of signers after x divides by 3.
- **A second pass with keys turned round.** A pass finds every pair except neighbouring signers whose keys are in falling order. Swapping the roles of the lists for the second pass still misses pairs that are neighbours in both lists. Reversing the keys would work and needs #mkCons.
- **Swapping x and y and starting again** (count back to one): fair, but wants x kept, #mkCons and a new `unit`; the wrap must also know which phase it's in.
- **Telling the phases apart by what a waiting function does next** (a token below that is applied, instead of `unit`): the hit is 14 bits dearer and the token 28.

## To win
- From UNSAFE-asc-d: a repair in 1 bit with 35 to run. From UNSAFE-endless-lazy: skip and memory together in 23 bits at no run (skip alone is 18).
- transpose would have to lose about 186 bits and 105 to run, swap2-bca 96 bits and 469 to run (both to reach 687 at 1,128). A search on the glue won't find that; I wouldn't start one.

## Counter and escrow
Read, not built.
- An endless run can only replace a refusal. Accepting still has to see the end of a list to know "no other output", so the uniqueness walk and the one-redeemer check stay.
- All list searches already refuse at the end by a missing branch, 0 bits.
- `error`: 2 in counter/best-7721, 1 in escrow/best-10289, 5 bits each with its branch. The smallest other term is a variable (12), the smallest loop `[z z]` (28).
- owner/best-3350, time-lock 4,996, swap 6,230 and shop 5,935 have no `error` at all; secret 2,234 has one. So there's nothing in those five either.
- In general: the principle pays only where a list's end has work to do, not where it refuses. Of our eight that's the two-of-three.

## New against the memos
- Swapping the lists at the hit with both going round for ever: right without a memory bit (two5/swap was one half of it at 1,024 bits).
- Only two of three keys can be the first hit, so swapping the top two of the stack is a fair order.
- `case` on the token below tells a `unit` from a list without a test (one branch, no arguments or two). By hand 73 bits or more here, but it may serve elsewhere.

## Not checked
No batch.py, people.mjs or attack.py, no full check, no searches, no #equalsByteString versions. The table of ways out is an argument about layouts I could think of, not a proof. Escrow and counter were judged from the source text.
