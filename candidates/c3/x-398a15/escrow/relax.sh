#!/bin/bash
# one slot: first the planner with other helpers named, then what each proof costs
cd "$(dirname "$0")"; P=../../../../.venv/bin/python
for m in snd first snd-first; do $P glue4.py 30 glue4-$m 6316.1 $m after nils3 nils2 nil1 more dl > glue4-$m.log 2>&1; done
for w in "K" "T" "exok" "tail" "fs" "exok tail" "K T" "K T exok tail fs"; do WITHOUT="$w" $P relax.py; done
