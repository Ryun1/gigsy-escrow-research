#!/bin/bash
# runs.sh FILE: one slot, each line of FILE is an enum9 command line, 150 s and 3 GB at most each
while read -r l; do echo "== $l"; perl -e 'alarm 100; exec @ARGV' ./target/release/enum9 $l 2>&1; echo "exit $?"; done < "$1"
