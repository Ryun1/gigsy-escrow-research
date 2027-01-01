#!/bin/bash
# ctl.sh SECS NAMES..: the controls, each just over its own price
cd "$(dirname "$0")"; S=$1; shift
for n in "$@"; do case $n in g668*) u=5002.6;; u1*) u=5036.3;; u3*) u=5074.3;; n1*) u=5063.2;; esac; ./run.sh $n $u $S --hist | cut -c1-700; done
