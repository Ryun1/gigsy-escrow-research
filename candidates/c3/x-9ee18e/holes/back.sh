#!/bin/bash
# back.sh NAME FILE.src KEPT HI TOTAL [LATE] [BR]: control: does each region give the program itself (or an equal one) back?
cd "$(dirname "$0")"; H=$PWD; R=$(cd ../../../..; pwd); D=$H/back/$1-k$3-$$; mkdir -p $D/found; grep -v '^#' $2 > $D/x.src; cd $D; $R/.venv/bin/python $R/lab/c3/cases.py tok x.src; C=$R/lab/c3/work/$1.cases
p=$($H/${T:-tool}/target/release/refill $C x.tok --rank | cut -d' ' -f2)
$H/${T:-tool}/target/release/refill $C x.tok --sharp x.sharp --good x.tok --repair --below $(echo "$p + 0.06" | bc) --kept $3 --lo 4 --hi $4 --slack 0 --secs 2 --total $5 --late ${6:-16} --br ${7:-400} > out 2>&1
echo "$1 kept $3 late ${6:-16} br ${7:-400}: $(grep -c '^#' out) regions, $(grep -c COMPLETE out) complete, $(grep COMPLETE out | grep -c BACK) of them came back; $(tail -1 out)"; grep COMPLETE out | grep -v BACK | cut -c1-330 | head -${SHOW:-6}
