#!/bin/bash
# all.sh: control.sh in one slot
cd "$(dirname "$0")/.." || exit 1; ./slot.sh m1-rules/control.sh > m1-rules/swaps-control.txt 2>&1
