"""mix.py: every combination of the spellings of pick3/s8h, sized; the promising sizes are written to mix/ and priced."""
import itertools, subprocess, re, sys
from gen import *
sys.path.insert(0,str(D.parents[3]/'lab')); import uplc
sys.path.insert(0,str(D.parents[1]/'x-f4d10f/law'))
LOOPS=[W, r"(\ test raw [(\ s [(case [#unListData raw] s) s]) (\ h t s (case [test h] [(case t s) s] #headList))])"]
OS=[O, r"(\ k x (case (case [#unConstrData x] (\ _ f f)) k))"]
def body(form,v,c1,eq,own,dl):
    dld="[#unIData [#headList dl]]"
    le=lambda x: f"[#lessThanEqualsInteger [#unIData {x}] {dld}]"
    if dl: le=lambda x: f"(case dl (\\ d _ [#lessThanEqualsInteger [#unIData {x}] [#unIData d]]))"
    e="[#equalsData r own]" if own else "[#equalsData own r]"
    find=f"[W [O (\\ r res (case {e} false (constr 1 res)))] ins]"
    val=f"(case [#unConstrData {find}] (\\ _ #headList))" if v else f"[O (\\ _ #headList) {find}]"
    P=f"[W [#equalsData [#constrData kt [#mkCons w [#mkCons {val} {CON}]]]] {OUTS}]"
    EQ=lambda x: f"[#equalsData {x} cre]" if eq else f"[#equalsData cre {x}]"
    c="c" if c1 else C1; X=f"[#unConstrData {c}]"
    if form=='pick': r=f"(case [(case tag [#equalsData cre] (\\ v {le('v')})) (case {X} (\\ kt (case tag {P} #headList)))] #chooseList)"
    if form=='s8': r=f"(case (case {X} (\\ kt cs (case tag {EQ(f'[{P} cs]')} {le('[#headList cs]')}))) #chooseList)"
    if form=='s8in': r=f"(case {X} (\\ kt cs (case (case tag {EQ(f'[{P} cs]')} {le('[#headList cs]')}) #chooseList)))"
    if form=='fn': r=f"(case (case {X} (\\ kt (case tag (\\ cs {EQ(f'[{P} cs]')}) (\\ cs {le('[#headList cs]')})))) #chooseList)"
    if form=='s8hd': r=f"(case (case {X} (\\ kt cs (case tag {EQ(f'[{P} cs]')} (case cs (\\ v _ {le('v')}))))) #chooseList)"
    if form=='mid': r=f"(case (case tag {EQ(f'(case {X} (\\ kt {P}))')} {le(f'(case {X} (\\ _ #headList))')}) #chooseList)"
    return rf"[O (\ w {'[O (\\ c _ '+r+') w]' if c1 else r}) (case tag red rg)]"
if __name__=='__main__':
    out=D/'mix'; out.mkdir(exist_ok=True); L=[]
    for form,v,c1,eq,own,dl,lo,op in itertools.product(['pick','s8','s8in','fn','s8hd','mid'],(0,1),(0,1),(0,1),(0,1),(0,1),(0,1),(0,1)):
        if own==0 or (form=='pick' and eq): continue
        s=prog(RG,tail(body(form,v,c1,eq,own,dl)),w=LOOPS[lo],o=OS[op]); s+=')'*(s.count('(')-s.count(')'))
        b=uplc.bits(uplc.parse(s)); n=f"{form}-v{v}c{c1}e{eq}d{dl}l{lo}o{op}"; L.append((b,n)); (out/f'{n}.src').write_text(s+'\n')
    res=[]
    for b,n in sorted(L):
        if b>1500: continue
        r=subprocess.run(['lab/c3/moves.sh','escrow',str(out/f'{n}.src'),'--check'],cwd=D.parents[3],capture_output=True,text=True).stdout
        m=re.search(r'approx ([\d.]+) (\d+) bits \| (\d+) of',r); res.append((float(m[1]),int(m[2]),int(m[3]),n) if m else (9e9,b,-1,n))
    for r in sorted(res)[:25]: print(*r)
    print(len(L),'sized',len(res),'priced; least bits',sorted(L)[:8])
