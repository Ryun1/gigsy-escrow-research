#!/bin/bash
# run.sh NAME FILE.src [OPTIONS]: saturate on a contract
R=$(cd "$(dirname "$0")/../../../.." && pwd); D=$R/candidates/c3/x-f4d10f/saturate; N=$1; F=$2; shift 2; case $F in *.src) "$R/.venv/bin/python" "$R/lab/c3/cases.py" tok "$F" || exit 1; F=${F%.src}.tok;; esac
ulimit -t ${CPU:-4}  # seconds of computing, nothing runs past it
exec "$D/target/${BUILD:-release}/saturate" "$R/lab/c3/work/$N.cases" "$F" "$@"
