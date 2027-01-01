#!/bin/bash
# w.sh FILE..: waits until a find is logged, FILE exists, or the queue ends; then says how far things are
cd "$(dirname "$0")"; while pgrep -f "bash ./q1[3-9].sh" >/dev/null; do cat Q*.log O*-[0-9]*.log 2>/dev/null | awk '/^FOUND/ && $2 < 5000.37 {f=1} END {exit !f}' && break; for f in "$@"; do [ -s "$f" ] && break 2; done; sleep 10; done; ./st.sh; exit 0
