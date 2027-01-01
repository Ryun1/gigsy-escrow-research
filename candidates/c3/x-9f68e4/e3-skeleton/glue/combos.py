#!/usr/bin/env python3
"""combos.py OUTDIR   every combination of hand-written parts of the two families (early-w/a1/m5 and m1), sized exactly, priced and tested by sieve/
Writes OUTDIR/all.tsv (bits, price, verdict, choices) and OUTDIR/all.src.jsonl. Unsound combinations are generated on purpose: the tests throw them out."""
import sys, itertools, json, subprocess, re
from pathlib import Path
H=Path(__file__).resolve().parent; ROOT=H.parents[4]; sys.path[:0]=[str(ROOT/"lab"),str(ROOT/"lab/c3")]
import uplc, cases
SND="(\\ _ #headList)"
LOOP=["(\\ T raw (case [#unListData raw] [(\\ p [p p]) (\\ s h t (case [T h] (case t [s s]) #headList))]))",
      "(\\ T raw [(\\ s [(case [#unListData raw] s) s]) (\\ h t s (case [T h] [(case t s) s] #headList))])"]
OP="(\\ k x (case [#unConstrData x] (\\ _ f (case f k))))"
def OO(k,jj): return f"[J {k}]" if jj else f"[O [O {k}]]"
def value(v,sn,own="own"):
    if v==0: return f"[O {sn} [S [O (\\ r res (case [#equalsData r {own}] false (constr 1 res)))] ins]]"
    return f"[S [O (\\ r res (case [#equalsData r {own}] false (case res [O (\\ _ l _ (constr 1 l))])))] ins]"
def wrap(body,snd,loop,jj):
    return f"(let (O {OP} "+(f"N {SND} " if snd else "")+("J (\\ k [O [O k]]) " if jj else "")+f"S {LOOP[loop]}) {body})"
CONST="[#unListData (data 82d87980d87a80)]"
def early(o):
    order,disp,W,K,Pn,Na,Nb,end,third,Rs,ret,v,dlf,snd,loop,jj=o
    sn="N" if snd else SND; first=lambda x:f"(case [#unConstrData {x}] {sn})"
    outs=f"(case tx {sn})"; tl=end=="TL"
    # award
    w={"named":"w","O":"w","fs":"[#headList fs]"}[W]; tail="cl"
    nd=f"[#constrData {Na} {Nb}]"
    pay=f"[S [#equalsData [#constrData {Pn} [#mkCons {w} [#mkCons {value(v,sn)} [#mkCons {nd} {tail}]]]]] {outs}]"
    c="c" if W in("O","fs") else first("w")
    key=f"[{pay} (case [#unConstrData {c}] #dropList)]" if K=="drop" else f"(case [#unConstrData {c}] (\\ kt {pay}))"
    e=(" ex" if Nb=="ex" else "") if tl else ""
    if tl and Nb!="ex": e=" _"
    fin="#tailList" if tl else "#chooseList"
    chk=f"(case [#equalsData C {key}] {fin})"
    if W=="named": A=f"(\\ w{e} {chk})"
    elif W=="O": A=f"(\\ w{e} [O (\\ c _ {chk}) w])"
    else: A=f"[O (\\ c _{e} {chk})]"
    # refund: waiting = [MAP] or [tail, third]
    dl="[#unIData [#headList dl]]"
    cmp=lambda s,r: (f"(case [#lessThanEqualsInteger [#unIData {s}] {dl}] {r})" if dlf==0 else f"(case dl (\\ d _ (case [#lessThanEqualsInteger [#unIData {s}] [#unIData d]] {r})))")
    n=1 if tl else 2
    if Rs=="wait":
        if tl or third!="bnd": return None
        R=f"(\\ _ [O (\\ q _ {cmp('q',ret)})])"
    elif Rs=="O": R="(\\ "+"_ "*n+f"[O (\\ q _ {cmp('q',ret)}) bnd])"
    elif Rs=="Oin": R=f"[O (\\ q _ {cmp('q','(\\ '+'_ '*n+ret+')')}) bnd]"
    else: R=cmp(first("bnd"),"(\\ "+"_ "*n+ret+")")
    D=f"(case fs {A} {R})" if disp=="fs" else f"(case tag (case fs {A}) {R})"
    U=lambda x:f"(case [#unConstrData red] (\\ tag fs {x}))"
    MAP="[#unMapData (case g [S [#equalsData C]])]"
    if order=="E":
        X=f"[{D} {MAP}]" if tl else f"[(case {MAP} (\\ _ {D})) {third}]"
    elif order=="La":   # redeemer opened outside
        X=U(f"[{D} {MAP}]") if tl else U(f"[(case {MAP} (\\ _ {D})) {third}]")
    else:               # redeemer opened innermost
        if tl: X=f"[{U(D)} {MAP}]"
        else:
            if third=="fs": return None
            X=f"[(case {MAP} (\\ _ {U(D)})) {third}]"
    core=f"(case [#dropList 6 tx] {OO(f'(\\ bnd cl _ g (case {X} error unit))',jj)})"
    dat=f"(\\ own opt _ (case opt {OO(f'(\\ C dl nil _ {core})',jj)}))"
    b=f"(case cr (\\ red (case [#unConstrData red] (\\ tag fs more (case more [O {dat}])))))" if order=="E" else f"(case cr (\\ red more (case more [O {dat}])))"
    return wrap(OO(f"(\\ ins tx cr {b})",jj),snd,loop,jj)
def earlies():
    for o in itertools.product(["E","La","Li"],["fs","tag"],["named","O","fs"],["P","drop"],["kt","tag"],["kt","tag"],["nil","ex"],["CL","TL"],["bnd","fs","dl","red"],["wait","O","Oin","first"],["tag","fs"],[0,1],[0,1],[0,1],[0],[0]):
        order,disp,W,K,Pn,Na,Nb,end,third,Rs,ret,v,dlf,snd,loop,jj=o
        if K=="drop" and "kt" in(Pn,Na): continue
        if end=="TL" and third!="bnd": continue
        if end=="CL" and Nb=="ex": continue
        yield o
def m1(o):
    ndns,cn,third,order,wv,dlf,v,sel,snd,loop,jj=o
    sn="N" if snd else SND; first=lambda x:f"(case [#unConstrData {x}] {sn})"; outs=f"(case tx {sn})"
    nd={"const":CONST,"low":"[O (\\ _ cl [#mkCons [#constrData tag nil] cl]) low]","low2":f"[#mkCons [#constrData tag nil] (case [#unConstrData low] (\\ _ #tailList))]","cl":"[#mkCons [#constrData tag nil] cl]"}[ndns]
    pay=f"[S [#equalsData [#constrData kt [#mkCons w [#mkCons {value(v,sn)} {nd}]]]] {outs}]"
    if ndns=="const" and wv: pay=f"[S [#equalsData [#constrData kt [#mkCons w [#mkCons {value(v,sn)} {nd}]]]] {outs}]"
    A=f"[#equalsData C (case [#unConstrData c] (\\ kt {pay}))]"
    dl="[#unIData [#headList dl]]"; R=f"[#lessThanEqualsInteger [#unIData c] {dl}]" if dlf==0 else "(case dl (\\ d _ [#lessThanEqualsInteger [#unIData c] [#unIData d]]))"
    start={"tag":"(case tag red low)","fs":"(case fs (\\ _ _ red) low)"}[sel]
    body=f"(case (case tag {A} {R}) #chooseList)"
    if cn=="O": desc=f"[O (\\ w [O (\\ c _ {body}) w]) {start}]"
    else: desc=f"[O (\\ w (case {first('w')} ...))]"; return None
    MAP="[#unMapData (case g [S [#equalsData C]])]"
    if third=="wait":
        if sel=="fs": return None
        X={"La":f"(case [#unConstrData red] (\\ tag (case {MAP} (\\ _ {desc}))))"}.get(order)
        if X is None: return None
    else:
        U=lambda x:f"(case [#unConstrData red] (\\ tag fs {x}))"
        if order=="E": X=f"[(case {MAP} (\\ _ {desc})) fs]"
        elif order=="La": X=U(f"[(case {MAP} (\\ _ {desc})) fs]")
        else: X=f"(case {MAP} (\\ _ "+U(f"(\\ t [{desc} t fs])")+"))"
    core=f"(case [#dropList 6 tx] [O (\\ low _ g (case {X} error unit))])" 
    if ndns=="cl": return None
    dat=f"(\\ own opt _ (case opt {OO(f'(\\ C dl nil _ {core})',jj)}))"
    b=f"(case cr (\\ red (case [#unConstrData red] (\\ tag fs more (case more [O {dat}])))))" if order=="E" else f"(case cr (\\ red more (case more [O {dat}])))"
    return wrap(OO(f"(\\ ins tx cr {b})",jj),snd,loop,jj)
def m1s(): yield from itertools.product(["const","low","low2"],["O"],["wait","push"],["E","La","Li"],[0],[0,1],[0,1],["tag","fs"],[0,1],[0],[0])
def sieve(srcs,out,cap=1e9):
    tk=out/"p.tok"; tk.write_text("\n".join(cases.tok(uplc.parse(s)) for s in srcs)+"\n")
    r=subprocess.run([str(ROOT/"candidates/c3/x-398a15/escrow/sieve/target/release/moves"),str(ROOT/"lab/c3/work/escrow.cases"),str(tk),"--sieve","--cap",str(cap)],capture_output=True,text=True)
    tk.unlink()
    if r.returncode: print(r.stderr[-500:],r.stdout[-300:])
    return [l.split() for l in r.stdout.splitlines() if re.match(r"\d+ ",l)]
if __name__=="__main__":
    out=H/sys.argv[1]; out.mkdir(exist_ok=True); L=[]
    for fam,f,it in(("early",early,earlies()),("m1",m1,m1s())):
        for o in it:
            s=f(o)
            if s: L.append((uplc.bits(uplc.parse(s)),fam+" "+" ".join(map(str,o)),s))
    L.sort(key=lambda x:x[0]); print(len(L),"programs, bits",L[0][0],"to",L[-1][0])
    L=[x for x in L if x[0]<=1500]; print(len(L),"of at most 1500 bits")
    r=sieve([x[2] for x in L],out); rows=[]
    for (i,b,p,verd) in r: rows.append((verd,p,int(b),L[int(i)][1],L[int(i)][2]))
    rows.sort(key=lambda x:(x[0]!="right",float(x[1]) if x[1]!="-" else 1e9))
    (out/"all.tsv").write_text("".join(f"{v}\t{p}\t{b}\t{o}\n" for v,p,b,o,_ in rows)); (out/"right.jsonl").write_text("".join(json.dumps([p,b,o,s])+"\n" for v,p,b,o,s in rows if v=="right"))
    from collections import Counter; print(Counter(x[0] for x in rows)); print("least bits right:",sorted({(b) for v,p,b,o,_ in rows if v=="right"})[:12])
    for x in rows[:15]: print(*x[:4])
