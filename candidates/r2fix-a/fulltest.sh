#!/bin/sh
# fulltest.sh V..: the full kit run (about a minute each) on r2fix-*/final-V-*.src. Run from the repo root; not for the tagged C family.
for v in "$@"; do d=candidates/r2fix-$(echo $v | cut -c1 | tr A-Z a-z); .venv/bin/python candidates/r2fix-a/kit.py $v $d/final-$v-[0-9]*.src --full | cut -c1-260; done
