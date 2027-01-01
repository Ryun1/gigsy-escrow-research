#!/bin/bash
# run.sh NAME START.src TAG BELOW args..: refill from a WRONG start: replaces one part (or all but the kept pieces of one) by every other part, and prints right programs under BELOW.
# usual: --slack 13 --lo 4 --hi 40 --secs 8 --total 120 ; --kept 1. Copy of x-f4d10f/tie/refill with --repair.
R=/Users/xxxx/auto-research/gigsy-escrow-research; cd $R || exit 1; H=$R/candidates/c3/coord-f46f26/repair; D=$H/out/$3; mkdir -p $D/found
grep -v '^#' $2 > $D/x.src; .venv/bin/python lab/c3/cases.py tok $D/x.src > /dev/null || exit 1; cd $D
case $1 in escrow) G=escrow/best-10174;; swap) G=swap/best-6230;; shop) G=shop/best-5935;; counter) G=counter/best-7721;; two-of-three) G=two-of-three/batch-gap/5001c;; time-lock) G=time-lock/best-4996;; secret) G=secret/best-2234;; *) G=;; esac
if [ -n "$G" ]; then grep -v '^#' $R/candidates/c3/$G.src > good.src; (cd $R; .venv/bin/python lab/c3/cases.py tok $D/good.src > /dev/null) || exit 1; set -- "$@" --good good.tok; fi
caffeinate -i -s ${REFILL:-$H/target-v10/release/refill} $R/lab/c3/work/$1.cases x.tok --sharp x.sharp --repair --below $4 "${@:5}" > out 2>&1
echo "$3: $(grep -E 'base price|^repair' out | cut -c1-140 | tr '\n' ' ') $(tail -1 out | cut -c1-90)"; grep -A1 FOUND out | cut -c1-400 | head -4
