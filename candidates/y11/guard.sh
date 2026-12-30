#!/bin/sh
# below 30% on battery: pause the two secret plants (SIGSTOP, nothing lost), keep snap5; then report
while pgrep -f "exam3-b[34]$" >/dev/null; do b=$(pmset -g batt | grep -oE '[0-9]+%' | tr -d %)
  if pmset -g batt | grep -q "Battery Power" && [ "$b" -lt 30 ]; then for p in $(pgrep -f "exam3-b[34]$"); do kill -STOP $p; done; echo "$(date -u +%H:%M) battery $b%: paused plant-blind3 and plant-blind4"; exit 0; fi; sleep 30; done; echo "plants ended before the battery reached 30%"
