# Q66: clean-room designer b2 (refund first, then the award that shares most with it)

Best EXACT award: **12,417** (216 bytes, 1,707 bits, 311 steps, refund 11,085), `candidates/r2-blind-b2/g4.src`.
Full kit: 0 differences on 440,544 transactions (42,658 allowed). Official judge: SAFE on 50,789.
This does not reach the known 11,150. I found no near-miss that would.

## Clean-room breach, to weigh when using this result
At about 23:45 UTC a too-broad `cat b*.output` printed logs of other agents' background tasks. I saw prices, file names and
tracebacks (for example `r2-blind-a2/d8.src` at 12,490), partly cut off, but no program source. All the shapes below were already
designed, and the best price (12,417) had already been measured. g4 is a re-ordering of g2 written before the logs were printed.
I used nothing from the logs. I also ran only `fast.sh` in `candidates/x0/fast`, as the coordinator allowed.

## Shapes built (all EXACT, 0 differences)
| Shape | File | Award | Checked with |
|---|---|---|---|
| G: one search with a "view" function, id for signers and outputs, N for inputs | g4.src | 12,417 | full, judge |
| same, id passed at each call | g2.src | 12,417 | full, judge |
| same, separate checks for the empty lists | g1.src | 12,549 | quick, fast |
| W: one search taking a predicate, outputs searched inside the input predicate | w2.src | 12,646 | full, judge |
| W returning unit | w3.src | 12,660 | quick, fast |
| H: equality search for signers and outputs, separate loop for the inputs | h1.src | 12,755 | full, judge |

Sketched and counted but not built: a flattened input list (+70 bits), an array of transaction fields (+50), a path walker (~0),
a second helper that opens Data directly (+7 and more steps), None taken from the lower bound's closure (-8 bits, +45 steps).

## The best program
- `N list` = fields of the constructor at the head of a list. Nine uses: purpose, datum (2), transaction, winner, found output, start time (3).
- `G f x list` walks the list until the head of `f list` equals `x`, and returns what follows. With `f = N` it finds the lock's input
  by reference and returns its output. With the identity (bound once as `H`) it finds the signer and the payment.
- Refund: `(case (start <= deadline) rf)`, where `rf` is the redeemer's field list. Award ends by returning the rest of its
  redeemer's fields. One shared `(case RESULT error unit)` then proves "no extra fields" for both. That saved 21 bits.
- The payment is built with the tag of the winner's *credential* as its constructor number. Real outputs are always Constr 0,
  so a script winner never matches, and no separate check is needed. Safe because the redeemer's tag is checked by the dispatch.
- NoDatum and None come from one constant, a definite-length list (7 bytes, not 8).

## What I learned
- The three ways of sharing the searches are within about 340 lovelace. Fewer bits cost more steps nearly one for one:
  a step is worth 1.26 bits, and equalsData alone is about 580 lovelace.
- Using the redeemer's tag for NoDatum's constructor and the credential's tag for the output is unsafe: `Constr 1 [winner, h]`
  would match an output that carries datum hash h. The same holds with the two swapped.
- Budget: `slope.py` compares growth with the reference. Per input and per output this program grows more slowly. Per signer
  a refund grows by 2,233 mem against 2,166, so it would cost more only past about 420 signers. Each signer needs a signature of
  about 100 bytes, and a transaction holds 16 KB, so the chain can't produce that.
- `mut.py` tried all 24,159 single edits of g4 (replace, delete, swap or inline a piece) and found no equal or cheaper program,
  so any further saving needs a different structure. Allowing 9 bits of slack was too slow: 9,852 edits in 276 s, 22 equal programs.
- 4 bits less would save another byte (1,707 now, 1,703 needed). I did not find them.

No run rows were written with `ar measure`. The entry is left open.
