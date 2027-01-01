#!/bin/bash
cd /Users/xxxx/auto-research/gigsy-escrow-research/candidates/c3/x-13b178/letopt
while pgrep -f '^/bin/bash ./jobsH.sh' > /dev/null; do sleep 5; done
../../x-398a15/slot.sh perl -e 'alarm shift; exec @ARGV' 240 ./new.sh > out/new5.log 2>&1; echo "exit $?" >> out/new5.log
