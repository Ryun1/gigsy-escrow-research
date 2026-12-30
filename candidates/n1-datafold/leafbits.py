import sys; from pathlib import Path
D=Path(__file__).resolve().parent; R=D.parents[1]; sys.path.insert(0,str(R/"lab"))
import uplc; uplc.ARITY["chooseData"]=6
for p in sorted(D.glob("leaf-*.src")): print(p.name,uplc.bits(uplc.parse(p.read_text())))
