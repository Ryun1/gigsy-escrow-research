#!/bin/bash
# ck.sh NAME FILE.. (files in this folder)
n=$1; shift; cd /Users/xxxx/auto-research/gigsy-escrow-research; for f in "$@"; do candidates/c3/tools-b87ff1/check.sh $n candidates/c3/x-c05188/numbers/$f | sed 's#.*numbers/##'; done
