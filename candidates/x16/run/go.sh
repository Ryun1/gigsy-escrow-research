#!/bin/sh
# go.sh LOG PROGRAM ARGS..: one region search of ../PROGRAM.tok with its own copy of the sharp cases
cd "$(dirname "$0")"; l=$1; p=$2; shift 2; cp ../$p.sharp $l.sharp; nice -n 12 ../refill22 cases/q7.txt ../$p.tok --sharp $l.sharp --keep 40 --tag $l "$@" > $l.log 2>&1 || echo "FAILED $l"
