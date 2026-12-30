"""ana.py split|all LOG..: open conventions: net bits of a second opener beside the old one (split) or of moving every caller (all)"""
import sys,json,re
D=json.load(open("odefs.json")); OT={"o1":32,"o3":34,"o4":50,"o6":39,"o7":16,"o8":48,"red":41,"wc":52}
J={}; S={}
for f in sys.argv[2:]:
    for l in open(f):
        p=l.rstrip("\n").split("|")
        if p[0]=="JOB":
            m=re.match(r"to (-?\d+)( CUT)?",p[3]); L=re.match(r"least (-?\d+)",p[4]); J[p[1]]=(int(L[1]) if L else None,int(m[1]),bool(m[2]))
        if p[0]=="SOL": S.setdefault(p[1],[]).append((int(p[2]),float(p[3]),float(p[4]),float(p[5]),p[6]))
rows=[]
for c,(d,b) in D.items():
    s=0; e=0; miss=[]; cells=[]
    for q,t in OT.items():
        k=f"O.{c}@{q}"
        if k not in J: miss.append(q); cells.append(q+"=?"); continue
        L,to,cut=J[k]
        if L is None: v=max(to+1,8)-t; cells.append(f"{q}>{v-1:+d}"+("!" if cut else "")); 
        else: v=L-t; cells.append(f"{q}{v:+d}"); 
        if sys.argv[1]=="split": s+=min(v,0)
        else: s+=v
    rows.append((b+8+s if sys.argv[1]=="split" else b-79+s,c,b,cells))
for r in sorted(rows): print("%+4d %-9s def %3d  %s"%(r[0],r[1],r[2]," ".join(r[3])))
