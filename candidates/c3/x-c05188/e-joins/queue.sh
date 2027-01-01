#!/bin/bash
# queue.sh GROUP..: one ticket after the other
cd "$(dirname "$0")"; for g in "$@"; do ../../x-398a15/slot.sh ./group.sh $g; done
