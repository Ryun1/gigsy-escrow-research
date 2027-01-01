#!/bin/bash
cd /Users/xxxx/auto-research/gigsy-escrow-research; M=candidates/c3/x-f4d10f/arch/micro
for n in secret owner time-lock two-of-three shop swap counter escrow; do candidates/c3/x-f4d10f/slot.sh lab/c3/moves/target/release/moves $M/cases/$n.cases $M/pool/$n.tok --check > $M/pool/$n.chk; done
