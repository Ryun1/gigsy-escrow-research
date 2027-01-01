#!/bin/bash
# all.sh SEED..: dropped checks deep, then every break, about 4 minutes a seed at most
cd "$(dirname "$0")"; for s in "$@"; do ./run.sh $s --guard --w 33 --each 1 --secs 110 --slack 40 -v; ./run.sh $s --w 24 --each 0.4 --secs 110 --slack 40 -v; done
