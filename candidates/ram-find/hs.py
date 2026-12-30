"""Spelling options times every let order and grouping (alignment) on the 12,769 design. Targets: 1719 bits at rt<=3179, or 1727 at rt<=3135."""
import sys,itertools; sys.path[:0]=['candidates/ram-find','candidates/auto','lab']
from core import *
import hd2
D0=dict(hd2.DEF); BASE=hd2.main(dict(ls=0,fin=0))
def sub(s,a,b): assert s.count(a)==1,(a,s.count(a)); return s.replace(a,b)
E_="[#equalsData [#constrData tag [#mkCons creator rest]] [fst w]]"
RF="[fst [fst [fst range]]]"
OPT=dict(
 chk=("cons","ld"),
 u=("case","snd","drop"),
 fst=("fst","chain","k1"),
 uu=(0,1),
 out=("false","mark"),
 miss=("ref","walk1"),
 search=("walk","raw","own"),
 inw=("walk","inl"),
 seq=(0,1),
)
def spell(o):
    D=dict(D0); b=BASE; dep=dict(lov=(),u=(),walk=(),search=("walk",),fst=("u",))
    if o['chk']=="ld": b=sub(b,E_,"[#equalsData creator (case [#unConstrData [fst w]] (\\ t (case t #headList #listData)))]")
    if o['u']=="snd": D['u']="(\\ k x (case [#sndPair [#unConstrData x]] k))"
    if o['u']=="drop": return None
    if o['fst']=="chain":
        b=sub(b,RF,"[u [u [u (\\ a _ _ _ a)]] range]"); i=b.index("(case fields (\\ w rest "); 
        a="(case fields (\\ w rest "; d=1; j=i+len(a)
        while d>0: d+=b[j] in "(["; d-=b[j] in ")]"; j+=1
        inner=b[i+len(a):j-1]; inner=inner.replace("[fst w]","wc"); b=b[:i]+a+"[u (\\ wc _ "+inner+") w])"+b[j:]
        del D['fst']; del dep['fst']
    if o['fst']=="k1":
        D['k1']="(\\ a _ a)"; D['fst']="[u k1]"; dep['k1']=(); dep['fst']=("u","k1"); b=sub(b,"[#headList dl]","(case dl k1)")
    if o['uu']:
        D['uu']="(\\ k [u [u k]])"; dep['uu']=("u",)
        def close(x,i):
            d=0
            while True:
                d+=x[i] in "(["; d-=x[i] in ")]"; i+=1
                if d==0: return i
        i=0
        while True:
            i=b.find("[u [u ",i)
            if i<0: break
            j=close(b,i+3)            # end of the inner "[u K]"
            if b[j]=="]": K=b[i+6:j-1]; b=b[:i]+"[uu "+K+"]"+b[j+1:]
            i+=4
    if o['out']=="mark": b=sub(b,"(case [#equalsData a w] false [#lessThanEqualsInteger (case or lov) (case r lov)])","[#equalsData (case [#lessThanEqualsInteger (case or lov) (case r lov)] red a) w]")
    if o['miss']!="ref": return None
    if o['search']=="raw": D['search']="(\\ g raw _ [walk (\\ s h t (case [g h] (case t [s s]) unit)) raw])"
    if o['search']=="own": D['search']="(\\ g raw _ [(\\ w (case [#unListData raw] [w w])) (\\ s h t (case [g h] (case t [s s]) unit))])"; dep['search']=()
    if o['inw']=="inl":
        i=b.index("[walk (\\ s "); d=0; j=i
        while True:
            d+=b[j] in "(["; d-=b[j] in ")]"; j+=1
            if d==0: break
        body=b[i+6:j-1]; assert body.endswith(" ins"); b=b[:i]+"[(\\ w9 (case [#unListData ins] [w9 w9])) "+body[:-4]+"]"+b[j:]
    if o['search']=="own" and o['inw']=="inl": del D['walk']; del dep['walk']
    if o['seq']: 
        i=b.index("[(\\ _ (case sg "); d=0; j=i
        while True:
            d+=b[j] in "(["; d-=b[j] in ")]"; j+=1
            if d==0: break
        S="(case sg [search [#equalsData creator]])"; body=b[i:j]; inw=body[len("[(\\ _ "+S+") "):-1]; b=b[:i]+f"(case {S} [(\\ _ unit) {inw}])"+b[j:]
    return b,D,dep
def do(vs):
    o=dict(zip(OPT,vs)); r=spell(o)
    if r is None: return []
    b0,D,dep=r; N=list(D); out=[]; rt=None
    for p in itertools.permutations(N):
        if any(p.index(d)>p.index(n) for n in N for d in dep[n]): continue
        for cuts in itertools.product((0,1),repeat=len(N)-1):
            gs=[[p[0]]]; bad=False
            for n,c in zip(p[1:],cuts):
                if c and not any(d in gs[-1] for d in dep[n]): gs[-1].append(n)
                elif c: bad=True; break
                else: gs.append([n])
            if bad: continue
            b=b0
            for g in reversed(gs): b="["+f"(\\ {' '.join(g)} {b}) "+" ".join(D[n] for n in g)+"]"
            t=named(uplc.parse(b)); 
            if rt is None:
                rt=runtime(comp(t))
                if rt is None: return [("FAIL",o)]
            n=bitsof(t); out.append((award(n,rt),n,round(rt,1),{k:v for k,v in o.items() if v!=OPT[k][0]},p,cuts,b))
    return sorted(out,key=lambda r:r[:2])[:1]
if __name__=="__main__":
    import multiprocessing as mp
    with mp.get_context("fork").Pool(2) as P_: R=[r for l in P_.imap_unordered(do,itertools.product(*OPT.values()),chunksize=2) for r in l]
    F=[r for r in R if r[0]=="FAIL"]; R=sorted((r for r in R if r[0]!="FAIL"),key=lambda r:r[:2]); print(len(R),"spellings",len(F),"fail",F[:2]); S=suite(300,5)
    for r in R[:8]: f=comp(named(uplc.parse(r[6]))); print(f"{r[0]:.1f} smooth {5.5*r[1]+r[2]:.1f}",*r[1:4],'diffs',sum(allowed(f,c)!=w for c,w in S))
    print("fewest bits"); [print(*r[1:4]) for r in sorted(R,key=lambda r:(r[1],r[2]))[:6]]; print("fastest"); [print(*r[1:4]) for r in sorted(R,key=lambda r:r[2])[:4]]
    open('candidates/ram-find/hs-best.src','w').write(R[0][6]+"\n")
