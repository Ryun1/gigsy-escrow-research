#!/bin/bash
# the control: owner from 3,958, without and with the loop-as-branch rule
cd "$(dirname "$0")"; export CPU=130; for o in eq,open eq; do echo "== without: $o"; ./run.sh owner in/owner-3958.src --helpers 0 --off $o --passes 2.5,0.5,0.02,99:2,1,0.05,9:1.7,3,0.1,4:1.5,10,0.3,3:1.4,20,0.5,2; done
