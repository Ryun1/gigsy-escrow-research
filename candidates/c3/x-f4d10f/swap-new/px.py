"""px.py FILE.src..: exact price (3 places), bits, steps, mem, cpu"""
import json, sys
from pathlib import Path
R = Path(__file__).resolve().parents[4]; sys.path[:0] = [str(R/"lab/r2"), str(R/"lab/c3"), str(R/"lab")]
import engine
from engine import uncbor
N=sys.argv.pop(1) if len(sys.argv)>1 and not "." in sys.argv[1] else "swap"
S=[[uncbor(bytes.fromhex(c)) for c in r["runs"]] for r in json.loads((R/f"lab/c3/work/{N}.json").read_text())["rows"] if r["scored"]]
def price(f):
    p=engine.Program(str(f)); s=engine.score(p,S)
    if not s: return None,p,s
    return p.size*44+s["mem"]*.0577+s["cpu"]*.0000721,p,s
if __name__=="__main__":
    for f in sys.argv[1:]:
        try: v,p,s=price(f)
        except Exception as e: print(f, "ERR", repr(e)[:200]); continue
        print(f"{Path(f).name:28}", f"{v:.3f} {p.bits} bits {p.size} bytes {s['steps']:.1f} steps {s['mem']:.0f} mem {s['cpu']:.0f} cpu" if v else "refuses a scored tx")
