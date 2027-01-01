#!/bin/bash
# one.sh SEED MODE [OPTIONS]: pairs with the ekt repair, counter, target 7,720, through the queue
cd "$(dirname "$0")/../../../.." || exit 1; P=candidates/c3/x-398a15/pairs; s=$1; m=$2; shift 2
candidates/c3/x-398a15/slot.sh $P/target/release/pairs candidates/c3/x-f4d10f/arch/micro/cases/counter.cases $P/seeds/$s.tok 7720 $m --show 4 "$@" >> $P/log/$s.$m 2>&1
