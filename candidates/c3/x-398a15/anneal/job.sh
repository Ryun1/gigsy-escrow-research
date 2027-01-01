#!/bin/bash
# job.sh: what's in it changes; runs in one slot
A="$(cd "$(dirname "$0")" && pwd)"; cd $A; [ "$IN" ] || IN=1 exec ../slot.sh "$A/job.sh"
export IN; ./front.sh 125 swap shop counter escrow; echo done
