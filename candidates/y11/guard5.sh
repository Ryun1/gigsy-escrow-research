#!/bin/sh
# below 30% on battery: pause every search of mine but tail-drop-c10 (SIGSTOP, nothing lost); then report
P="real[45]-(we|h2|d8u|e1-tail|tail-extra-c10|snap5|c10|tail-drop-snap)$"; sleep 60
while pgrep -f "real[45]-" >/dev/null; do b=$(pmset -g batt | grep -oE '[0-9]+%' | tr -d %)
  if pmset -g batt | grep -q "Battery Power" && [ "$b" -lt 30 ]; then for p in $(pgrep -f "$P"); do kill -STOP $p; done; echo "$(date -u +%H:%M) battery $b%: paused all but tail-drop-c10"; exit 0; fi; sleep 30; done; echo "all ended before the battery reached 30%"
