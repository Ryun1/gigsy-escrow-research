#!/bin/bash
# latest.sh [MINUTES]: price and quick-test recent shop, swap and time-lock files of the architecture agents, 2 at a time, best first
cd "$(dirname "$0")/../../../.." || exit 1; A=candidates/c3/x-f4d10f/arch
one(){ b=$(basename "$1"); case $b in shop*) n=shop;; swap*) n=swap;; tl*|time*) n=time-lock;; *) exit;; esac
  echo "$n $(perl -e 'alarm 20; exec @ARGV' nice lab/c3/moves.sh $n "$1" --check 2>&1 | tail -1 | sed 's/program 0: approx //' | cut -c1-60) ${1#$A/}"; }
export -f one; export A
find $A/stack $A/walker $A/micro -maxdepth 1 -name '*.src' -mmin -${1:-10} -print0 | xargs -0 -P 2 -I{} bash -c 'one {}' | sort -k1,1 -k2,2n
