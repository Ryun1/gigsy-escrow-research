#!/bin/bash
# keepon.sh: gets a slot again and again while there are jobs, for at most N turns
cd /Users/xxxx/auto-research/gigsy-escrow-research/candidates/c3/x-398a15/breed || exit 1
for i in $(seq 1 ${1:-3}); do ls jobs/*.job >/dev/null 2>&1 || break; ../slot.sh ./batch.sh; done; echo "turns over, $(ls jobs/*.job 2>/dev/null | wc -l) jobs left"
