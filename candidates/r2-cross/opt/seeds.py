"""seeds.py OUT F.src..: tokens for the optimiser, with (data 82d87980d87a80) written as kd"""
import sys; from pathlib import Path
R=Path(__file__).resolve().parents[3]; sys.path[:0]=[str(R/"lab/r2"),str(R/"lab")]
import export,engine,uplc
C=engine.constant
engine.constant=lambda y,v: engine.D("C",(1,[])) if y=="data" else C(y,v)
Path(sys.argv[1]).write_text("".join(export.tokens(uplc.parse(Path(f).read_text()))+"\n" for f in sys.argv[2:]))
