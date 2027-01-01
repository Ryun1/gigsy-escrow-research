# counter-A, read by logic: CLEAR
sha256 a2178ffb5815fce5fa42971db18e95b2cdacd47a491bda816d50a098d7cf4c74 (hex text, no newline). The .hex is the .src: two encoders give the same bytes.

## The program with names
    open k x        = case unConstrData x of (_, fields) -> case fields of (h : t) -> k h t        (no branch for no fields)
    scan key V _ k  = go, where go l = case l of
        (x : rest) -> open (\a t -> if key == a then (case V of (v : vs) -> k v vs) t rest else go rest)  on x
        []         -> case k of (w : ws) -> if w == VALUE then headList ws else error
                      VALUE = case V of (v : vs) -> chooseList (tail of redeemers) v vs
    W               = open scan
    main ctx        = open (open body) ctx                     -- body ins T q
    body ins T q    = (case tailList q of (info : []) -> W info []) (open found) (unListData ins)
    found n _ _ r _ = case (unIData (first field of (S (\_ _ -> S) outputs)) - unIData n) of 0 -> error; 1 -> unit
        S = case r of (own : []) -> W own [];   outputs = unListData (second of T)

## An accepted transaction
1. ctx = Constr 0 [tx, redeemer, info]. `open (open body)` gives `open body` tx and leaves q = [redeemer, info] waiting. That gives body ins T, then q. T = [refins, outputs, fee, mint, certs, wdrl, range, sigs, redeemers, ..].
2. tailList q = [info]; case gives W info []. info = Constr 1 [ref, Just d], so scan has key = ref, V = [Just d], `_` = [], then k = open found, l = inputs.
3. A coin that isn't ours: `(\_ [z z])` drops [output], goes on with the rest. Our coin: case V k = open found (Just d) [] = found d [] and then []. Then t = [own output] and rest. found's five arguments are d, [] (after d in Just), [] (V's tail), [own output], the other inputs. Exactly five, nothing left.
4. S = W own []: key = own address, V = [value, datum, refscript], waiting for k and l.
5. S (\_ _ -> S) outputs. An output elsewhere is skipped. First match: k value [datum, refscript] = S, applied to t = [value', datum', refscript'] and rest. So the same scan goes on with k = that list, a constant.
6. End of outputs: case k: w = value', ws = [datum', refscript']. One redeemer: chooseList [] value [datum, refscript] = value. Equal: headList ws = datum'.
7. unConstrData datum' = (2, [I c']); headList gives I c'; c' - c = 1, branch 1, unit.

## Every check, and where its violation dies
| check | step | what it gets |
|---|---|---|
| spend only | `case k` at the end of the inputs | k = `open found`, a function. No other use has a key equal to an input reference (Constr 0 [bytes 32, I]): mint has bytes; certificate and proposal an I; withdrawal a credential with one field; vote a voter with one field. Certificate and proposal have a non-empty V, so there the type of the key alone decides; for the other three `case V` on [] would fail too |
| datum present | `case fields` in open, on Nothing = Constr 1 [] | an empty list, one branch |
| datum a number | `unIData n` | Constr, List, Map or Bytes |
| one redeemer | `equalsData w ..` | second argument is the list [datum, refscript], not Data. The redeemers can't be an empty map in a spend |
| own input by reference | equalsData on whole references | references are unique and ours is always there |
| no output there | `case k` at the end of the outputs | k = `\_ _ S`, a function |
| two or more there | `case V k` at the second match | the constant list [value', datum', refscript'] applied to a value. Whatever the first or second holds, and before any third |
| whole address | equalsData on the address with its staking half | other stake: not a match, so "no output" |
| value equal | equalsData false, branch 0 | the error term |
| datum hash | `unIData` | Bytes |
| no datum | `headList` | empty list (Constr 0 []) |
| number in a record, list, map | `unIData` | Constr, List, Map |
| count + 1 | case on c' - c | 0: the error term. Negative, or 2 and more: no such branch, also past 64 bits |

The datum's tag is never looked at. That is safe because only tag 2 can hold an I: tag 1 always holds bytes, tag 0 has no fields.

## Could a wrong transaction leave the right shape?
- k changes only once, from function to list. Zero matches end on a function, two or more apply a list. No third way.
- The redeemer is dropped by tailList unopened, so its shape can't matter. info comes from the ledger.
- chooseList picks `value` only for exactly one redeemer. Otherwise a list meets equalsData, never an equal Data.
- Own address and value are only compared whole, never opened, so an odd one is no help.
- The result is `unit` or nothing.

## Could it refuse a right one?
Inputs and outputs that aren't ours are opened only as far as the first field, and all have fields. Reference scripts are never read. A hash-only own coin works: the datum comes from info. Subtraction has no size limit. Cost: never above 0.79 of the reference in what was run.

## Runs
trace.py: own small machine that names the failing step, lab/r2/engine.py, and the reference (counter/ours.hex, run only, not read). 4,613 contexts: 613 aimed, 4,000 random from a copy of attack.py's counter generator; 1,657 allowed, 0 differences. scalus.mjs: the same contexts on the judge's machine, 0 differences, nothing thrown.
Not run: a real Cardano node. The four failures by wrong type (case on a function, applying a list, equalsData on a list, unIData on non-numbers) are errors there by the Plutus rules as I know them, not by a test of mine. The random part shares its generator with other checks, so it is not independent.
