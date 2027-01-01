#!/bin/bash
# ctl.sh: the known programs priced along their own path, and how far under it the bound stays
cd "$(dirname "$0")"; while read -r w k; do ./synth/target/release/synth --w $w --follow $k "$@" | awk -v M="${MAXGAP:-100}" '$4>M || $4<0 || /price/'; done <<'L'
w_vr t7756
w_vr t7775
wvo r7734
w_vr u0
x_vr t1
L
