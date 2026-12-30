#!/bin/sh
# sum.sh LOG..: regions, finished, original back, finds
for l in "$@"; do echo "$l: $(grep -E '^[0-9]+ regions$' $l.log), tried $(grep -c '^#' $l.log), complete $(grep -c COMPLETE $l.log), original back $(grep '^#' $l.log | grep -c 'back 2'), finds $(grep -cE 'FOUND|REPAIR' $l.log), $(tail -1 $l.log | cut -c1-80)"; done
