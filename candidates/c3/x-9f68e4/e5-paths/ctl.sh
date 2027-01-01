#!/bin/sh
# ctl.sh UPTO SECS [NAMES]: every state on the controls' paths searched again
cd "$(dirname "$0")"; U=$1; S=$2; shift 2
for f in ${*:-best-10289 early-w s8-named s8h pick3-named pick3 pick2 a1 m5 m2 skelA}; do ./engine/target/release/paths --sub known/$f.src --upto $U --secs $S --hist | cut -c1-300 | grep -v "^   ok" | head -${H:-14}; done
