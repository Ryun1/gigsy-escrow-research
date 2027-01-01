#!/bin/bash
# run.sh NAME SEEDS.tok STATE [options]: one run of the annealer through a slot (default 60 s), state kept between runs
A="$(cd "$(dirname "$0")" && pwd)"; N=$1; S=$2; F=$3; shift 3
exec "$A/../slot.sh" "$A/crate/target/release/anneal" "$A/../../../../lab/c3/work/$N.cases" "$S" --state "$F" "$@"
