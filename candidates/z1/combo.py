import itertools,sys; sys.path[:0]=["lab","candidates/z1"]
import uplc

src=open("candidates/z1/gen.py").read()
exec(src.replace("def save():","def save():\n    return"))
def build(o):
    v=V if o["v"]==0 else r"[O (\ _ #headList) (case b (\ o _ o))]"
    e="[#equalsData c]" if not o["e"] else "e"
    So=lambda p: rf"(case [#tailList t1] [S [#equalsData {p}]])"
    k=f"[#equalsData c {Zf}]" if not o["e"] else f"[e {Zf}]"
    if o["swapk"] and not o["e"]: k=f"[#equalsData {Zf} c]"
    Lx=Lr
    if o["key"]=="L": Lx=f"(case {k} {Lr})"
    X=So(pay(v)); 
    if o["l"]=="lam": n=rf"[(\ _ {Lx}) {X}]"
    elif o["l"]=="case": n=rf"(case {X} (\ _ _ {Lx}))"
    else: n=rf"[(\ _ rest) {X}]"
    if o["key"]=="nest": n=f"(case {k} {n})"
    g=f"(case [#equalsData {'ref a' if o['g']==0 else 'a ref'}] false {n})"
    q=rf"[O (\ a b {g})]"
    inn=f"(case {k} in)" if o["key"]=="in" else "in"
    A=f"[S {q} {inn}]"
    if o["key"]=="out": A=f"(case {k} {A})"
    if o["l"]=="z": A=rf"(\ w rest (case [#unMapData reds] (\ _ {A})))"
    else: A=rf"(\ w {A})"
    b=rf"(case [#unConstrData red] (\ tag fs (case (case fs {A} {RFf}) error unit)))"
    s=topF(sig(b))
    if o["e"]: s=s.replace("(\\ c ds _ _ ",r"(\ c ds _ _ [(\ e ",1); i=s.index("[S [#equalsData c]]"); s=s.replace("[S [#equalsData c]]","[S e]",1); s=s.replace(b,b,1); s=s.replace("(case RES","")
    if o["e"]:
        end=s.index(b)+len(b)+4   # closes sig's two parens
        s=s[:end]+") [#equalsData c]]"+s[end:]
    if o["f"]:  # opener bound innermost instead of the search
        pass
    return s
R=[]
for v,e,sw,key,l,g in itertools.product([0],[0,1],[0,1],["in","out","nest","L"],["lam","case","z"],[0]):
    o=dict(v=v,e=e,swapk=sw,key=key,l=l,g=g,f=0)
    try: s=build(o); R.append((uplc.bits(uplc.parse(s)),str(o),s))
    except Exception as x: R.append((9999,repr(x)[:80]+str(o),""))
R.sort(key=lambda r:r[0])
for r in R[:12]: print(r[:2])
print(R[-1][:2]); open("candidates/z1/combo_best.src","w").write(R[0][2])
good=[r for r in R if not("'key': 'L', 'l': 'z'" in r[1])]
open("candidates/z1/combo_best.src","w").write(good[0][2]+"\n"); open("candidates/z1/combo_2.src","w").write(good[2][2]+"\n")
