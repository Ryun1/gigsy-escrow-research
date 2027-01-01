#!/bin/bash
# queue2.sh GROUP..: one ticket after the other
cd "$(dirname "$0")"; for g in "$@"; do ../../x-398a15/slot.sh ./group2.sh $g; done
