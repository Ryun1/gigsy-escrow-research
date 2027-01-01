#!/bin/bash
# bt.sh NAME..: batch3.py for programs here, one line an order (cosigner mem, worst share, clean or not)
cd "$(dirname "$0")/../../../.." || exit 1; D=candidates/c3/x-398a15/two3
for n in "$@"; do .venv/bin/python lab/r2/tohex.py $D/$n.src >/dev/null; .venv/bin/python candidates/c3/x-398a15/two2/batch3.py two-of-three $D/$n.hex 2>&1 | grep -E 'hex|Error' | sed -E 's/ e\.g\.[^|]*//; s/\| dearer.*//' ; done
