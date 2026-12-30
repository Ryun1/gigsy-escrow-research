#!/bin/bash
# t.sh: build all variants, price, fast check, padding
cd "$(dirname "$0")/../.."; F=$(cd candidates/x18; python3 ${M:-mk.py} | tr ' ' '\n' | sed 's#^#candidates/x18/#')
sh candidates/fresh2/tool.sh price $F | tail -n +2; for f in $F; do sh candidates/fresh2/tool.sh fast $f | cut -c1-230; done; .venv/bin/python candidates/w0/padof.py $F
