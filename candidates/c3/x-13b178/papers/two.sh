#!/bin/bash
# two.sh TAG TAG: up to 170 s, or until one of the chains is over; then where both stand
cd "$(dirname "$0")"; for i in $(seq 1 33); do for t in "$@"; do grep -q "CHAIN OVER" runs/$t.log && ! grep -qx $t runs/told 2>/dev/null && { echo $t >> runs/told; break 2; }; done; sleep 5; done
for t in "$@"; do echo "-- $t"; grep -E "^== turn|turn over|^in all|NEW|CHAIN|ALL R|slot.sh:" runs/$t.log | cut -c1-160 | tail -3; done
