"""shifts.py: every rewrite I know of pick3, built alone and measured (bits before the constant, bits after, run), then all combinations by adding up."""
import re, subprocess, sys, itertools
from gen import *
sys.path[:0]=[str(D.parents[3]/'lab'),str(D.parents[1]/'x-f4d10f/law')]
import uplc
def split(s):
    t=uplc.parse(s); pos=[]
    def walk(t,at):
        k=t[0]
        if k in("lam","force","delay"): return walk(t[1],at+4)
        if k=="app": return walk(t[2],walk(t[1],at+4))
        if k in("case","constr"):
            at=walk(t[1],at+4) if k=="case" else at+12
            for b in t[2]: at=walk(b,at+1)
            return at+1
        if k=="con" and t[1]=="data": pos.append((at+10,uplc.bits(t,at)))
        return uplc.bits(t,at)
    n=walk(t,24); a,e=pos[0]; return a,n-e,7-a%8,n   # before, after, padding, total
def close(s): return s+')'*(s.count('(')-s.count(')'))
P3=close(F['pick3']); S8=close(F['s8h'])
def sub(s,*prs):
    for a,b,n in prs:
        assert s.count(a)>=1,(a[:60]); s=s.replace(a,b,n) if n else s.replace(a,b)
    return s
SND=r"(\ _ #headList)"
def let(s,name,d): return s.replace("(let (W ",f"(let ({name} {d} W ",1)
def nth(s,a,b,idx):
    parts=s.split(a); out=parts[0]
    for i,p in enumerate(parts[1:]): out+=(b if i in idx else a)+p
    return out
V={}
V['c-by-O']=close(F['pick2'])
V['dl-case']=sub(P3,("[#headList dl]",r"(case dl (\ d _ d))",0))
V['s8-form']=S8
V['s8-form+eq-swap']=close(prog(RG,tail(rf"[O (\ w (case (case [#unConstrData {C1}] (\ kt cs (case tag [#equalsData [{pay('kt',CON)} cs] cre] {less('[#headList cs]')}))) #chooseList)) (case tag red rg)]")))
V['s8-form+c-by-O']=close(F['s8'] if 's8' in F else prog(RG,tail(rf"[O (\ w [O (\ c _ (case (case [#unConstrData c] (\ kt cs (case tag [#equalsData cre [{pay('kt',CON)} cs]] {less('[#headList cs]')}))) #chooseList)) w]) (case tag red rg)]")))
V['opt-by-head']=sub(P3,(r"(\ own opt _ (case opt [O [O (\ cre dl nil _ ",r"(\ own opt _ [[O [O (\ cre dl nil ",1)); 
i=V['opt-by-head'].rindex("]]))]))))]])"); V['opt-by-head']=V['opt-by-head'][:i]+"]] [#headList opt]])]))))]])"
V['name-E']=sub(P3,("[#equalsData cre]","E",0),(r"(\ cre dl nil _ ",r"(\ cre dl nil _ [(\ E ",1)); i=V['name-E'].rindex(")]]))]))))]])"); V['name-E']=V['name-E'][:i]+") [#equalsData cre]])]]))]))))]])"
n=P3.count("#headList"); body,defs=P3,None
for name,a,d in (('H','#headList','#headList'),('N',SND,SND)):
    c=P3.count(a)
    for r in range(1,c+1):
        for idx in itertools.combinations(range(c),r):
            V[f"name-{name}{''.join(map(str,idx))}"]=let(nth(P3,a,name,idx),name,d)
V['O-sndPair']=P3.replace(O,"(\\ k x (case [#sndPair [#unConstrData x]] k))")
V['O-ff']=P3.replace(O,r"(\ k x (case (case [#unConstrData x] (\ _ f f)) k))")
V['J-double']=let(P3.replace("[O [O (\\ ins",r"[J (\ ins").replace("[O [O (\\ cre",r"[J (\ cre"),'Z','unit') if 0 else None
V['outs-tail']=sub(P3,(OUTS,"[#headList [#tailList tx]]",0))
V['kt-dispatch-PAY-tag']=sub(P3,("[#constrData kt","[#constrData tag",1),("(case tag [W","(case kt [W",1))
if __name__=='__main__':
    b0,a0,p0,n0=split(P3); T={}; out=D/'shifts'; out.mkdir(exist_ok=True)
    def run(s,n):
        f=out/f'{n}.src'; f.write_text(s+'\n')
        r=subprocess.run(['lab/c3/moves.sh','escrow',str(f),'--check'],cwd=D.parents[3],capture_output=True,text=True).stdout
        m=re.search(r'approx ([\d.]+) (\d+) bits \| (\d+) of',r)
        return float(m[1])-44*(int(m[2])//8+3), int(m[3])
    base,_=run(P3,'pick3'); print('pick3',b0,a0,p0,n0,round(base,2))
    for n,s in V.items():
        if s is None: continue
        b,a,p,t=split(s)
        if n.startswith('name-') and n[5] in 'HN' and len(n)>6 and not (n.endswith(('012345','012')) or b-b0+a-a0<=7): r,w=None,None
        else: r,w=run(s,n)
        T[n]=(b-b0,a-a0,None if r is None else r-base,w)
        if r is not None: print(f"{n:22s} before {b-b0:+4d} after {a-a0:+4d} real {b-b0+a-a0:+3d} padding {p} total {t} run {r-base:+7.2f} wrong {w}")
    ok={k:v for k,v in T.items() if v[3] in(0,None)}
    print('\nbest combinations of up to four, one naming of each kind, by total bits (run not limited):')
    kind=lambda n: 'form' if n.startswith('s8') else n[:6]
    res=[]
    for r in range(1,5):
        for c in itertools.combinations(ok,r):
            if len({kind(x) for x in c})<r: continue
            db=sum(ok[x][0] for x in c); da=sum(ok[x][1] for x in c); ru=sum(ok[x][2] or 0 for x in c)
            res.append((n0-p0+db+da+(p0-db)%8,round(ru,1),db,da,c))
    res.sort()
    for x in res[:12]: print(*x)
    print('with at most 16.2 more to run:'); [print(*x) for x in [y for y in res if y[1]<=16.2][:12]]
    print(len(res),'combinations; at 1487 or less within 16.2:',sum(x[0]<=1487 and x[1]<=16.2 for x in res))
