#!/bin/bash
# q13.sh: no signer limit, all under 5,000.39 (tom's 5,000.38 ties). Starter shapes first, on bytes and on Data; waits for mains power. Resumable
cd "$(dirname "$0")"; export X=core/p17; A="--under 5000.39"; grep '^GS-sxny-h10-miss ' gA.txt > gc.txt; head -8 g.txt > g8.txt; head -8 gA.txt > gA8.txt
./sweep3.sh gc.txt O-ctl.log 240 --under 5044.80 --lets 2
./esc.sh g8.txt O8B $A --lets 2; ./esc.sh gA8.txt O8D $A --lets 2
./esc.sh g.txt OGB $A --lets 2; ./esc.sh gA.txt OGD $A --lets 2
./esc.sh noN.txt ONB $A --lets 1; ./esc.sh noNA.txt OND $A --lets 1
./esc.sh prom2.txt OPB $A --lets 1; ./esc.sh prom2A.txt OPD $A --lets 1
./esc.sh g8.txt O8Bl $A --lets 2 --lits 1; ./esc.sh gA8.txt O8Dl $A --lets 2 --lits 1; ./esc.sh g8.txt O8B3 $A --lets 3; ./esc.sh gA8.txt O8D3 $A --lets 3
./esc.sh g.txt OGBl $A --lets 2 --lits 1; ./esc.sh gA.txt OGDl $A --lets 2 --lits 1; ./esc.sh g.txt OGBn $A --lets 2 --nosort; ./esc.sh gA.txt OGDn $A --lets 2 --nosort
./esc.sh prom2.txt OPBl $A --lets 1 --lits 1; ./esc.sh prom2A.txt OPDl $A --lets 1 --lits 1
