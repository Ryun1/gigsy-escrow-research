# Q27 n2-product: one generator for every known trick, full product priced

**Verdict proposed: refuted.** Best exact award 12,755 (1726 bits, 218 bytes, 355.2 steps, 3,163 run time); the target is 12,727 or less.
Based on ramosn's entry (opener with a continuation, tag-keeping credential reader) and on the clean-room design of `candidates/r2-super`
(everything inside the own-input hit). All files are in `candidates/n2-product/`.

## Method
Each trick is an option with a table of forbidden pairs. Lines 1 to 3 are priced from an anchor program plus correction terms up to order 4,
checked against direct evaluation on random products, then swept in C. Line 5 is evaluated directly, every product.
Every price assumes the best `$` padding; the let order that reaches it is then found.

| line | core | generator | combinations | price check | best |
|---|---|---|---|---|---|
| 1 | zero-best | `gen.py` | 70,737,408 | 2,500 of 2,500 | 13,135 (1767 bits), zero-best itself |
| 2 | ramosn-221 | `gen2.py` | 39,936 | 2,500 of 2,500 | 13,002 (1750 bits), ramosn's own |
| 3 | 12903-1750-hand | `gen3.py` | 9,216 | 1,000 of 1,000 | 12,903 (1750 bits), the core itself |
| 5 | shared raw-list walk | `gen5.py` | 576 | direct | 12,755 (1726 bits) |

`gen4.py` is a 29-combination trial of single changes, replaced by `gen5.py`. The sweeps found no improvement on the cores of lines 1 to 3.
The one gain came from a hand change, below.

## What was new
`fx = (\ q raw (case [#unListData raw] [q q]))` starts both the input walk and `search`:
`search = (\ g [fx (\ s h t (case [g h] (case t [s s]) (\ _ unit)))])`, input walk = `[fx STEP ins]`.
From 1739 bits and 350.2 steps to 1723 bits and 356.2 steps: 12,816 to 12,769 (`x-fx.src`; 1722 bits in the best let order, `v08.src`).
Other sessions reached the same walk at about the same time (`candidates/orch/final-f.src`, `candidates/n2-punning/s2-order.src`).

## Options on that core (bits, run time against 1722 / 3,176.6)
| option | bits | run time |
|---|---|---|
| ld: tag-keeping head against the bare key (also in `candidates/orch/final-g.src`) | +4 | -13.8 |
| push: found = `(\ _ i i)`, leftover fields flow through the search | -2 | +6.9 |
| fields-first dispatch, refund returns `tag` | 0 | 0 |
| own input returns the half-applied equalsData | 0 | +6.9 |
| first reader removed, three nested openers for the range | +12 | -20.8 |
| lookupCoin with both names applied, in a let | +25 | -25.8 |
| search written out at both uses | +35 | -83.1 |

Front (bits / run time / award): 1720/3184/12,776, 1722/3177/12,769, 1724/3170/12,762, 1726/3163/12,755, 1734/3156/12,792, 1757/3094/12,862.

## Bit accounting
From 1726 bits: 12,727 needs 1719 bits (7 fewer) with at most 2 extra steps, or about 4 fewer steps with at most 1 extra bit.
From push + ld (1724 bits): 5 fewer bits with at most 1 extra step. No option here saves bits other than push.

## Checks
- `check.py` quick: `t01..t22`, `v01..v20`, `x-fx`, `x-fxpush`: EXACT, 0 differences of 3,463.
- `sample.py`: 150 random products from each of lines 1 and 2 on 546 cases: 0 with differences. Not done for lines 3 and 5.
- One option of line 2 (`fall=ref`) refused good refunds. It was removed and the sweep rerun. `run2.log` prices are wrong (a bug, fixed).
- Files using valueContains with mapData have a model price only: `check.py` cannot run them.
- Line 3's products were priced, not tested. The official judge was not run on any file of this session.
- `x-fx.src` (12,769) and `v02.src` (12,755): `check.py --full` clean on every test (grid, redeemers, fake winners, ledger, tokens, datum as winner).
- `redteam.py`: `x-fx.src` 0 differences of 56,214 transactions; `v02.src` 0 differences of 56,214.

## Last push (model prices only, no file kept)
- `gen6.py`, on `candidates/n2-cleanroom/e1.pm.src` and `e2.pm.src`: these are the push rows of line 5 in another scope, at the same bits and run time.
  Other exact self-award tests on e1: tag-keeping head 1724 / 3,170; open-coded first field 1744 / 3,143; dropList by tag 1795 / 3,277.
- `gen7.py`, on `candidates/n2-cleanroom/g1.pm.src` (every loop inline): 182 products, best is g1 itself, 12,760 (1741 bits with best padding, 3,080).
  fields-first, flow-through and lessThanInteger order: 0 bits. ld: +4, -13.9. nest: +12, -20.8. address-or-marker test: +1, +42.
  A record needs 1735 bits, so g1 is 6 bits short with the best padding.
