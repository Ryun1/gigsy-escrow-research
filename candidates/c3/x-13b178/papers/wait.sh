#!/bin/bash
# wait.sh TAG: up to 170 s, or until the chain is over; then where it stands
cd "$(dirname "$0")"; for i in $(seq 1 33); do grep -q "CHAIN OVER" runs/$1.log && break; sleep 5; done; grep -E "^== turn|^exit|turn over|^in all|NEW|CHAIN|ALL R" runs/$1.log | cut -c1-200 | tail -${2:-6}
