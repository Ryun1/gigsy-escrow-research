#!/bin/bash
# c.sh F.. : price, wrong, run
R=/Users/xxxx/auto-research/gigsy-escrow-research; cd $R/candidates/c3/x-9ee18e/u1design
for f in "$@"; do $R/candidates/c3/tools-b87ff1/check.sh two-of-three $PWD/$f.src | sed 's/.*u1design.//'; $R/.venv/bin/python prof.py $f | cut -c1-60; done
