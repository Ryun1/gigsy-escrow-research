while pgrep -f "t3/release/superopt nb s/a_00" >/dev/null; do sleep 2; done; sleep 2
STOP=$(( $(date +%s) + 7200 )) sh run.sh
