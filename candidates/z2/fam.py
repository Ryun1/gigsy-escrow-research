"""fam.py: writes every combination of the local choices found so far to v/*.src and prices them all at once"""
import itertools,subprocess,re
D='candidates/z2/v/'
def prog(J,F,NN,LO,U1,jk,sgH):
    O="(\\ k x (case [#unConstrData x] (\\ t f (case f k))))"
    S="(\\ f r %s(case [#unListData r] [(\\ p [p p]) (\\ s h t (case [f h] (case t [s s]) h))]))"%("j " if J else "")
    N0="[O (\\ a #headList)]"; N="N" if NN else N0
    n2=lambda x:f"[{N} {x}]" if NN==1 else f"[O (\\ a #headList) {x}]"
    c="[F d]" if F else "c"; dl=n2("d") if F else "[#headList z]"
    lte=f"(\\ i s [#lessThanEqualsInteger [#unIData s] [#unIData {dl}]])"
    sec=lambda l:f"(case {l} (\\ a #headList))"
    if J: sig=f"(case G [S [#equalsData {c}]])"
    else: sig=f"[S [#equalsData {c}] {'sg' if sgH else '[#headList G]'}]"
    fin=f"(case [(case tag (case g #equalsData) {lte}) {sig} [#headList ss]] unit)"
    t1="(\\ i [#equalsData ref [F i]])" if F else "[O (\\ a b [#equalsData ref a])]"
    i=f"[S {t1} in{' '+jk if J else ''}]"
    val=n2(n2(i)) if NN<2 else f"[(\\ N [N [N {i}]]) {N0}]"
    C="[#mkCons [#constrData tag t] m]" if LO else "[#unListData (data 82d87980d87a80)]"
    pay=f"[#constrData tag [#mkCons w [#mkCons {val} {C}]]]"
    outs=f"(case [#tailList T] [S [#equalsData {pay}]])" if J else f"[S [#equalsData {pay}] {sec('T')}]"
    if LO: outs=f"[(\\ j [F w]) {outs}]" if F else f"[O (\\ a b j a) w {outs}]"
    reds="[#headList H]" if sgH and not J else sec("G")
    u=lambda y:f"(case [#tailList [#unMapData {reds}]] error {y})"
    tc=lambda y:y if LO else f"(case t error {y})"
    aw=u(tc(outs)) if U1 else tc(u(outs))
    x=f"(case l (\\ w t {aw}) {'e' if LO else 'v'})"
    if LO: k=f"(case [#unConstrData {x}] (\\ g ss {fin}))"
    elif F: k=f"(case [#unConstrData [F [F {x}]]] (\\ g ss {fin}))"
    else: k=f"[O [O (\\ e m n (case [#unConstrData e] (\\ g ss {fin})))] {x}]"
    disp=f"(case [#unConstrData red] (\\ tag l {k}))"
    if sgH and not J: disp=f"(case G (\\ sg H {disp}))"
    body=f"(case [#dropList 6 T] [O [O (\\ e m n G {disp})]])" if LO else f"(case [#dropList 6 T] (\\ v G {disp}))"
    dd=f"[O (\\ d x y {body})]" if F else f"[O [O (\\ c z x y {body})]]"
    lets=f"O {O} S {S}"+(f" N {N0}" if NN==1 else "")+(" F [O (\\ a b a)]" if F else "")
    return f"(let ({lets}) [O [O (\\ in T r (case r (\\ red p (case p [O (\\ ref q u (case q {dd}))]))))]])\n"
if __name__=="__main__":
    fs=[]
    for J,F,NN,LO,U1,jk,sgH in itertools.product((0,1),(0,1),(0,1,2),(0,1),(0,1),("unit","true","#unIData","T"),(0,1)):
        if not J and jk!="unit" or J and sgH or LO and U1: continue
        n=f"J{J}F{F}N{NN}L{LO}U{U1}{jk.strip('#')}G{sgH}"; open(D+n+'.src','w').write(prog(J,F,NN,LO,U1,jk,sgH)); fs.append(D+n+'.src')
    r=subprocess.run(['candidates/y0/run.sh','price',*fs],capture_output=True,text=True).stdout.split('\n')
    r=[l for l in r if l.startswith('J')]; r.sort(key=lambda l:int(re.search(r'award (\d+)',l)[1]) if 'award' in l and re.search(r'award (\d+)',l) else 10**9)
    print(len(fs)); print("\n".join(r))
