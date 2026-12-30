"""asmall.py: every search convention with code found for all three callers, put together, named by the logs' own numbers"""
import re,json; from asm import *; from sjobs import defs
import sana,mut
L="s1c.log x1.log s1b.log s2.log s2o.log new.log new2.log new3.log s3x.log x3a.log x3b.log c10.log".split()
S=sols([f for f in L if os.path.exists(f)]) if 0 else None
import os
S=sols([f for f in L if os.path.exists(f)]); A=defs(); n=0
base=lambda q:TODAY.get(q,0)
for c in A:
    ch={}
    for g in("s1","s2","s3"):
        o=[]
        for k,v in S.items():
            if not k.startswith(c+"@"+g): continue
            q=k.split("@")[1]
            if q=="s2c": continue
            x=(sana.LS[q.split(".")[1]]-sana.T3s if "." in q else 0)
            for z,p,t in v: o.append((p,q,t))
        if o: ch[g]=min(o)
    if len(ch)<3: continue
    try:
        over={}
        for g,site in (("s1","s1"),("s2","s2"),("s3","o6")): over[site]=region(snap5,ch[g][1],c,A[c],ch[g][2])
        s=build(snap5,A[c],over); open("best/p-%s.src"%c,"w").write(s+"\n"); n+=1; print(c,uplc.bits(uplc.parse(s)))
    except IndexError as e: print("failed",c,ch)
