#!/bin/bash
# resume.sh JOB..: runs the jobs one after the other; while the Mac is on battery (slot.sh gives 75) tries again each minute, for at most 30 minutes
cd "$(dirname "$0")"; t=$(date +%s); for j in "$@"; do while :; do ./$j.sh > tmp/$j.log 2>&1; [ $? = 75 ] || break; [ $(($(date +%s) - t)) -gt 1800 ] && { echo gave up > tmp/resume.log; exit 75; }; sleep 60; done; t=$(date +%s); done; echo finished > tmp/resume.log
