"""sana.py LOG..: search conventions: least bits per caller, the running total against today's, in bits. Unsearched callers count at their floor (-2 for signers and outputs)."""
import sys,json,re; from sjobs import TODAY,SPLIT,LIB3; import mut; from lay import *
A=json.load(open("defs.json")); D0=185
def sz(t,fr): return uplc.bits(uplc.parse("(\\ %s %s)"%(" ".join(fr),t)),0)-4*len(fr)
FR="open search ins own txr w g poster kt".split(); T3s=sz(snap5.expand("@o7@"),FR); LS={n:sz(t,FR) for n,t in LIB3.items()}; LS["orig"]=T3s
J={};S={}
for f in sys.argv[1:]:
    for l in open(f):
        p=l.rstrip("\n").split("|",6)
        if p[0]=="JOB":
            c,q=p[1].split("@"); m=re.match(r"to (-?\d+)( CUT)?",p[3]); L=re.match(r"least (-?\d+)",p[4]); o=p[1].split("@")[1]; x=0
            if q[:3]=="s3B": x=LS[q[4:]]-T3s; t=36
            elif q[:3]=="s3X": x=LS[q[4:]]-T3s; t=4
            elif q[:3]=="s3C": x=LS[q[4:]]-T3s; t=71
            else: t=TODAY[q]
            g=q[:2]; v=(int(L[1]) if L else int(m[1])+1)-t+x; J.setdefault(c,{}).setdefault(g,[]).append((v,bool(L),bool(m[2]),q))
        if p[0]=="SOL": S.setdefault(p[1],[]).append((float(p[3]),int(p[2]),p[6]))
rows=[]
for c,r in J.items():
    d=mut.bt(mut.of(A[c],["search","open"]))-D0; tot=d; cells=[]; full=True
    for g,fl in (("s1",-2),("s2",-2),("s3",None)):
        if g in r:
            fnd=[x for x in r[g] if x[1]]; b=min(fnd) if fnd else min(r[g]); tot+=b[0]; cells.append("%s%s%+d%s"%(g,"=" if b[1] else ">=",b[0],"!" if b[2] else "")); full&=b[1]
        else: cells.append(g+"=?"); full=False; tot+=fl or 0
    rows.append((tot,c,d,cells,full))
if __name__=="__main__":
    for r in sorted(rows)[:60]: print("%+4d %s %-16s def %+d  %s"%(r[0],"found" if r[4] else "  .  ",r[1],r[2]," ".join(r[3])))
    print(len(rows))
