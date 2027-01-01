#!/usr/bin/env python3
"""why.py award|refund FILE.src [N]   the first N wrong answers of a one-path program, with the context"""
import sys; from pathlib import Path
H=Path(__file__).resolve().parent; R=H.parents[3]; sys.path[:0]=[str(R/"lab/r2"),str(R/"lab/c3"),str(R/"lab")]
import engine, uplc; from engine import D, C_, MEM
L=(H/f"{sys.argv[1]}.cases").read_text().splitlines(); o,g,n=map(int,L[0].split()); O=L[1:1+o]; memo={}
def get(i):
    if i in memo: return memo[i]
    x=O[i].split(); k=x[0]
    if k=="I": d=D(k,int(x[1]))
    elif k=="B": d=D(k,bytes.fromhex(x[1]) if len(x)>1 else b"")
    elif k=="C": d=D(k,(int(x[1]),[get(int(y)) for y in x[2:]]))
    elif k=="L": d=D(k,[get(int(y)) for y in x[1:]])
    else: d=D(k,[(get(int(a)),get(int(b))) for a,b in zip(x[1::2],x[2::2])])
    memo[i]=d; return d
import tempfile
t=uplc.parse(Path(sys.argv[2]).read_text()); f=tempfile.NamedTemporaryFile("w",suffix=".src"); f.write(Path(sys.argv[2]).read_text()); f.flush(); p=engine.Program(f.name)
N=int(sys.argv[3]) if len(sys.argv)>3 else 1; r=0
sys.stdout.reconfigure(errors="replace")
for l in L[1+o:]:
    w,*cs=map(int,l.split()); why=""
    ok=True
    for c in cs:
        C_[0]=0
        try: ok=engine.run(p.f,get(c)) is not None
        except engine.Over: ok=False; why="over"
        if not ok: break
    if ok!=bool(w):
        r+=1; m=C_[0]>>60; print("want",w,"got",ok,why,"uses",len(cs),"mem",m,"cpu",C_[0]&MEM-1); tx,red,info=get(c).v[1]; print(" red",red,"\n info",info); 
        for i,x in enumerate(tx.v[1]): print("  tx",i,repr(x)[:900])
        if r>=N: break
