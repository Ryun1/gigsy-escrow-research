#!/bin/bash
# the other starts: purpose as a value, loop that opens the rest, #dropList opener, #sndPair opener
P=../../../../.venv/bin/python
while IFS='|' read n r; do $P solve.py name=$n room=90 cut=120 $r > s-$n.txt; head -1 s-$n.txt | cut -c1-300; grep -E "^ ?[0-2] " s-$n.txt; tail -1 s-$n.txt; done <<'L'
head|set=ilist:head
rest-open|set=ilist:head set=elem:rest-open set=work:number set=pick:end-number set=eq:ka
drop|set=opener:drop set=who:pair+o
snd|set=opener:snd
L
