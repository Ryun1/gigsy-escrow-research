#!/bin/sh
# candidates/x0/fast/fast.sh FILE.src..  from the repo root: compares each program with the reference on about 150,000 transactions, about 8 s each, no queue.
# A program with a builtin or constant the fast evaluator lacks (serialiseData, Value and byte builtins, arithmetic) is judged by the kit's own engine on 30,161 transactions instead, 10 to 20 s.
# One line a file: 0 WRONG, WRONG or NOT CHECKED (the kit can't run it either). Exit code 0 only if every file was checked and right.
# Prices are approximate (use price.py). Not a substitute for check --full and the judge before posting.
exec nice -n 5 .venv/bin/python candidates/x0/fast/fast.py "$@"
