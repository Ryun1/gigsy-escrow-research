#!/bin/bash
# cmp.sh NAME FILE..: prices only, best first (own engine through c3.py price; reads, never writes, the files)
R=$(cd "$(dirname "$0")/../../../.." && pwd); n=$1; shift; "$R/.venv/bin/python" - "$n" "$@" <<'P'
import sys,json; from pathlib import Path
R=Path.cwd(); sys.path[:0]=["lab/c3","lab/r2","lab"]
import engine,tohex,tempfile; from engine import uncbor
d=json.loads(Path(f"lab/c3/work/{sys.argv[1]}.json").read_text()); score=[[uncbor(bytes.fromhex(c)) for c in r["runs"]] for r in d["rows"] if r["scored"]]; out=[]
t=Path(tempfile.mkdtemp())/"x.hex"
for f in sys.argv[2:]:
    try: t.write_text(tohex.tohex(Path(f).read_text())); s=engine.score(engine.Program(t),score); s and out.append((s["award"],s["bits"],f.split("c3/")[-1]))
    except BaseException as e: pass
for o in sorted(out)[:6]: print(*o)
P
