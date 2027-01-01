# Exact versions of quant-1-tom's 5,001 for two-of-three (398a15, 31 December 2026, 01:40 UTC)
Tom's idea: signers outside, keys inside; a hit returns the signers' rest and the same search runs on it. Tom's program has the batch gap.
All 0 wrong of 10,003. "Mem" is the cost of one more signer with one of the two sorted first (the organiser's: 6,260), and the worst share of the budget batch.py finds where the organiser's fits. Files here, written by mk.py and mk2.py; `./t.sh NAME` repeats the figures.
| File | Price | Bits | Mem | Worst | What |
|---|---|---|---|---|---|
| tom-b | 5,000.38 | 703 | 9,291 | 140% mem | tom's |
| tom-d | 5,044.79 | 673 | 7,899 | 125% cpu | the same with #equalsData |
| kl-b | 5,153.15 | 723 | 7,095 | 107% mem | tom's, the keys' list named outside |
| **cl-K-b** | **5,157.61** | **715** | | **passes** | the inner loop closes over the signer; the keys' list named outside, used once |
| cl-some-b | 5,118.49 | 702 | 7,391 | 112% mem | the same, only the option named, by `case` |
| cl-dl-b | 5,203.79 | 715 | 7,059 | 107% mem | the same, the datum's fields named |
| cl-in-b | 5,186.58 | 695 | 8,691 | 131% mem | the same, nothing named |
| cl-K-d | 5,158.03 | 685 | 5,103 | 104% cpu | cl-K-b with #equalsData |
No #equalsData version built here passes: cpu runs out, with the keys named outside too. To beat 5,086.73, cl-K-b needs 12 bits less (703 at the same run cost).

b87ff1's repair, 01:39 UTC: `b87-b.src`, 721 bits, 5,132.38, one more signer 6,795 mem, worst batch **102.7%** of mem, so not exact yet. The start isn't named; the end of the keys opens the keys' list itself. (`b87-d` and `b87-f` are cl-K-d and cl-K-b.)
The nearest thing to a win: 2 bits less (719, a byte) gives 5,088.4, and 2 steps less a signer (200 mem) both passes the batch check and, if they fall on the scored path, gives about 5,074.

b87ff1's search from b87-b (03:08 UTC): `b87-e.src` 716 bits, 5,090.10, fails by the same 102.69% of mem. `b87-z.src` 686 bits, 5,090.52 (#equalsData), fails at 104.71% of cpu. Best that keeps the batch rule: 710 bits, 5,115.33.
`batch3.py` is batch.py with one order more: the other signers after both that count.

`v2b.src` (9f68e4, t1-class/h/v2-b): 718 bits, 5,110.87, 6,395 mem a signer, **clean in all three orders**, 96.8% at worst. The best exact start; 711 bits is a byte, about 5,067. `s2.src` (9f68e4, r2-lambda): 710 bits, 5,145.78, clean in all three.
Closed on v2b by b87ff1, 31 December: size against steps with the batch rule (front 718 at 5,110.87, 723 at 5,153.15), whole parts of 12 to 64 bits 49 of 49, one kept to 50 bits 53 of 53, two kept to 46 bits 50 of 52. Only its #equalsData form comes out: 688 bits, 5,155.29.
Queued: pairs, mend-v2, the annealer.
Pairs, mend-v2 and the annealer on v2b (09:23 UTC): nothing under 5,110.87. The annealer tried 12.0 M programs from v2b, s2, cl-K-b and b87-e with the batch rule in the price, 29 structures. mend-v2's nothing is weak evidence (it failed two fair controls).
