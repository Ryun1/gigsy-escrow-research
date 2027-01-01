#!/bin/bash
# run.sh NAME "FILE.src .." [options]   sharing search from right programs
R=/Users/xxxx/auto-research/gigsy-escrow-research; D=$R/candidates/c3/x-13b178/letopt; cd $R || exit 1; n=$1; fs=$2; shift 2; mkdir -p $D/tok; l=()
for f in $fs; do g=$(echo "$f" | sed 's/\.src$//; s#^candidates/c3/##; s#/#_#g'); grep -v '^#' $f > $D/tok/$g.src; l+=($D/tok/$g.src); done
.venv/bin/python lab/c3/cases.py tok "${l[@]}" > /dev/null || exit 1
exec $D/tool/target/release/letopt lab/c3/work/$n.cases "${l[@]/%.src/.tok}" "${@/#out\//$D/out/}"
