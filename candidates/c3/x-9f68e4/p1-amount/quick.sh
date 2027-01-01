#!/bin/bash
# quick.sh: the no-helper runs of the changed search (under a second of CPU each)
cd "$(dirname "$0")"; for l in "shop --beat 5934.6 --pair" "shop --beat 5934.6 --left --pair" "swap --beat 6229.1 --pair" "swap --beat 6229.1 --left --pair"; do printf '## %s\n%s\n' "$l" "$(loopdp2/run.sh 5 $l 2>/dev/null)"; done
