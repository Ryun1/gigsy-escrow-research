#!/bin/bash
# late.sh: runs the full check on the finds as soon as slot.sh allows it; gives up after 50 minutes
cd /Users/xxxx/auto-research/gigsy-escrow-research; F=candidates/c3/x-f4d10f/facts
one() { for i in $(seq 50); do candidates/c3/x-f4d10f/slot.sh lab/c3/any.sh $1 $2 > $2.any 2>&1; r=$?; [ $r != 75 ] && { echo "$1 $2 EXIT $r"; return; }; sleep 60; [ $SECONDS -gt 3000 ] && { echo "$1 $2 NOT RUN"; return; }; done; }
one counter $F/counter9a.src; one two-of-three $F/two2.src; one shop $F/shop5.src; one swap $F/swap8.src
