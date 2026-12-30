#!/bin/sh
# t.sh price|fast|verify NAME..  : converts p/NAME.p then runs the tool
cd "$(dirname "$0")/../../.."; m=$1; shift
for n in "$@"; do python3 candidates/fresh2/p/pre.py candidates/fresh2/p/$n.p || exit 1; sh candidates/fresh2/tool.sh $m candidates/fresh2/p/$n.src | grep -v ^reference; done
