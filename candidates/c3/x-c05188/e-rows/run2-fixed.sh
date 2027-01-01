#!/bin/bash
# the solver from each start; each line is well under a minute
cd "$(dirname "$0")"; P=../../../../.venv/bin/python
while IFS='|' read n r; do $P solve-fixed.py name=x$n room=60 $r > x-$n.txt; done <<'L'
old|old cut=200
now|cut=200 table
far|cut=250 set=refund:whole set=eqname:yes set=cname:yes set=winner:o set=names:NH set=value:inside set=infov:value set=dl:case set=start:first
drop|cut=150 set=opener:drop set=info:each
drop-snd|cut=150 set=opener:drop set=info:snd
least|cut=130 run=0.001 room=40
fs|cut=150 set=winner:fs set=names:N
each|cut=150 set=bound:each set=names:FN
shut|cut=150 set=bound:shut-const set=names:FN
second|cut=150 set=datum:named set=names:N set=eqname:yes
L
