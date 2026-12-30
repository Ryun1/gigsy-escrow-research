#!/bin/sh
# the two new secret plants on frozen3
cd "$(dirname "$0")"; ./exam3.sh b3 & ./exam3.sh b4 & wait
for p in b3 b4; do echo "== $p"; grep -E "^start|^depth|EXACT|TRIMMED|^END" exam3/$p/log.txt | cut -c1-250; done
