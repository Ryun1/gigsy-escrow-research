#!/bin/bash
# the runs of e-rows and c-frame again without the unsound cut (solve-fixed.py)
cd "$(dirname "$0")/.."; P=../../../.venv/bin/python; e-rows/run2-fixed.sh
cd c-frame; P=../$P
$P solve-fixed.py name=xnow room=90 cut=120 > x-now.txt; $P solve-fixed.py old name=xold room=90 cut=120 > x-old.txt; $P solve-fixed.py name=xleast run=0.001 room=60 cut=100 > x-least.txt
