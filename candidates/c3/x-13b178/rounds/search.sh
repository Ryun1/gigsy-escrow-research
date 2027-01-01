#!/bin/bash
# size against steps from Round 2 layouts at the Challenge 3 price; control first (10,301 should lead to 10,288.57)
cd /Users/xxxx/auto-research/gigsy-escrow-research
for f in control-10301 a1 a2 v1 c1 kenerik skelC; do candidates/c3/tools-b87ff1/size.sh 90 escrow candidates/c3/x-13b178/rounds/starts/$f.src --slack 130 --keep 25; done
