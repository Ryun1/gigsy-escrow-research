#!/bin/sh
# verify.sh FILE..: every quick check on a find; exits 0 only if everything passes (see verify.py)
d="$(cd "$(dirname "$0")" && pwd)"; exec "$d/../../.venv/bin/python" "$d/verify.py" "$@"
