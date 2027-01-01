#!/bin/bash
# run.sh SECONDS ARGS..: one search in a shared slot, stopped after SECONDS
cd "$(dirname "$0")" || exit 1; S=$1; shift
exec ../slot.sh perl -e 'alarm shift; exec @ARGV' "$S" ./synth-bin "$@"
