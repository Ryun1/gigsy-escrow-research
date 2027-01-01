#!/bin/bash
# the planner in every mode, each through the shared slots: MODE = which helpers are named; the last case in six places
cd "$(dirname "$0")"; P=../../../../.venv/bin/python
for m in inline snd first snd-first; do
  perl -e 'alarm 3000; exec @ARGV' ../slot.sh perl -e 'alarm 535; exec @ARGV' $P glue4.py 30 glue4-$m 6316.1 $m after nils3 nils2 nil1 more dl > glue4-$m.log 2>&1
done
