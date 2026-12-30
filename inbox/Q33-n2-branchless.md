# Q33 (n2-branchless): award and refund run the same code on different data

Verdict: refuted. Best new exact file 13,090; the base (based on ramosn's entry, 13,002) stays cheaper. Files: `candidates/n2-branchless/`.
Files named `ram-*` are based on ramosn's entry (credit: ramosn). `sweep.py`, `sweep2.py` and `ram.py` write the sources.

## A. The refund is the payout test applied to the datum (new shape, safe, exact)
Output and datum both hold their number at field 1. The payout key `k = \o (case [funded [rd [f1 o]]] ctx [f0 o])` runs on outputs for an
award and once on the datum for a refund. The tag picks the reader `rd` (lovelace or `unIData`) and the left operand (the lock's value or the
range start). Good refund: `start <= deadline` is false, so k returns the marker `ctx`, which `f0` opens to something that is never the
poster's credential. Bad refund: k returns the poster's key bytes and `f0` fails. No tag test is left in the dispatch: a wrong tag or
field count makes `unValueData`, `unIData` or `case` fail. An infinite range fails only in a refund.

| file | award | bits | run time | note |
|---|---|---|---|---|
| lead-b/zero-best | 13,135 | 1767 | 3,323 | old base |
| k-on-datum-best | 13,136 | 1751 | 3,412 | 16 bits less, 89 lovelace more run time |
| seed-yunit10let | 13,147 | 1743 | 3,467 | context opened through f0 |
| seed-yunit01let | 13,239 | 1729 | 3,603 | lock search inside k: safe because a refund also runs k, but repeated per output |
| ram-e1-datum | 13,390 | 1806 | 3,358 | same shape on ramosn's design: +56 bits |

On f0/f1 it wins 16 bits by sharing `<=`, `unIData`, `f1`, `datum` and one `unValueData`. ramosn's design already opens the datum and has no f0/f1,
so the second reader and the operand choice cost more than the shared parts.

## B. Dispatch changes on ramosn's design (1750 bits)
| file | award | bits | quick diffs | note |
|---|---|---|---|---|
| UNSAFE-ram-d1-direct | 12,958 | 1742 | 10 | tag picks `[eq [cred ..]]` or `(\_ TIME)`; no fallback value. Hole: Refund with an extra field passes |
| ram-d2-direct-closed | 13,090 | 1766 | 0 | d1 with `(case fields error TIME)`, +24 |
| ram-d3-fused | 13,148 | 1774 | 0 | one `cred` serves both operators; tag still needed on the list |
| ram-d6-typed-data | 13,199 | 1782 | 0 | fields pick search or `dl`, tag picks the operator; each operator opens only its own kind of data |
| ram-e1-datum | 13,390 | 1806 | 0 | shape A |

Constr 0 [] is refused by d1, d2, d3, d6 and e1. d1 needs the refund's "no fields" check for 1 bit or less to stay at 12,958
(1743 is the last size at 220 bytes). The cheapest closing found is 24 bits. A repair search of about 5 minutes on d1 found nothing.

## Why the dispatch does not shrink
Tag and field count are two facts, so two case nodes. In the base every wrong mix is already a type error, and its only waste is the
fallback value (13 bits). Removing it loses the refund's field check, which costs more than 13 bits by every route tried.
A fallback must be Data, so nothing is shorter than a 12-bit variable.

## Lead
`lead-b/ram2-best.src` (13,036, 1736 bits) is ONE bit above a byte edge: 1735 bits at the same run time is 12,992. Not found here; its first
bytestring pad is already the minimum.
