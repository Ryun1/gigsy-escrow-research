#!/bin/bash
# early.sh: ends when one of the two new-shape agents lists a draft in early.md, or after 50 minutes
cd "$(dirname "$0")/.."; for i in $(seq 200); do for d in e-one e-blind2; do [ -s $d/early.md ] && { echo "== $d"; cat $d/early.md; exit 0; }; done; sleep 15; done; echo "nothing listed yet"
