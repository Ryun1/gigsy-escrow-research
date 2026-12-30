# Designer b: report (29 Dec 2026, 20:26 UTC)

All prices, bits and steps under "Programs" are measured with tool.sh. "Sums" are paper estimates in bits.
"verify" = tool.sh verify, every line ok. "fast" = tool.sh fast, 0 of 143,416 wrong. `*.m` are the same
programs in my own shorthand ({ } close brackets for me); the `.src` files are what was priced.

## Programs
| file | price | bytes | bits | steps | tests | shape |
|---|---|---|---|---|---|---|
| c6a | 11,503 | 199 | 1573 | 301 | verify | leftovers, constant [NoDatum, None] |
| c5 | 11,511 | 194 | 1535 | 332 | verify | leftovers, "closed" flag as None |
| g2 | 11,547 | 200 | 1583 | 301 | verify | c6, split on the tag, the field list waits |
| c4 / c3 | 11,614 / 11,649 | 196 / 202 | 1551 / 1596 | 333 / 302 | fast | c5 / c6 before the map tail moved |
| g1 | 11,760 | 199 | 1569 | 335 | verify | payment search outermost, lock search returns the value |
| c2 / c1 | 11,838 / 11,847 | 206 / 201 | 1631 / 1588 | 305 / 336 | fast | first leftover versions |
| b4 | 12,007 | 204 | 1608 | 339 | verify | a hit is unit; the lock test contains the payment search |
| b5 / b3 | 12,043 / 12,051 | 210 / 205 | 1657 / 1618 | 308 / 339 | fast | b4 with the constant / b4 with a hit of true |
| b2 / b1 | 12,210 / 12,246 | 208 / 214 | 1646 / 1693 | 344 / 313 | verify / fast | searches take a continuation |
| a2 | 12,702 | 221 | 1747 | 325 | verify | helpers fields + first, everything bound by case |
| a3 | 12,746 | 220 | 1739 | 336 | fast | a2 with continuations |
| a1 | 13,013 | 217 | 1714 | 389 | fast | refund first; helpers fields, first, second |
c5w, c6*, d*, e2 are layout variants of c5/c6 (11,503 to 11,547, all fast 0 wrong).
UNSAFE-a1 lets through `Constr 2 [winner, datum]`; UNSAFE-e1 (`case` on unit with two branches) refuses good awards.

## Organisations (a and b were started from zero; c keeps b's opener and changes what a search returns; g1, g2 vary c)
- **a, from the refund.** fields/first/second helpers. The refund opens range > lower; that leaves the "closed" flag
  list, always [Constr 1 []], which is the award's [None]. Sums: helpers 330, path 212, award 760, refund 180.
- **b, from the opener.** One opener V f d = f first rest, used point-free: [V [V f]] opens a thing in a thing and the
  outer tail just waits. The program is [V [V ..]] itself, so the context has no name. Sums: V 87, search 190, path 290.
- **c, from the result of a search.** A hit returns the identity, so a search returns whatever waits for it:
  - signers: the rest of the transaction waits, so the search hands back [redeemers ..];
  - payment: the redeemers map's tail waits (from `case` on the map); [] reads as "hit" in the lock search above it;
  - lock: the redeemer's own tail waits (from `case fields`), and comes back as the award's answer.
  The refund answers with its tag. One ending `(case answer error unit)` accepts [] or 1 and nothing else, so it
  proves "one field", and "tag is 1" for the refund, for one shared price.
- **g1, from the payment.** The payment search is outermost; the lock search is a subexpression of the payment. Its
  test returns `(constr 1 value-list)`: `case` reads that as the hit branch and feeds the list to the identity.
- **g2, from the tag.** `case tag` first, the field list waits; the refund ends in a bare #nullList that eats it.

## Why the free proofs hold
- c5: tag 0 and credential tag 0: the payment is Constr tag [.., Constr credtag [], None], compared with a real output;
  the [] there is the tail of the ledger's one-field datum slot, not a redeemer piece, so no hash or datum fits.
- c6/c6a: the credential tag has its own `case`; the output tag proves the redeemer's.
- A non-empty map tail sends the lock search on to the other inputs. References are unique, so it runs off the end.
- Certifying: own reference is an integer, so an award finds no input; a refund finds no deadline. Same as published.

## Learned
- Measured: opening the range for both paths costs about 31 steps and saves about 40 bits: a tie in every family.
- Measured: b4 to c6a, about 500 lovelace, came only from choosing what a search returns.
- Estimated ties or losses, not built: a list-head opener (-2 bits, +9 steps), a double opener (-4 bits, +6 or more
  steps), an own loop for inputs (+80 bits, -13 steps), an opener that also passes the tag (+60 against 32 bits),
  two waiting arguments per hit (+15 bits).
- Dearest parts of c6a, estimated: winner's key checks about 1,400; path to datum about 940; payment and constant 2,450.
- c6a needs 6 bits less for the next byte, c5 8 bits (estimated from the padding).
- Seen but not used: memory notes in my context with prices, "11,038 layout near its floor" and "clean-room agent won".
