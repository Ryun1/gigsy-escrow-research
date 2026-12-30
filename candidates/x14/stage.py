"""stage.py OUT BASE SITES SLACK SET..: jobs; SET = conv | mut | name,name..; keeps defs in defs.json"""
import sys,json; from sjobs import *; import mut
from pathlib import Path
P=Path("defs.json"); A=json.loads(P.read_text()) if P.exists() else {}
C=defs(); A.update(C)
if "mut" in sys.argv[5]:
    for i,x in enumerate(mut.variants(S0,["search","open"],{0},196)): A["m%d"%i]=x
P.write_text(json.dumps(A,indent=0))
b=BASES[sys.argv[2]]; sl=int(sys.argv[4]); w=sys.argv[5]
names=[n for n in A if (w=="conv" and n in C) or (w=="mut" and n[0]=="m" and n[1:].isdigit())] if w in("conv","mut") else (open(w[1:]).read().split() if w[0]=="@" else w.split(","))
n=0
with open(sys.argv[1],"w") as o:
    for c in names:
        for s in sys.argv[3].split(","):
            if s=="s3X": S=[k for k in SPLIT if k[:3]=="s3X"]
            elif s=="s3*": S=["s3b","s3C.orig"]+[k for k in SPLIT if k[:3]=="s3B" or k[:3]=="s3C" and k!="s3C.orig"]
            elif s=="s3+": S=["s3b","s3B.bool","s3C.c-val","s3C.orig","s3C.c-out"]
            else: S=[s]
            for q in S:
                j,_=job(b,c,q,A[c],sl); t=TODAY[q]; lo,hi=(t-24+sl%8,t+sl) if q[:3]!="s3C" else (18,42+(sl-8 if sl>8 else 0))
                if q=='s1b': lo,hi=8,48
                if q[:3]=='s3X': lo,hi=8,44
                if q=='s1c': lo,hi=50,82
                o.write("%s%d|%d|8\n"%(j,lo,hi)); n+=1
print(n)
