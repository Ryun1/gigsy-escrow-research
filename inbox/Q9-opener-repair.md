# Q9: repairing the opener basin

Refuted: best repaired design is 13,201 hash-only (`candidates/q9-opener/c3.src`) and 13,472 exact (`c3x.src`), against 12,856 and
13,157. Local prices; not run through the official judge, because both lose.

Even unsafe, `candidates/opener/best.src` costs 12,904: 16 bits fewer than 217 but about 20 more steps. It reads the search's mode from
the datum's tag and leftover fields, which the locker controls. The cheapest mode the locker can't set costs about 64 bits, and the
result is close to 217's `find k v c`.

Trap for exact designs: if the winner check compares the credential one field deep against a built credential, `datum` must not be the
underpaid marker. An award naming the lock's own datum then passes unpaid. `candidates/lead-b/datumwinner.py` tests this (11,040
cases): the bad version shows 162 differences; 217, `exact-listdata.src`, `exact217-best.src` and `exact-red.src` show 0.
