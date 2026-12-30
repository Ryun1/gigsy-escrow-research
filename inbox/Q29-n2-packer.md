# Q29 (n2-packer): self-extracting contract, and refunds that reuse award code

Refuted. A packed program cannot pay at any size. Reusing award code on refunds does save bits (1,757 against 1,767, exact, safe in the
tests run), but costs about 105 lovelace of run time. Best safe exact: 13,196, against 13,135 for `lead-b/zero-best.src` and a target of 12,727.
Prices are local (`check.py`). No `--full`, judge or `ar measure` run, because nothing safe got under the exact base. `best-13196-1757.src` also has
0 differences in redteam (56,214), tokens, datumwinner, samekey and mapdatum.

## Entropy of the 13,135 file (`candidates/n2-packer/entropy.py`)
1,743 bits after the version, 223 nodes (a builtin with its forces counts as one): 7.8 bits a node, not 10.7.

| Part | Now | Order-0 | Best context, table free |
|---|---|---|---|
| shape (lam, app, case ..) | rest | 533 | 349 (parent, slot, grandparent) |
| 66 variables | 792 | 256 by index | 250 uniform over scope |
| 24 builtins | 292 | 82 | |
| total, 7 constants not counted | 1,743 | 871 (3.9 a node) | 729 (3.3 a node) |

The context tables are not charged and are fitted to this one program, so 729 flatters the packer. Learned on the fly it is 940.

## Full decoder: impossible
- Most it can save: (1,743 - 729) x 5.5 = 5,577 lovelace, or 25 a node, with a decoder of zero bits.
- Reading one symbol takes at least case + app + builtin + variable = 4 steps, 27.6 lovelace. So it loses before it builds anything.
- A real loop (`case (modInteger n b) ..`, recursion on `divideInteger n b`) takes 19 steps a node (counted with stand-in builtins of the same
  arity), about 29,000 in all, and 223 bits for three opcodes. The division builtins' own cost comes on top.

## Constants
An integer costs 10 + 8 per 7 bits (sign included): 6 payload bits cost 18, 13 cost 26, 55 cost 74. A bytestring costs about 26 to 34 plus 8 a
byte, so it wins only above roughly 130-150 payload bits.

## Partial packing (sizes from `lab/uplc.py`)
| Idea | Decoder bits | Saves |
|---|---|---|
| repeat f0 by a counter | 192 | 10 a place (50 against 60), only for paths of 3: 2 places |
| path as a base-3 integer | 298 | the same |
| helper for `case [#unConstrData X] K` | 61 | 1 a use, 5 uses |
| time test (137 bits, 17 nodes) as a constant | must be under about 50 | its entropy is about 56 bits, 74 as a constant; a bare loop is over 100 |

## Refund runs the award's payout test on the datum
`K o = case (locked <= conv (f1 o)) tx (f0 o)`. On a refund `conv` is `#unIData`, `locked` is the range start and o is the datum, so K answers
`tx` when start > deadline, and otherwise the poster's key, on which the next `f0` fails. The 137-bit time test and `purpose` go; two
dispatches, `conv` and `(\ k [k datum])` come in.

| File in candidates/n2-packer | Award | Bits | Run | Quick diffs | mapdatum.py diffs |
|---|---|---|---|---|---|
| UNSAFE-p1-best (both dispatches on the tag) | 13,139 | 1751 | 3,415 | 0 | **108** |
| UNSAFE-p3-inline (`locked` inside K) | 13,239 | 1735 | 3,603 | 0 | **108** |
| UNSAFE-p2, p4, p5 (lookupCoin shared, no datum let) | 13,259 to 13,355 | 1747-1772 | | 0 | **108** each |
| **p6-lock-by-fields**: `locked` by fields, `conv` by tag | **13,196** | 1759 | 3,428 | 0 | 0 |
| p8-fallback-error | 13,271 | 1775 | 3,415 | 0 | 0 |
| p9-fallback-type | 13,315 | 1783 | 3,415 | 0 | 0 |
| p7-marker-by-tag | 13,317 | 1783 | 3,417 | 0 | 0 |

`sweep.py` (11,520 variants of p1) and `sweep6.py` (2,880 of p6) found nothing cheaper. A 240 s rewrite beam from p6 took 2 bits off, to 1,757
(`best-13196-1757.src`), still 222 bytes. Refunds in it cost 12,578 on the lab's four refunds (13,135 file: 12,772), far under the 57,000 limit.

## The trap (tell every design that separates award from refund by type errors)
p1 passes check.py but is unsafe. If the locker puts a Map where the deadline should be, redeemer `Constr 0 []` reads it as a Value of 0
ADA, and the poster takes the money back with no payment and no deadline. The locker controls the datum's types; only types the ledger
fixes (range, outputs) are safe to lean on. `candidates/n2-packer/mapdatum.py FILE..` tests this in seconds (18,144 cases). It shows 0
differences for zero-best, 217, 221 and exact-223.

## Why it cannot reach the target
Refund-only code in the 13,135 file is about 170 bits: time test 137, tag case 19, `purpose` 13. In this design the start path (60), two dispatches
(38), `#unIData` (11) and the datum call (28 or more) are still needed: at least 137 bits. So at most about 33 bits, 180 lovelace, can come from
sharing refund code this way, at zero run time. The target needs 408.

Open: p6 is a new basin, about 10 bits under the best exact file and 105 dearer to run. It wins only if `conv` or the shared `lookupCoin $ $`
gets about 10 steps cheaper on awards.

## On ramosn's 13,002 entry (based on ramosn's entry, `candidates/public/ramosn-221.src`, 1,750 bits)
Fusing the time test with the final comparison is better here than on our own skeleton: `cred` already opens the range, so the refund's operator is
`[open (\ a n s [lte [unI a] [unI [head dl]]])]` and takes the poster's key as an unused third argument.

| File | Award | Bits | Run | Quick diffs of 3,463 | mapdatum diffs |
|---|---|---|---|---|---|
| UNSAFE-r1-fused-hole | 12,914 | 1734 | 3,278 | 11 | 432 |
| r2-fused-error | 13,046 | 1758 | 3,278 | 0 | 0 |
| r3-nil-tail, r4-tail-by-tag | 13,060 | 1758 | 3,292 | 0 | 0 |

- r1 is 16 bits smaller at the same run time. Its hole: redeemer `Constr 0 []` compares a piece of the range with the key, gets false and passes.
- Closing it by hand costs 24 bits. It has to cost 10 or fewer to get under 13,002 (1,744 bits, 12,958).
- Why it is dear: the operator depends on the tag and the data on the fields, and something must tie the two. A tag case that can fail is 23 bits.
  ramosn's version ties them for about 16, because a boolean passes no arguments and a list passes two.
- Two small-term searches for a cheaper tie (`exh.py`, `exh2.py`, about 36,000 terms) found none, but the overloaded machine cut 20 of their 23
  position scans short. The question is open, not settled.

## On the coordinator's `final-e.src` (12,816, 1,742 bits) and `final-f.src` (12,769, 1,722 bits)
Refund-only code there is 158 bits: `(case [lte [unI [first [first [first range]]]] [unI [head dl]]] fields)`. Nothing exact and smaller found.

| File (built on final-e) | Award | Bits | Quick diffs | mapdatum diffs |
|---|---|---|---|---|
| UNSAFE-e1-by-fields: only `fields` splits award from refund | 12,714 | 1726 | 7 | 576 |
| UNSAFE-e4-bool-nofieldcheck: refund returns the test itself | 12,728 | 1726 | 10 | 324 |
| e2-by-fields-tagcase: e1 plus a tag check in the award | 12,816 | 1742 | 0 | 0 |
| e3-bool: e4 plus the field check | 12,860 | 1750 | 0 | 0 |
| e5-nested-open: the start by nested `open` | 12,992 | 1774 | 0 | 0 |

- e1 accepts `Constr n [winner]` for other tags, and with them a self-award before the deadline. e4 accepts a Refund with extra fields.
  Each saves 16 to 18 bits and the missing check costs that or more. Tag and field count are two facts, and each needs one read.
- `refenum.py` lists terms over the scope at the refund test (up to 62 bits, a few fixed lambdas, no other branches or lets), merged when equal on
  three refunds: deadline 31 bits as Data and 46 as an integer, start 60 as Data. Those are the spellings already used.
- final-f needs 1,719 bits at equal run time for 217 bytes and about 12,725. Its first `$` already sits at the least padding (1 bit), so the 3 bits
  have to be real ones.
- A rewrite beam from final-f, clean7-d4 and e2 (two rounds, 5,162 terms) found no exact gain. Its one hit, `best-12609-1702.src` (12,609,
  0 quick diffs), is HASH-ONLY: it refuses a script winner whose hash equals the poster's key.
