#!/bin/bash
# st.sh: how far the sweeps are
cd "$(dirname "$0")"; date; for f in s5000 $(ls -tr G*-[0-9]*.log O*-*.log P*-[0-9]*.log Q[12]*.log 2>/dev/null | sed 's/.log//'); do echo "$f: $(grep -c '^##' $f.log) done, $(grep -c CUT $f.log) cut, $(grep -c '^##.*finished' $f.log) finished; last $(grep '^##' $f.log | tail -1 | cut -c4-22)"; done; grep -hE '^(FOUND|DEAR)' O*.log G*.log P*.log Q*.log 2>/dev/null | sort -u -k2 -n | head -8 | cut -c1-420
