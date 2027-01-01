#!/bin/bash
# best whole program for each opener that isn't J, and with the transaction opened late
P=../../../../.venv/bin/python
while IFS='|' read n o r; do $P only.py $o -- name=only-$n $r > o-$n.txt; head -1 o-$n.txt | cut -c1-260; grep -E "^ ?[0-2] " o-$n.txt; done <<'L'
drop|opener=drop|set=opener:drop set=who:pair+o room=390 cut=120
late|tx=late|set=tx:late set=work:hit set=pick:state set=place:out room=420 cut=100
none|opener=none|set=opener:none set=ctx:drop set=tx:drop set=who:W:pair set=elem:drop set=option:late room=440 cut=100
all|opener=all|set=opener:all set=option:late room=580 cut=60
L
