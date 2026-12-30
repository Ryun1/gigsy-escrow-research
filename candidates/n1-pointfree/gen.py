"""Enumerates point-free / path-sharing rewrites of gigsy-217 and scores each (exact bits + steps). One core."""
import sys, itertools, random, time
sys.path.insert(0,'lab'); import uplc, cost, ctx
DEF={'f0':'0','f1':'1','sq':'00','J':'100','e':'10','cu':'000','g':'101','h01':'01'}
def path(p,x,names):
    # paths apply left to right; fewest function applications
    best={0:(0,x)}
    for i in range(1,len(p)+1):
        c=[(best[j][0]+1,f"[{n} {best[j][1]}]") for j in range(i) if j in best for n in names if DEF[n]==p[j:i]]
        if c: best[i]=min(c)
    return best[len(p)][1]
def build(o):
    names=['f0','f1',*o['comp']]; P=lambda p,x:path(p,x,names)
    H='hd' if o['hd'] else '#headList'; T='#tailList'
    defs={'f0':f"(\\ x (case [#unConstrData x] (\\ _ {H})))",'f1':f"(\\ x [{H} (case [#unConstrData x] (\\ _ {T}))])"}
    done=['f0','f1']
    for n in sorted(o['comp'],key=lambda n:len(DEF[n])): defs[n]=f"(\\ x {path(DEF[n],'x',done)})"; done.append(n)
    lets=[]
    if o['hd']: lets+=['hd','#headList']
    for n in done: lets+=[n,defs[n]]
    if o['id']: lets+=['id','(\\ x x)']
    if o['ada']: lets+=['ada',f"(\\ x [#lookupCoin $ $ [#unValueData {P('1','x')}]])"]; val=lambda x:f"[ada {x}]"
    else: lets+=['ada','[#lookupCoin $ $]']; val=lambda x:f"[ada [#unValueData {P('1',x)}]]"
    I='id' if o['id'] else '(\\ x x)'
    out=P('1','h'); X="(case t [s s])"
    EQ=f"[#equalsData {P('100','h')} {P('00','z')}]"
    nm={0:f"[(\\ z (case c (case {EQ} z) z)) {X}]",1:f"[(\\ z (case (case c {EQ} false) z)) {X}]",
        2:f"[(case c (\\ z (case {EQ} z)) {I}) {X}]"}[o['nm']]
    step={'sht':f"(\\ s h t (case [#equalsData [k h] v] {nm} (case c {out} v)))"}['sht']
    find=('find',f"(\\ k v c raw _ [(\\ w (case [#unListData raw] [w w])) {step}])")
    k=lets.index('ada') if o['late'] else len(lets)
    lets[k:k]=find
    if o['dat']=='datum': d=['datum',P('10','purpose')]; dl=P('1','datum'); cr=P('0','datum'); mk='datum'
    elif o['dat']=='D': d=['D',P('1','purpose')]; dl=P('01','D'); cr=P('00','D'); mk='D'
    else: d=[]; dl=P('101','purpose'); cr=P('100','purpose'); mk='red'
    if o['exact']: mk='red'   # 'datum' as marker is unsafe here: an underpaid award to winner=datum would pass
    ins=f"(case ins [find f0 {P('0','purpose')} false])"
    if o['own']: d+=['own',ins]; fund=f"[#lessThanEqualsInteger {val('own')}"; 
    else: d+=['funded',f"[#lessThanEqualsInteger {val(ins)}]"]; fund="[funded"
    K=f"(\\ o (case {fund} {val('o')}] {mk} {P('0','o')}))"
    S=f"(case signers [find {I} {cr} true])"
    R=f"(case (case tag (case ins (\\ _ {T})) [#lessThanEqualsInteger [#unIData {P('000','range')}] [#unIData {dl}]]) (case fields [find {K}] purpose))"
    if o['exact']==2: fin=f"[#equalsData (case [#unConstrData {P('0',R)}] (\\ t (case t {H} #listData))) {S}]"
    else: fin=f"[#equalsData {P('0',R)} [#constrData zero [#mkCons {S} nil]]]" if o['exact'] else f"[#equalsData {P('00',R)} {S}]"
    return f"""(\\ ctx (let ({' '.join(lets)}) (case (case [#unConstrData ctx] #dropList) (\\ tx rem (case rem (\\ red more (case more (\\ purpose nil
 (case [#unConstrData red] (\\ tag fields (case [#unConstrData tx] (\\ zero ins (case [#dropList 7 ins] (\\ range signers
 (let ({' '.join(d)}) (case {fin} unit))))))))))))))))"""
comps=[c for r in range(4) for c in itertools.combinations(['sq','J','e','cu','g','h01'],r)]
if __name__=='__main__':
    seen={}; t0=time.time()
    for exact in (1,2):
        rows=[]
        for comp,hd,ada,idd,nm,dat,own,late in itertools.product(comps,(0,1),(0,1),(0,1),(0,1,2),('datum','D','in'),(0,1),(0,1)):
            o=dict(comp=comp,hd=hd,ada=ada,id=idd,nm=nm,dat=dat,own=own,late=late,exact=exact)
            s=build(o); t=uplc.parse(s); b=uplc.bits(t)
            if b>1735+(55 if exact else 0): continue
            r=cost.score(t); rows.append((r['award'],r['bits'],r['steps'],(o),s))
        rows.sort(key=lambda r:r[:3]); print(f'EXACT{exact}' if exact else 'HASH',len(rows),f'{time.time()-t0:.0f}s')
        for a,b,st,o,s in rows[:8]: print(a,b,f'{st:.1f}',{k:v for k,v in o.items() if v})
        b=min(rows,key=lambda r:r[1]); print('fewest bits',b[:4])
        open(f"candidates/n1-pointfree/gen-{['hash','exact','exact2'][exact]}.src",'w').write(rows[0][4]+'\n')
