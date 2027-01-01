#!/bin/bash
cd /Users/xxxx/auto-research/gigsy-escrow-research; D=candidates/c3/x-9ee18e/blind1
fs=(); for a in "$@"; do fs+=($D/$a.src); done
bash candidates/c3/tools-b87ff1/check.sh two-of-three "${fs[@]}" | sed "s#$D/##"
