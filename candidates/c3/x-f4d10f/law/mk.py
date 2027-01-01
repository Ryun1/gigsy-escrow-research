"""mk.py: the counter, put together from pieces, so that each choice can be priced apart"""
import itertools, subprocess, sys
D='/Users/xxxx/auto-research/gigsy-escrow-research/candidates/c3/x-f4d10f/law/'
def make(u=1, sf=1, ww=1, h=1, pair=0, l3=0):
    H="H" if h else "#headList"; U=(lambda x:f"[u {x}]") if u else (lambda x:f"(case [#unConstrData {x}] #dropList)")
    W=(lambda x:f"[W {x}]")
    me,O=("[%s sf]"%H,f"(case sf (\\ _ {H}))") if sf else ("me",f"[{H} opt]")
    G=lambda x:f"(case [#unConstrData {x}] (\\ _ {H}))"     # the first field, whatever the tag
    N=f"[#unIData {G(O)}]"; NP=f"[#unIData {G(f'[{H} dt]')}]"
    A3=G("x3")
    L3=f"(\\ s2 l2 (case l2 (\\ x3 (case [#equalsData {A3} addr] {W('s2')})) unit))"
    chk=f"(case [#equalsData val [{H} vt]] error (case [#subtractInteger {NP} {N}] error {L3}))"
    F2=f"(\\ s1 l (case l (\\ x2 (case {U('x2')} (\\ a2 t2 {W(f'(case t2 (\\ val dt (case [#equalsData a2 addr] s1 {chk})))')})))))"
    L1=f"(\\ s x r (case {U('x')} (\\ ref o1 (case {U(f'[{H} o1]')} (\\ addr vt (case [#equalsData ref {me}] (case r {W('s')}) [W {F2} [#unListData (case txr (\\ _ {H}))]]))))))"
    inner=f"(case {U('tx')} (\\ ins txr (case [#tailList [#unMapData [{H} [#dropList 8 txr]]]] error (case [#unListData ins] {W(L1)}))))"
    if not sf: inner=f"(case sf (\\ me opt {inner}))"
    body=f"(\\ tx ri (case [#unConstrData (case ri (\\ _ {H}))] (\\ _ sf {inner})))"
    lets=("H #headList " if h else "")+"W (\\ f [f f])"
    p=f"(case {U('c')} (let ({lets}) {body}))"
    if u: p=f"(let (u (\\ p (case [#unConstrData p] #dropList))) {p})"
    return f"(\\ c {p})"
if __name__=="__main__":
    for u,sf,h in itertools.product((0,1),(0,1),(0,1)):
        f=D+f"c-{u}{sf}{h}.src"; open(f,"w").write(make(u,sf,1,h)+"\n"); print(subprocess.run([D+"p.sh","counter",f],capture_output=True,text=True).stdout.strip())
