#!/bin/bash
# go.sh NAME "FILES" [options]: run.sh in the shared slot, stopped after 4 minutes
D=/Users/xxxx/auto-research/gigsy-escrow-research/candidates/c3; exec $D/x-398a15/slot.sh perl -e 'alarm shift; exec @ARGV' 240 $D/x-13b178/letopt/run.sh "$@"
