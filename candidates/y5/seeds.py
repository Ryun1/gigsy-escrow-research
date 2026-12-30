"""seeds.py OUT F..: prefix tokens for y5lib; keeps source names; the pair constant is written kd"""
import sys; from pathlib import Path
R=Path(__file__).resolve().parents[2]; sys.path[:0]=[str(R/"lab/r2"),str(R/"lab")]
import export,engine,uplc
C=engine.constant
engine.constant=lambda y,v: engine.D("C",(1,[])) if y=="data" else C(y,v)
def load(f):
    s=Path(f).read_text().replace("data:82d87980d87a80","(data 82d87980d87a80)"); return uplc.parse(s)
Path(sys.argv[1]).write_text("".join(export.tokens(load(f))+"\n" for f in sys.argv[2:]))
