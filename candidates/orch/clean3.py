import sys,itertools; sys.path.insert(0,'lab'); sys.path.insert(0,'candidates/orch'); import uplc,cost,clean
def P(s):
    r=cost.score(uplc.parse(s)); return (r['bytes']*44+r['mem']*.0577+r['cpu']*.0000721,r['bits'],round(r['steps'],1))
o=dict(style="search",seq=0,order=("open","first","value","search"),e1=0,e2=0,e3=0,e4=0,e5=0)
B=clean.build(o)
W="[(\\ w (case [#unListData ins] [w w])) (\\ s [open (\\ r res"; assert B.count(W)==1
SD="(\\ g raw _ [(\\ w (case [#unListData raw] [w w])) (\\ s h t (case [g h] (case t [s s]) unit))])"; assert B.count(SD)==1
def walk_close(s,new,end):  # replace the walk's application by prefix/suffix around its body
    i=s.index("[(\\ w (case [#unListData ins] [w w])) "); d=0
    for j in range(i,len(s)):
        d+=(s[j] in"[(")-(s[j] in"])")
        if d==0: break
    body=s[i+len("[(\\ w (case [#unListData ins] [w w])) "):j]
    return s[:i]+new+body+end+s[j+1:]
R=[]
def add(n,s):
    try: R.append((*P(s),n,s))
    except Exception as e: R.append((1e9,repr(e)[:70],0,n,s))
add("base",B)
for order in itertools.permutations(("open","first","value","search")):
    if order.index("open")>order.index("first"): continue
    b=clean.build(dict(o,order=order))
    for third in ("ins","sg","txr","rem","unit"):
        s=walk_close(b,"[loop ",f" ins {third}]").replace(SD,"(\\ g [loop (\\ s h t (case [g h] (case t [s s]) unit))])")
        add(f"loop outer {order} {third}",f"[(\\ loop {s}) (\\ b raw _ (case [#unListData raw] [b b]))]")
    # search defined over the loop, walk through a case on a list whose head is the inputs
    s=walk_close(b,"[loop "," ins]").replace(SD,"(\\ g raw _ [loop (\\ s h t (case [g h] (case t [s s]) unit)) raw])")
    add(f"loop2 {order}",f"[(\\ loop {s}) (\\ b raw (case [#unListData raw] [b b]))]")
    # search takes only g and the list; callers open the list
    s=b.replace(SD,"(\\ g raw _ (case [#unListData raw] [(\\ w [w w]) (\\ s h t (case [g h] (case t [s s]) unit))]))"); add(f"inner {order}",s)
R.sort(key=lambda r:r[0])
for r in R[:8]: print(*r[:4])
open('candidates/orch/clean3-best.src','w').write(R[0][4]+'\n')
