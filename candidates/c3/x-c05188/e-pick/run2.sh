#!/bin/bash
# run2.sh NAME..   the solver from the named starts. The base is d6b, or two-a with the word twoa. far and twofar are the controls.
cd "$(dirname "$0")"; P=../../../../.venv/bin/python
for w in "$@"; do while IFS='|' read n r; do [ "$n" = "$w" ] && $P solve.py name=$n $r > s-$n.txt 2>&1; done <<L
d6|room=70 cut=130 table
far|room=40 cut=60 set=map:list-case set=winner:o set=start:o set=eqname:yes set=cname:yes set=names:NH set=infov:value set=value:tail set=mkname:yes
least|room=60 run=0.001 cut=130
ties|room=30 cut=70 ties
two|twoa room=70 cut=130 table
twofar|twoa room=40 cut=60 set=frame:swap set=map:tail set=winner:pair set=eqname:yes set=cname:yes set=names:NH set=infov:value
drop|room=60 cut=120 set=opener:drop set=info:head
straight|room=60 cut=120 set=opener:drop set=info:straight set=ours:more
bool|room=60 cut=120 set=value:nest set=loop:bool set=names:N
fs|room=60 cut=120 set=winner:fsplain set=names:N
shut|room=60 cut=120 set=bound:shut-const set=names:FN
twobool|twoa room=60 cut=120 set=value:nest set=loop:bool set=names:N
ift|room=70 cut=130 set=frame:ift-constr set=map:m
L
done
