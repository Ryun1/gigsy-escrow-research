#!/bin/bash
# is the program in the graph
cd "$(dirname "$0")"; export CPU=15; echo "== 3,307 from 3,958"; ./run.sh owner in/owner-3958.src --with in/owner-3307.tok --helpers 0 --off eq --show --passes 2.5,0.05,0.002,2 2>&1 | grep -E "why|ev:|way through|panick|goals" | cut -c1-600 | head -40
echo "== 3,307 from itself"; ./run.sh owner in/owner-3307.src --helpers 0 --off eq --show --passes 2.5,0.05,0.002,2 2>&1 | grep -E "start|why|ev:|way through|panick" | cut -c1-600 | head
