#!/bin/bash
# mv.sh LEVEL FILE.src SECS [moves options]: moves.sh through the slot, log beside the file
cd /Users/xxxx/auto-research/gigsy-escrow-research; H=candidates/c3/x-398a15/census; l=$1; f=$2; s=$3; shift 3
candidates/c3/x-398a15/slot.sh lab/c3/moves.sh $l $H/$f $s 40 "$@" > $H/${f%.src}.moves 2>&1; tail -3 $H/${f%.src}.moves | cut -c1-1200
