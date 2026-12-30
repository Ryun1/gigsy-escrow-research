"""clean7.py: one tag-aware unwrap f (tag 0: first field, tag 1: field list as data) in place of `first`."""
import sys,itertools; sys.path.insert(0,'lab'); sys.path.insert(0,'candidates/orch'); import uplc,cost,clean5
EQB="[#equalsData [#constrData tag [#mkCons poster extra]] [first win]]"
T="[first [first [first range]]]"
F={"case":"(\\ x (case [#unConstrData x] (\\ ct (case ct #headList #listData))))",
   "open":"[open (\\ c _ (case [#unConstrData c] (\\ ct (case ct #headList #listData))))]"}
AW={"ff":"[#equalsData poster [first [first win]]]","f":"[#equalsData poster [first win]]","d4":"[#equalsData poster (case [#unConstrData [first win]] (\\ ct (case ct #headList #listData)))]"}
RT={"case":["[#headList [#unListData [first [first range]]]]","[walk (\\ _ t _ t) [first [first range]]]","(case [#unConstrData [first [first range]]] (\\ _ #headList))"],
    "open":["(case [#unConstrData [first range]] (\\ _ #headList))","[open (\\ a _ a) [first range]]"]}
def orders():
    for p in itertools.permutations(("open","value","first","walk","search")):
        if p.index("open")<p.index("first") and p.index("walk")<p.index("search"): yield p
def run(name,D,prs):
    R={}
    for p in orders():
        for v,f,w in itertools.product((0,4,5,9),(0,5,6,7),(0,5)):
            s=clean5.build(dict(open=0,value=v,first=f,walk=w,search=w),p,D)
            for a,b in prs: assert s.count(a)==1,a; s=s.replace(a,b)
            try: R.setdefault((uplc.bits(uplc.parse(s)),v,f,w),s)
            except Exception as e: print(name,repr(e)[:60]); return
    c=[]
    for k in sorted(R)[:6]:
        r=cost.score(uplc.parse(R[k])); c.append((round(r['bytes']*44+r['mem']*.0577+r['cpu']*.0000721),k,r['bytes'],round(r['steps'],1),R[k]))
    m=min(c); print(name,m[:4]); open(f'candidates/orch/clean7-{name}.src','w').write(m[4]+'\n')
if __name__=="__main__":
    D=clean5.D
    run("d4",D,[(EQB,AW["d4"])])
    for i,t in enumerate(RT["case"]): run(f"case{i}",dict(D,first=F["case"]),[(EQB,AW["ff"]),(T,t)])
    for i,t in enumerate(RT["open"]): run(f"open{i}",dict(D,first=F["open"]),[(EQB,AW["f"]),(T,t)])
