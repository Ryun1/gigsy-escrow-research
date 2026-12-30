#!/bin/zsh
# starts list 2 when list 1 has finished cleanly
while pgrep -f "pairs/one.py pairs/l1.txt" >/dev/null; do sleep 3; done
tail -1 BATTERY | grep -q "list finished" && exec python3 pairs/one.py pairs/l2.txt
