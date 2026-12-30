#!/bin/sh
# below 30% on battery: pause everything of mine but snap5 and c10 (SIGSTOP, nothing lost); then report
P="(exam3-b4|real4-(u1|u2|u3|e1|both|p5|p3|p4|ca))$"
while pgrep -f "$P" >/dev/null; do b=$(pmset -g batt | grep -oE '[0-9]+%' | tr -d %)
  if pmset -g batt | grep -q "Battery Power" && [ "$b" -lt 30 ]; then for p in $(pgrep -f "$P"); do kill -STOP $p; done; echo "$(date -u +%H:%M) battery $b%: paused the secret plants and u2; snap5 and c10 go on"; exit 0; fi; sleep 30; done; echo "all ended before the battery reached 30%"
