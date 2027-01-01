#!/bin/bash
# live.sh NAME FILE.src TAG args..: the ordinary refill (cheaper right programs) with the corrected tool
cd "$(dirname "$0")"; H=$PWD; R=$(cd ../../../..; pwd); D=$H/live/$3; mkdir -p $D/found; grep -v '^#' $2 > $D/x.src; cd $D; $R/.venv/bin/python $R/lab/c3/cases.py tok x.src || exit 1
C=$R/lab/c3/work/$1.cases; [ -f $H/cases/$1-plus.cases ] && C=$H/cases/$1-plus.cases
$H/tool/target/release/refill $C x.tok --sharp x.$$.sharp --good x.tok "${@:4}" > out 2>&1; echo "$3 (${*:4}): $(grep '^base' out | cut -c1-50) $(grep -c ' COMPLETE' out)/$(grep -cE '^#' out) complete; $(tail -1 out | cut -c1-90)"; grep FOUND out | sort -k2n | head -2 | cut -c1-1800
