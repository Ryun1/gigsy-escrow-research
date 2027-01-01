#!/bin/bash
cd "$(dirname "$0")"; export JO=24 CO=112
L="#lessThanInteger"
OFF="true $L #tailList" ./r.sh ctl-no-pick 120
CLASS=3 ON="$L" ./r.sh a-both 150
NAMED=1 CLASS=3 ON="$L" ./r.sh a-named 150
NAMED=1 PICK=1 CLASS=3 ON="$L" ./r.sh a-named-pick 150
CLASS=15 ON="$L nil closed unit" ./r.sh b-lists 150
CLASS=3 ON="$L #constrData" SLOTS="o d l" OFF="KEYtk KEYkt" ./r.sh b-slots 150
