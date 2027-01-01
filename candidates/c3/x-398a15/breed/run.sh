#!/bin/bash
# run.sh CONTRACT FILE.tok TARGET MODE [OPTIONS] > log : one pairs run in a slot
cd /Users/xxxx/auto-research/gigsy-escrow-research || exit 1; C=lab/c3/work/$1.cases; shift
exec candidates/c3/x-398a15/slot.sh candidates/c3/x-f4d10f/arch/micro/pairs/target/release/pairs $C "$@"
