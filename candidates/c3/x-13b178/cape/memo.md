# cape: real contracts elsewhere that do our eight jobs (session 13b178, 31 December 2026)

**No find, and no near miss.** Public contracts decide "k of n" in few really different ways. Every one that can be exact here is either already in our programs or costs at least 840 more. Best new build: `miss-in.src`, 5,841.56.

## Two-of-three: the algorithms, built
Prices before rounding from check.sh; all have 0 wrong of 10,003. `-d` = #equalsData. Written by `gen.py`, not polished, no searches, no batch check. c = comparisons in an average scored run, by hand.
| File | Price | Bits | c | Where it's used | What the loop carries, what a hit does, what ends it |
|---|---|---|---|---|---|
| miss-in, -d | 5,841.56, 5,886.08 | 739, 709 | 5 | our own dual of the ones below | one allowed miss as a bool; a second miss fails; the end of the keys is success |
| down, -d | 5,966.94, 6,026.06 | 798, 768 | 4.33 | Anastasia Labs' upgradable multisig (`has_enough_signers`) | the threshold, counted down; stops at the last hit |
| count-in, -d | 6,014.11, 6,058.63 | 755, 725 | 5 | Aiken `list.count` (nearly every Aiken multisig), sundae multisig AtLeast, Splash DAO (Plutarch), SimplicityHL p2ms, Tezos generic multisig | nothing; every key adds 0 or 1, the sum is compared at the end |
| andor, -d | 6,073.70, 6,132.82 | 830, 800 | 4.33 | Ergo `AtLeast.reduce`; Miniscript's `andor(X,or(Y,Z),and(Y,Z))` | no loop: the first key decides whether the other two are joined by OR or AND |
| miss-fn, -d | 6,193.56, 6,238.08 | 804, 774 | 5 | variant of miss-in | |
| flat, -d | 6,476.05, 6,564.68 | 809, 779 | 6 | Rue's `contains` (a fold, no early stop) | one walk over all pairs, equalities added up |
| filter, -d | 6,705.55, 6,750.07 | 845, 815 | 5 | Plutarch filter, then length (WingRiders `ptryUniqueScriptTxOut`) | a list of the hits; its second element must be there |
| merge | 10,071.82 | 1,428 | | Bitcoin CHECKMULTISIG, Safe, simple-multisig, Anastasia's drop_while | two cursors over sorted lists; made exact by sorting the datum first (Rue's insertion sort) |
| count, miss | 6,317.19, 6,144.64 | 795, 779 | 5 | first drafts, member test named | |

- **Merge without the sort** is UNSAFE-asc-d (686 bits, 4,964.65). Everybody who uses it puts the sorting on whoever makes the transaction or the datum. We can't: our datum comes in any order.
- **Ours carries nothing**: a hit gives back the rest of the signers and the same search runs again. I found that nowhere outside.
- Ergo's reduce and "majority" are the same program: first two equal, else the third.

## Not usable here
| What | Who | Why not |
|---|---|---|
| list of yes/no per key, given by the spender | Chia p2_m_of_n_delegate_direct, Tezos | any redeemer must work |
| Merkle tree of members, only the signing ones revealed | Chia mips m_of_n | the same |
| membership by a stored mapping | Safe, d-xo/multi | nearest is a Value; about 458 bits by an earlier hand count (w4-0d26ba), and our size tool doesn't know #insertCoin. Not built |
| build the native k-of-n script, hash it, look for its policy in the mint | midnight-reserve-contracts | a different rule: needs a mint |
| own input or output by an index in the redeemer | Anastasia's design patterns | any redeemer must work |
| witness is the first withdrawal | Splash instant_order; Sundae and Nebula look for theirs | a different rule |

Chialisp: what I read has no way of counting beyond the table. Its member loops are plain "head equal, else go on with the rest". The optimisation page is about conditions, inlining and fewer parameters.

## UPLC-CAPE
Commit c2ac8b4, 7 December 2026. No hand-written UPLC in htlc, linear_vesting or two_party_escrow, and no multisig scenario. The smallest are Scalus: htlc 553 bytes, linear_vesting 652, two_party_escrow 1,040. The escrow entry was in r3-uplc's download already. `conv.py FILE.uplc` turns them into our notation. Bits for the same part (`parts.py`; names from outside free):
| Part | Theirs | Ours |
|---|---|---|
| signed by k | 224 | 172 |
| own input by reference | 254 | 214 |
| lower bound of the validity range | 269 (tests for a finite bound) | 147 (an infinite one fails by itself) |
Their escrow has a different rule set (mint and spend, fixed keys), so whole programs can't be compared. Its one idea, building the expected datum and comparing once, is in SKILL.md.

## Other contracts
DEX orders, marketplaces and escrows (Sundae, Splash, WingRiders, Nebula, Anastasia's direct-offer) use list.has, find, filter or an index from the redeemer. Nothing cheaper than BLOCKS.md for shop, swap, counter, owner or time-lock. I read the parts that check signers, inputs and outputs, not whole contracts, and built nothing for those seven.

## Sources
Read as code, in parts:
[UPLC-CAPE](https://github.com/IntersectMBO/UPLC-CAPE), [aicone](https://github.com/SundaeSwap-finance/aicone), [sundae-contracts](https://github.com/SundaeSwap-finance/sundae-contracts), [aiken-upgradable-multisig](https://github.com/Anastasia-Labs/aiken-upgradable-multisig), [aiken-design-patterns](https://github.com/Anastasia-Labs/aiken-design-patterns), [direct-offer](https://github.com/Anastasia-Labs/direct-offer), [splash-core](https://github.com/splashprotocol/splash-core), [WingRiders v2](https://github.com/WingRiders/dex-v2-contracts), [nebula](https://github.com/spacebudz/nebula), [midnight-reserve-contracts](https://github.com/midnightntwrk/midnight-reserve-contracts), [Assist](https://github.com/logical-mechanism/Assist), [cardumen-forge](https://github.com/rodrigoioyz/cardumen-forge), [rhystmorgan/multisig](https://github.com/rhystmorgan/multisig), [khoom](https://github.com/albertorizzi/khoom), [chia_puzzles](https://github.com/Chia-Network/chia_puzzles), [rue](https://github.com/xch-dev/rue), [circuitdao](https://github.com/circuitdao/puzzles), [Tezos generic multisig](https://github.com/murbard/smart-contracts/blob/master/multisig/michelson/generic.tz), [SimplicityHL p2ms](https://github.com/BlockstreamResearch/SimplicityHL/blob/master/examples/p2ms.simf), [Bitcoin interpreter](https://github.com/bitcoin/bitcoin/blob/master/src/script/interpreter.cpp) (its start only), [Safe](https://github.com/safe-global/safe-smart-account/blob/main/contracts/Safe.sol), [simple-multisig](https://github.com/christianlundkvist/simple-multisig), [d-xo/multi](https://github.com/d-xo/multi), [sigmastate trees.scala](https://github.com/ergoplatform/sigmastate-interpreter).
Text only: [Chialisp optimisation page](https://chialisp.com/optimization/), [The Ether Deck](https://jtriley.substack.com/p/the-ether-deck). From memory, not read: Miniscript's andor form, the matching loop of CHECKMULTISIG.

## Not covered
- Minswap v2 and the Ether Deck's Huff code: not at the addresses I tried. JPG Store and Lucid's examples: not looked at.
- Helios, OpShin, plu-ts, Pebble, JuLC multisigs: the few searches I ran gave nothing or were refused, so this says little. No public multisig in raw .uplc turned up.
- Vesting, HTLC and counter contracts outside UPLC-CAPE: not read (Anastasia's linear-vesting was downloaded only). The search went mostly into multisig.
- Algorand: only a search through PyTeal's Python files, nothing found.
- No searches (moves.sh and the like) on any build here: the nearest is 841 above the live price.

## What would have to change
Nothing here is near. A public trick would have to give UNSAFE-asc-d its one bit of memory for 1 bit and 35 to run; nobody outside solves that, they all require sorted input.
