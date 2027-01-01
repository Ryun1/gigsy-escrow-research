#!/bin/bash
# go.sh OUT CPU ARGS..: one search through slot.sh, its output in OUT
cd "$(dirname "$0")"; O=$1; export CPU=$2; shift 2; exec ../slot.sh ./run.sh "$@" > "$O" 2>&1
