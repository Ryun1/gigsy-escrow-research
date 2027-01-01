#!/bin/bash
# any.sh NAME FILE [NAME FILE ..] (no .src): the full check on each, one after another; results in FILE.any
cd /Users/xxxx/auto-research/gigsy-escrow-research; D=candidates/c3/x-f4d10f/inversion
while [ $# -gt 1 ]; do lab/c3/any.sh $1 $D/$2.src > $D/$2.any 2>&1; echo "exit $? $1 $2 $(grep -h "^$2.hex:" $D/$2.any | head -1 | cut -c1-60) | $(grep -o '"ok":[a-z]*' $D/$2.any | head -1)"; shift 2; done
