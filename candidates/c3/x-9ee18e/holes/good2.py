"""two-of-three: relaxed cases where a class of GOOD transactions needn't be accepted. cases/two-of-three-FACT.cases; good2.py what F.src.. counts refusals by class"""
from facts import *
D=Ds("two-of-three")
def cl(c):
    _,(tx,red,info)=D.con(c,0); t=D.con(tx)[1]; ks=D.lst(D.con(D.con(info)[1][1])[1][0]); s=D.lst(t[8]); h=[ks.index(x) if x in ks else -1 for x in s]; f=[i for i,x in enumerate(h) if x>=0]; o=set()
    if -1 in h[:f[0]]: o.add("before")         # strangers before the first match
    if -1 in h[f[0]:f[1]]: o.add("between")    # strangers between the first two
    if -1 in h[f[1]:]: o.add("behind")
    if len(f)==3: o.add("three")
    if h[f[1]]<h[f[0]]: o.add("falling")       # the second signer's key stands earlier
    if ks and sorted(ks,key=lambda k:bytes.fromhex(D.N[k][1]))!=ks: o.add("unsorted")
    if len(f)==2 and {h[i] for i in f}=={1,2}: o.add("last-two")
    return o
SETS={"before":{"before"},"between":{"between"},"strangers":{"before","between","behind"},"falling":{"falling"},"three":{"three"},"fallbet":{"falling","between"},"unsorted":{"unsorted"}}
if sys.argv[1]=="make":
    C=[cl(g[1]) if g[0] else set() for g in D.G]; print("scored:",C[:D.k])
    for n,S in SETS.items():
        k=[i for i,c in enumerate(C) if i<D.k or not c&S]; (H/f"cases/two-of-three-{n}.cases").write_text("\n".join([f"{D.n} {len(k)} {D.k}"]+D.raw[1:D.n+1]+[D.raw[D.n+1+i] for i in k])+"\n"); print(n,len(D.G)-len(k),"dropped", "(would drop scored)" if any(c&S for c in C[:D.k]) else "")
else:
    for f in sys.argv[2:]:
        T=H/"tmp"/(Path(f).stem+".src"); T.write_text(Path(f).read_text()); subprocess.run([sys.executable,R/"lab/c3/cases.py","tok",T],check=True); y=dict(z.split(":") for z in verdict("two-of-three",T.with_suffix(".tok"))[0]); cnt={}; bad=0
        for g in D.G:
            got=all(y.get(str(c))=="1" for c in g[1:])
            if got and not g[0]: bad+=1
            if g[0] and not got: k="+".join(sorted(cl(g[1])-{"unsorted","last-two"})) or "plain"; cnt[k]=cnt.get(k,0)+1
        print(Path(f).name,"lets out",bad,"refuses",sum(cnt.values()),cnt)
