#!/bin/bash
# watch.sh: reads issue 78 every 5 minutes and exits, printing the table, when any participant's price changes. Posts nothing.
cd /Users/xxxx/auto-research/gigsy-escrow-research || exit 1; B=candidates/c3/coord-f46f26/board.txt; T=$(mktemp)
get() { .venv/bin/python lab/c3/race.py 2>/dev/null | grep -v 'comments, last' > "$T"; grep -q 'all eight' "$T"; }
[ -s $B ] || { until get; do sleep 60; done; cp "$T" $B; }
while :; do sleep 300; get || continue; cmp -s "$T" $B || { diff $B "$T"; cp "$T" $B; date -u; exit 0; }; done
