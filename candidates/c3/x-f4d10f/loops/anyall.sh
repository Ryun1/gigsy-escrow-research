#!/bin/bash
# anyall.sh "NAME:FILE.src ..": waits (at most 40 minutes) until slot.sh accepts work, then any.sh on each
cd /Users/xxxx/auto-research/gigsy-escrow-research; W=candidates/c3/x-f4d10f/loops; S=candidates/c3/x-f4d10f/slot.sh
for i in $(seq 40); do $S true >/dev/null && break; sleep 60; done
for p in $1; do $S lab/c3/any.sh ${p%:*} $W/${p#*:}.src > $W/any-${p#*:}.log 2>&1; echo "$p exit $?"; done
