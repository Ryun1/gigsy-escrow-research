#!/bin/bash
cd /Users/xxxx/auto-research/gigsy-escrow-research
awk '$5 ~ /src$/ && $2<=10760 {print "candidates/"$6}' candidates/c3/x-13b178/rounds/bydir.txt > /dev/null
awk '$2<=10760 && $6 ~ /src$/ {print "candidates/"$6}' candidates/c3/x-13b178/rounds/bydir.txt | xargs candidates/c3/tools-b87ff1/check.sh escrow
