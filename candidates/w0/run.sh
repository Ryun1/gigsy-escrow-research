#!/bin/sh
# candidates/w0/run.sh price|fast|check|full|judge|cpu ARGS..   from the repo root
c=$1; shift; P=.venv/bin/python; S="$P candidates/w0/slot.py"
case $c in
  price) exec nice -n 5 $P lab/r2/price.py round2 "$@";;
  fast) exec $S sh candidates/x0/fast/fast.sh "$@";;
  check|full|judge) exec sh candidates/y0/run.sh $c "$@";;
  cpu) exec $S "$@";;
  *) echo "price|fast|check|full|judge|cpu"; exit 2;;
esac
