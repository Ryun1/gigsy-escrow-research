#!/bin/bash
# waitfor.sh TAG: waits up to 170 s for a line of that tag
cd "$(dirname "$0")"; for i in $(seq 56); do grep -q "^$1 " out/turns.log 2>/dev/null && break; sleep 3; done; date -u; cut -c1-200 out/turns.log 2>/dev/null
