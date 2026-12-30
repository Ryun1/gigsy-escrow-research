#!/bin/sh
# below 30% on battery: pause every search of mine but we (SIGSTOP, nothing lost); then report
P="real4-(c6a|h2|phs|d8u|u3|both)$"; sleep 60
while pgrep -f "real4-" >/dev/null; do b=$(pmset -g batt | grep -oE '[0-9]+%' | tr -d %)
  if pmset -g batt | grep -q "Battery Power" && [ "$b" -lt 30 ]; then for p in $(pgrep -f "$P"); do kill -STOP $p; done; echo "$(date -u +%H:%M) battery $b%: paused all but we"; exit 0; fi; sleep 30; done; echo "all ended before the battery reached 30%"
