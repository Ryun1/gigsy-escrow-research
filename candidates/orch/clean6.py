"""clean6.py: structural ideas on the shared-walk version, each priced alone, best alignment of each."""
import sys,itertools; sys.path.insert(0,'lab'); sys.path.insert(0,'candidates/orch'); import uplc,cost,clean5
OR=("open","value","first","walk","search")
def best(f,D=clean5.D,orders=None):
    R={}
    for order in orders or [p for p in itertools.permutations(OR) if p.index("open")<p.index("first") and p.index("walk")<p.index("search")]:
        for v in (0,5,9):
            for w in (0,5):
                for ff in(0,7):
                    s=f(clean5.build(dict(open=0,value=v,first=ff,walk=w,search=w),order,D))
                    if s is None: return "pattern missing"
                    try: b=uplc.bits(uplc.parse(s))
                    except Exception as e: return repr(e)[:80]
                    R.setdefault((b,v,w,ff),s)
    c=[]
    for k in sorted(R)[:6]:
        r=cost.score(uplc.parse(R[k])); c.append((round(r['bytes']*44+r['mem']*.0577+r['cpu']*.0000721),k,round(r['steps'],1),R[k]))
    return min(c)
def sub(*prs):
    def f(s):
        for a,b in prs:
            if s.count(a)!=1: return None
            s=s.replace(a,b)
        return s
    return f
Z="[(\\ z (case [#equalsData z lock] z)) (case tl [s s])]"
I={
"base":sub(),
"return eq-lock":sub((Z,"[(\\ z (case [z lock] z)) (case tl [s s])]"),(" error lock)"," error [#equalsData lock])")),
"dig":None,
"payout twice-case":sub(("(case (case [#tailList txr] [search","[(case [#tailList txr] [search"),),
}
def dig(s):
    a="(\\ s [open (\\ r res (case res [open [open (\\ lock _ money _ tl"; 
    i=s.index("[open (\\ r res (case res [open [open (\\ lock _ money _ tl ")
    d=0
    for j in range(i,len(s)):
        d+=(s[j] in"[(")-(s[j] in"])")
        if d==0: break
    seg=s[i:j+1]; pre="[open (\\ r res (case res [open [open (\\ lock _ money _ tl "; body=seg[len(pre):]; assert body.endswith(")]]))]"); body=body[:-6]
    s=s[:i]+"[dig (\\ r lock _ money _ tl "+body+")]"+s[j+1:]
    i=s.index("[open (\\ own opt _ (case opt [open [open (\\ poster dl _ _ "); d=0
    for j in range(i,len(s)):
        d+=(s[j] in"[(")-(s[j] in"])")
        if d==0: break
    seg=s[i:j+1]; pre="[open (\\ own opt _ (case opt [open [open (\\ poster dl _ _ "; body=seg[len(pre):]; assert body.endswith(")]]))]"); body=body[:-6]
    s=s[:i]+"[dig (\\ own poster dl _ _ _ "+body+")]"+s[j+1:]
    k=s.index("[open [open (\\ ins txr rem")
    s=s[:k]+"[(\\ dig "+s[k:]
    d=0
    m=k+len("[(\\ dig ")
    for j in range(m,len(s)):
        d+=(s[j] in"[(")-(s[j] in"])")
        if d==0: break
    return s[:j+1]+") (\\ K [open (\\ r rest (case rest [open [open [K r]]]))])]"+s[j+1:]
I["dig"]=dig
for n,f in I.items():
    if n.startswith("payout"): continue
    print(n, *( [best(f)] if isinstance(best(f),str) else best(f)[:3]))
