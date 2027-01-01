#!/bin/bash
# rep.sh NAME START.src TAG BELOW args..   the coordinator's repair with its output in our folder
cd "$(dirname "$0")" || exit 1; H=$PWD; R=$(cd ../../../..; pwd); D=$H/rep/$3; mkdir -p $D/found; grep -v '^#' $2 > $D/x.src; cd $D; $R/.venv/bin/python $R/lab/c3/cases.py tok x.src || exit 1
case $1 in escrow) G=$H/../proofs/FIND-10174;; counter) G=$R/candidates/c3/counter/best-7721;; two-of-three) G=$R/candidates/c3/two-of-three/batch-gap/5001c;; esac; grep -v '^#' $G.src > good.src; $R/.venv/bin/python $R/lab/c3/cases.py tok good.src
C=$R/lab/c3/work/$1.cases; [ -f $H/cases/$1-plus.cases ] && C=$H/cases/$1-plus.cases
$H/tool/target/release/refill $C x.tok --sharp x.$$.sharp --good good.tok --repair --below $4 "${@:5}" > out 2>&1
echo "$3 (${*:5}): $(grep -E '^base|^repair' out | cut -c1-110 | tr '\n' ' ') $(grep -c ' COMPLETE' out)/$(grep -cE '^#' out) complete; $(tail -1 out | cut -c1-90)"; grep FOUND out | sort -k2n | head -4 | cut -c1-1500
