#!/bin/sh
# c10 and u2 (UNSAFE-10937-miss-tag) at once on frozen3; replaces the rest of queue5.sh, which stays paused
cd "$(dirname "$0")"; ./real3.sh c10 & ./real3.sh u2 & wait
for s in c10 u2; do echo "== $s"; grep -E "^start|^depth|EXACT|TRIMMED|^END" real3/$s/log.txt | cut -c1-240; done
