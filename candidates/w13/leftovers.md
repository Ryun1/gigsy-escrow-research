# Leftovers: values with a guaranteed shape (W13, Q94)

Evaluator behind the OBSERVED column: `candidates/w13/watch.py FILE [N]` (runs the program on x10's witnesses and an even spread of the kit's stored transactions; raw output `obs-11038.txt`, `obs-e1.txt`; 0 answers unlike the reference).
Marks. **G** guaranteed at this point on every transaction the chain can make. **G\*** guaranteed only for spends: a certificate run can get there with another value, but such a run fails elsewhere (reason in the row). **A** guaranteed only once a later or sibling check has passed (named). **H** true on honest transactions only: (a) column. **OBS** only seen, don't use.
Why: L = ledger, C = an earlier check in the program, T = types (follows from how the value was made).
"Rejected" = what `case V error unit` does with V: it lets out only [] (any element type), true, 1 and `Constr 1 []`-valued machine constrs; every other value fails.

## Part 1. base-11038.src
Names as in the file; repeated `_` are numbered: u1 (third argument beside own), u2 u3 (beside poster), e1 (first map entry), v1 v2 v3 (beside s), hu (`_` in helpers).

### Points in order (each row holds from this point inwards)
| Point | Value | Guarantee | Why | Rejected by last case? | Used by |
|---|---|---|---|---|---|
| start | `search`, `open` | functions; `[open k]` and `[search t]` are functions of one argument | T | yes | both |
| `\ ins txr cr` | ins | G Data list, never empty, distinct references | L | yes (Data) | award |
| | txr | G list, exactly 15: reference inputs, outputs, fee, mint, certificates, withdrawals, range, signers, redeemers, datums, id, votes, proposals, treasury, donation | L | yes (non-empty) | both, but only the award after `dropList 6` |
| | cr | G list, exactly 2: [redeemer, purpose] | L | yes | spent at once |
| `\ red more` | red | nothing: any Data (hostile). H tag 0 with 1 field, or `Constr 1 []` | - | yes (Data) | both |
| | more | G list, exactly 1: [purpose] | L | yes | spent at once |
| waiting after `[open ..]` on purpose | [] | **G []**: tail of `more`. Arrives as u1 | L | NO, accepted | nobody: free [] |
| `\ own opt u1` | own | G* `Constr 0 [id, index]` (a reference). A certificate or proposal run gives an integer: it matches no input, so an award fails there; a refund fails since dl = [] | L | yes (Data) | award |
| | opt | G* list, exactly 1 once `case opt` passes: `[Constr 0 [datum]]` once C runs. Mint, withdraw, vote: [] and fails | L | yes (non-empty) | spent at once |
| | u1 | **G []** for every purpose | L | NO | nobody |
| `\ poster dl u2 u3` | poster | nothing at first (any Data). C once the signer search hits: 28 bytes, `B` | C | yes (Data) | both |
| | dl | nothing: list of any length and content, [] possible. Its head is an integer only once a refund read it | - | **NO if []**: known trap | refund only |
| | u2 | **G\* []**: rest of `Some [datum]`. A certificate gives the rest of its fields; that run fails (own is an integer / dl = []) | L | NO | nobody |
| | u3 | **G []** for every purpose: tail of a one-element or two-field opt | L | NO | nobody |
| `case [dropList 6 txr]`, `\ range g` | range | G `Constr 0 [lower, upper]`; lower = `Constr 0 [bound, Constr 1 []]` | L | **yes (Data)** | refund only: already the last waiting argument |
| | g | G list, exactly 8, head = signers (Data list, may be empty), then the redeemers map (Data map, never empty) | L | yes (non-empty) | both, once |
| signer search, when it hits | waiting tail of g | G list, exactly 7, head = redeemers map | L | - | eaten by headList |
| `\ e1`, map opened | e1 | G a pair (purpose Data, redeemer Data). Its purpose is own only if we are first | L | yes (a pair fails at a two-branch case) | nobody |
| | waiting: rest | list of PAIRS, any length (H award: []). As a list of pairs it can't go into constrData or mkCons with Data, even when empty | L, T | [] accepted | award (must be []) |
| | waiting: range | as above | | | |
| `\ tag fields` | tag | int >= 0. 0 in branch 0, 1 in branch 1 | T, C | 1 accepted, 0 and others rejected | spent |
| | fields | any Data list. H award: 1 long; H refund: [] | - | accepted if [] | both |
| `case tag` branch 0, `\ w` | tag | G 0 | C | yes | free 0 (18-bit integer), var costs 12 |
| | w | any Data | - | yes (Data) | award |
| | waiting: extra | any Data list (H []) | - | [] accepted | award (must be []) |
| | waiting: rest, range | as above | | | |
| `\ hu #headList` on w | waiting | fields of w: any list. A (payment found): 2 long: [credential, stake] | L | - | eaten |
| `\ kt` | kt | int. **A 0** once the payment is found (ledger outputs are `Constr 0`) | L+C | yes once 0 | once |
| | waiting: key fields | any list. A (payment found): exactly 1 long, a 28-byte key hash, so its tail is A [] | L+C | - | eaten by headList |
| payment tail | `[NoDatum, None]` | constant | - | yes | once |
| value step, `\ hu #headList` | waiting | G list, exactly 3: [value, datum slot, script slot] of our own lock. datum slot is never NoDatum (we have a datum); script slot is NOT always None | L | - | eaten |
| `\ r res` (input test) | r | G reference, unequal to all other r | L | yes | once |
| | res | G list, exactly 1: [output] | L | yes (non-empty) | once |
| | hit | r = own; `case EQ` false leaves nothing over | C | | |
| `case txr (\ hu ..)` | hu | G Data list (reference inputs), may be empty Data, never the machine [] | L | yes (Data) | nobody |
| | waiting | G list, exactly 14, head = outputs | L | - | eaten |
| award end, `#chooseList` | waiting: extra, rest, range | as above | | | |
| refund, `\ rest` | rest | any list of pairs, may be longer than 0 (several refunds): never check it | L | - | nobody |
| `\ s v1 v2 v3` | s | G integer Data (a finite start) | L | yes | refund |
| | v1 | **G []**: rest of `Finite [time]` | L | NO | nobody |
| | v2 | **G [None]** = `[Constr 1 []]`: the start's closure | L | yes (non-empty) | nobody |
| | v3 | G list, exactly 1: [upper bound] | L | yes | nobody |
| refund end | fields | must be [] | | accepted if [] | |
| `error` branch of the last case | waiting | head and tail of whatever non-empty list came out | T | | |
| `unit` branch | tag, fields | out of scope; u1 u2 u3 still in scope, all [] | L | | |
| `search`, body | raw | Data list for signers, inputs, outputs; an EMPTY list is possible for signers and outputs only | L | yes | |
| `\ s h t`, hit (branch 1) | t | nothing, any length. s and `[s s]` are functions, h Data | - | [] accepted | nobody: t is lost on a hit |
| `open`, `\ hu fs` | hu | the tag, unread and unchecked. G 0 for ctx, tx, own reference, inputs, outputs, addresses, range, lower bound. G 1 for the purpose (a spend) and for the start's bound (Finite). Not guaranteed for the datum or the redeemer | L | | nobody |

### Always equal
- u1 = u2 = u3 = v1 = [] of Data (u2 only for spends). They can stand anywhere an empty DATA list is wanted; not for an empty list of pairs.
- own = r at the hit. e1 is not our own entry unless the map has one entry; then (award, A) e1 = (`Constr 1 [own]`, red). That is a second, dearer source of own and red.
- `head of v2` = None = the refund's redeemer when it is good = the stake part of an address without stake (that one OBS only).

### (a) [] on honest transactions, not guaranteed: what a check costs
| Value | When not [] | Cheapest check |
|---|---|---|
| extra (award) | hostile redeemer | first argument of the waiting `#chooseList`: 0 beyond the 19 it shares with rest. Field list of NoDatum: 4 (binder), only if the tag in front is proved 0 or the list is a known []. Alone: `case extra error X` 23 |
| rest (award) | another script runs | shares `#chooseList`; or `#tailList` on the whole map 15; or the last step itself, 12 + 4 |
| fields (refund) | hostile redeemer | returned to the last step: 12, needs tag = 1 from `case tag` |
| tail of key fields | never, once the payment is found | none needed (A) |
| tail of dl | an extra datum field | must NOT be checked: the reference accepts it |
| dl | never honest | must NOT be checked on an award |
| reference inputs, mint, certificates, withdrawals, datums, votes, proposals | many good transactions | must NOT be checked. Data anyway, not machine lists |

### (b) Values the last case always rejects: stand-ins for `(\ _ error)` (12 with its app)
In scope at the award's end: ins, txr, red, own, opt, poster, range, g, e1, w, search, open: 12 by name. Not safe: dl, u1, u2, u3, extra, fields (when it could be []), rest, tag if it could be 1.
Free only if it is already waiting: today that's range (11,038) and bnd (e1). kt is rejected too once the payment is found (0), but not before.

### (c) Values only one branch uses
| Only the refund | Only the award |
|---|---|
| range (used), dl (UNSAFE as the rejected value: [] when the datum has one field), v1 v2 v3 | ins, own, txr after `dropList 6`, w, extra, rest (the refund throws it away: 4) |

Traps already checked against each G row: negative deadline, extra datum fields, several redeemers, no start time (bound = `Constr 0 []`, fails), stored script on the lock, native-script inputs, certificate, withdrawal, vote and proposal runs.

## Part 2. e1.src (only the rows that differ)
| Point | Value | Guarantee | Why | Rejected by last case? | Used by |
|---|---|---|---|---|---|
| `\ poster dl nil u3` | nil | G* [] (= u2 above). A certificate can make it non-empty; the run fails at own | L | NO | award, as the fields of NoDatum |
| | u3 | G [] (all purposes). So u3 and u1 are both safer choices than nil, at the same price | L | NO | nobody |
| `\ bnd closed u4 g` | bnd | G `Constr 0 []` (no start) or `Constr 1 [time]`. Never `Constr 2` | L | yes (Data) | refund; the last waiting argument |
| | closed | **G [None]** = `[Constr 1 []]` on every path | L | yes (non-empty) | award |
| | u4 | G list, exactly 1: [upper bound] | L | yes | nobody |
| | g | G as before, 8 long | L | yes | both |
| `\ tag fields` | tag | int >= 0; no branch on it: the award proves it 0 by the payment's datum slot `Constr tag []` | L+C | | both |
| | fields | award: non-empty. Refund: C [] (branch 1 of `case fields`) | C | accepted, [] | choice only |
| `\ w`, waiting | extra, rest, bnd | as Part 1, with bnd for range | | | `#chooseList` |
| `\ kt` | kt | A 0 once the payment is found; then tag is A 0 too: `Constr 1 []` and `Constr 2 []` are no datum slots a ledger output can have | L+C | | once |
| refund `\ rest` | waiting: bnd | | | | `open` |
| `\ s v1` | v1 | G [] | L | NO | nobody |
| refund end | tag | must be 1 | | accepted if 1 | |

Fact used: a ledger output's datum slot is `Constr 0 []`, `Constr 1 [hash]` or `Constr 2 [datum]`, so `Constr n []` can only match with n = 0, whatever list proved to be [] supplies the fields.

### Waiting order, for a machine
11,038 award end: `#chooseList` ~ extra ~ rest ~ range, inside `case . error unit`. Refund: `\ rest` ~ range. Nothing else waits; u1, u2, u3 are named and thrown away (4 bits each).
e1: the same with bnd. Without their binders, dl u2 u3 would wait OUTSIDE the last case, in that order, on both paths, then u1.

### e1 rows against the run (obs-e1.txt: 1,380 runs, 0 answers unlike the reference; finished before the pause)
| Row | Seen | Verdict |
|---|---|---|
| closed = [None] | 1,330 of 1,330 visits | agrees |
| u4 one element, u3 = [], u1 = [] | every visit | agrees |
| nil = [] | 1,319 of 1,330: NOT [] in 11 (certificate runs), 2 of them past the signer search | agrees with G*: true for spends only. u3 has no exception |
| bnd | `Constr 1 [t]` 803, `Constr 0 []` 527 | agrees |
| extra, rest at `#chooseList` | both also non-empty | not guaranteed, as stated |
| kt, tag at `#chooseList` (payment found) | tag 0 in 125 of 125 | agrees with A |
| refund's `fields` = [] and v1 = [] | equal in 131 of 131 | agrees (C and L) |
| refund's tag | 0, 1, 2, 3 | not guaranteed: must be returned |

### One more leftover, H only
With no start time the lower bound's fields are exactly `[Constr 0 [], Constr 1 []]`, the same Data as `[NoDatum, None]`. Awards WITH a start are allowed, and there the first element is `Constr 1 [time]`. So it can't be used; only its tail is guaranteed.

### Consumers seen in rival programs
| Program | Consumer | Eats |
|---|---|---|
| ramosn 11,116 | award ends in bare `#tailList` | the whole redeemers map, waiting unopened |
| | `case extra error X` | extra, 23 bits |
| | `case kt X` | credential tag, 18 bits |
| angerman 11,119 | `[#constrData tag extra]` with tag also the payment's constructor | tag and extra |
| | `#dropList` on the opened credential | kt, 15 bits |

**Warning on `case [unConstrData X] #dropList`:** a non-empty result proves only that X has more fields than its tag. On the credential that's enough (once the payment is found it has exactly one field). On the redeemer it is NOT: `Constr 1 [junk, winner]` leaves [winner]. Never use it to prove the redeemer's tag without another check on the number of fields.
