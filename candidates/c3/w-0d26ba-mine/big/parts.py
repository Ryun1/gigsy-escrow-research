"""parts.py: bits of the shared helpers and of the rest of each program (helpers = arguments of the outer lets)"""
import sys
from pathlib import Path
R = Path(__file__).resolve().parents[4]; sys.path[:0] = [str(R / "lab")]
import uplc
for f in sys.argv[1:]:
    t = uplc.parse(Path(f).read_text()); out = []
    def peel(t):
        while t[0] == "app" and t[1][0] == "lam":
            peel(t[2]) if t[2][0] == "app" and t[2][1][0] == "lam" else out.append(uplc.bits(t[2], 0)); t = t[1][1]
        if t[0] == "app" and t[1][0] == "app" and t[1][1][0] == "lam": out.append(uplc.bits(t[2], 0)); out.append(uplc.bits(t[1][2], 0)); t = t[1][1][1][1]
        return t
    b = peel(t); print(f"{Path(f).name:44} helpers {out} main {uplc.bits(b, 0)} all {uplc.bits(t)}")
