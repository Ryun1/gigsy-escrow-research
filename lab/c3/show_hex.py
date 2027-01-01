#!/usr/bin/env python3
"""show_hex.py FILE.hex [OUT.src]: a compiled program as our notation. For reading other people's entries (data only: nothing in it is run)."""
import sys; from pathlib import Path
R = Path(__file__).resolve().parents[2]; sys.path[:0] = [str(R / "lab/c3"), str(R / "lab/r2"), str(R / "lab")]; sys.setrecursionlimit(100000)
import c3, engine
p = engine.Program(Path(sys.argv[1])); t = getattr(p, "t", None) or getattr(p, "term", None)
if t is None: sys.exit("fields: " + " ".join(vars(p)))
s = c3.show(t); print(s) if len(sys.argv) < 3 else Path(sys.argv[2]).write_text(s + "\n")
