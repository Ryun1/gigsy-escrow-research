"""signers.py: every owner / time-lock / two-of-three entry, run on scored transactions with 0..5 other signers sorted before the right ones"""
import json,sys
from pathlib import Path
R=Path(__file__).resolve().parents[4]; sys.path[:0]=[str(R/"lab/c3"),str(R/"lab/r2"),str(R/"lab")]
import engine; from engine import D,uncbor
S=R/"candidates/c3/w-0d26ba-mine/subs"
for c in ("owner","time-lock","two-of-three"):
    d=json.loads((R/f"lab/c3/work/{c}.json").read_text()); rows=[r for r in d["rows"] if r["scored"]]
    ref=R/"candidates/c3/w-0d26ba-mine/words"/f"ref-{c}.hex"; ref.write_text(d["ours"])
    for f in [ref,*sorted((S/c).glob("*.hex"))]:
        p=engine.Program(f); out=[]
        for k in range(6):
            ok=0;n=0
            for r in rows:
                for h in r["runs"]:
                    x=uncbor(bytes.fromhex(h)); tx,red,info=x.v[1]; g=list(tx.v[1])
                    g[8]=D("L",[D("B",bytes(27)+bytes([i])) for i in range(k)]+list(g[8].v))
                    y=D("C",(0,[D("C",(0,g)),red,info])); n+=1
                    try: ok+=engine.run(p.f,y) is not None
                    except engine.Over: pass
            out.append(f"{ok}/{n}")
        print(c,f.name,*out)
