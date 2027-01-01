#!/bin/bash
# ok.sh: succeeds when slot.sh would take a job: mains power, or battery at 35% or more (Ryan, 31 Dec 12:50 UTC)
b=$(pmset -g batt); grep -q "AC Power" <<<"$b" && exit 0; c=$(grep -oE '[0-9]+%' <<<"$b" | head -1 | tr -d %); [ "${c:-0}" -ge 35 ]
