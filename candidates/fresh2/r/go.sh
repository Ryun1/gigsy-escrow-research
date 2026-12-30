#!/bin/sh
# go.sh a.m .. : expand, price, fast test
cd /Users/xxxx/auto-research/gigsy-escrow-research/candidates/fresh2/r; python3 mk.py "$@"; cd ../../..
for f in "$@"; do s=candidates/fresh2/r/${f%.m}.src; sh candidates/fresh2/tool.sh price $s | grep -v ^reference; sh candidates/fresh2/tool.sh fast $s | cut -c1-230; done
