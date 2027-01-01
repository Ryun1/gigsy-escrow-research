"""combos.py: prices the equal-sized choices of the d layout together (no search: a fixed product of hand choices)"""
import sys,itertools,json; R='/Users/xxxx/auto-research/gigsy-escrow-research/'; sys.path[:0]=[R+'lab',R+'lab/r2']
import uplc,engine
d=json.load(open(R+'lab/c3/work/shop.json')); score=[[engine.uncbor(bytes.fromhex(c)) for c in r['runs']] for r in d['rows'] if r['scored']]
def price(src):
    t=uplc.parse(src)
    class P: pass
    p=P(); p.term=t; p.bits=uplc.bits(t); p.size=uplc.size(t); p.spare=0; p.f=engine.comp(t); s=engine.score(p,score)
    return (s['award'] if s else None,p.size,p.bits,s and s['steps'])
def build(A,B,C,D,F):
    nil=2+(B=='tail')                           # nils the datum chain hands on
    out=nil if D=='named' else 0               # what a hit must still swallow after the outputs' tail
    hit='[#dropList 6]'; k=out+(C=='l' or F=='late')
    if k: hit='(\\ '+'_ '*k+hit+')'
    P='[#unIData [#headList rest]]'; V='[#lookupCoin $ $ [#unValueData [#headList val]]]'
    miss='[s s]' if C=='l' else '(\\ r (case r [s s]))' if F=='late' else '(case r [s s])'
    eq='[#equalsData addr seller]'
    test=f'(case (case {eq} true [#lessThanInteger {V} {P}]) {hit} {miss})' if A=='lt' else f'(case (case {eq} false [#lessThanEqualsInteger {P} {V}]) {miss} {hit})'
    k_=f'[o (\\ addr val {"r " if C!="l" and F!="late" else ""}{test})]'
    f=f'(\\ s l (case l {k_}))' if C=='l' else f'(\\ s {k_})'
    st='[s s [#unListData outs]]' if C=='l' else '(case [#unListData outs] [s s])'
    if D!='named': st='(\\ '+'_ '*nil+f'outs {st})'
    ch=f'[o [o [o (\\ seller rest [(\\ s {st}) {f}])]]]'
    w=f'(case [#tailList ri] {ch})' if B=='tail' else f'[{ch} (case ri (\\ _ #headList))]'
    if D=='named': w=f'(\\ outs {w})'
    return f'[(\\ o [o [o (\\ _ t ri (case [#tailList [#unMapData [#headList (case [#tailList t] {w})]]] error unit))]]) (\\ k x (case (case [#unConstrData x] #dropList) k))]'
if __name__=='__main__':
    L=[]
    for x in itertools.product(('lt','le'),('tail','head'),('r','l'),('passed','named'),('early','late')):
        if x[2]=='l' and x[4]=='late': continue
        s=build(*x); L.append((*price(s),x,s))
    L.sort(key=lambda z:(z[0] is None,z[0]))
    for i,z in enumerate(L):
        print(*z[:5])
        if i<3: open(f'v/combo{i}.src','w').write(z[5]+'\n')
