#!/bin/zsh
while pgrep -f "pairs/one.py pairs/l2.txt" >/dev/null; do sleep 3; done
tail -1 BATTERY | grep -q "list finished" && exec python3 pairs/one.py pairs/l3.txt
