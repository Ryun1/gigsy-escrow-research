#!/usr/bin/env python3
"""glue.py [SLACK=30] [OUTDIR]   the escrow as an exact planning problem: every order of openings, every choice of what is named and what waits on the stack, every dispatch,
every place for each proof and every ending, for one search helper S and one opener O. The big parts (own value, payment, comparisons) are fixed text with holes.
Finds the least smooth cost (5.5 a bit + run), then lists every plan within SLACK of it, writes them out as programs and tests them with sieve/ (the planner may be too trusting; the tests aren't)."""
import sys, json, re
from functools import lru_cache
from pathlib import Path
sys.setrecursionlimit(100000)
H=Path(__file__).resolve().parent; ROOT=H.parents[3]; sys.path[:0]=[str(ROOT/"lab"),str(ROOT/"lab/c3")]
import uplc
SND="(\\ _ #headList)"; NAMED=False
STEP=100*.0577+16000*.0000721
BC={k:v[0]*.0000721+v[1]*.0577 for k,v in uplc.FLAT.items()}
class AnyEnv(list):
    pass
@lru_cache(None)
def frag(txt):
    """(bits, run) of a fragment whose free names are 12-bit variables; every node runs once except under error/false; O and S calls add their own work"""
    import re
    names=sorted(set(re.findall(r"[A-Za-z][A-Za-z0-9_|]*",re.sub(r"\(data [0-9a-f]*\)|#\w+","",txt)))-{"case","constr","error","unit","true","false","nil","let","data","_"})
    env=names+["_"]; t=uplc.conv(uplc.read(uplc.tokens(txt)),env); b=uplc.bits(t,0) if "(data" not in txt else uplc.bits(t,0)
    def run(t):
        k=t[0]
        if k=="error" or (k=="con" and t[2] is False): return 0
        r=STEP
        if k=="lam": return r+run(t[1])
        if k=="force": return r+run(t[1])
        if k=="builtin": return r+BC.get(t[1],0)
        if k=="app": return r+run(t[1])+run(t[2])
        if k=="case": return r+run(t[1])+sum(run(x) for x in t[2])
        if k=="constr": return r+sum(run(x) for x in t[2])
        if k=="var" : return r+(10*STEP+BC["unConstrData"] if t[2]=="O" else 0)
        return r
    return b,run(t)
# what a named helper does once it's called: the same steps as written out, and for first three more
SNDRUN=frag(SND)[1]-frag("snd")[1]; FIRSTRUN=frag("(case [#unConstrData q] "+SND+")")[1]-frag("[first q]")[1]+3*STEP
@lru_cache(None)
def cost(txt,w):
    b,r=frag(txt); n=txt.count("HOLE"); b-=12*n
    r+=len(re.findall(r"\bsnd\b",txt))*SNDRUN+txt.count("[first ")*FIRSTRUN; return b,5.5*b+w*(r-n*STEP)
# ---------- what a value is, on each path ----------
# records opened by O: value -> (first field, list of the rest)
REC={"ctx":("tx","crl"),"tx":("ins","txr"),"info":("own","optl"),"some":("datum","n1"),"datum":("C","dl"),"range":("low","ups"),"low":("bnd","cl"),"red":("w","ex"),"w":("c","stk"),"bnd":("s","n4"),"c":("key","cfr")}
LST={"crl":("red","more"),"more":("info","n3"),"optl":("some","n2"),"g":("sigs","g2"),"fs":("w","ex"),"rgl":("range","g"),"cf":("key","cfr"),"sl":("s","n4"),"dl":("d","n5")}
PAIR={"red":("T","fs"),"c":("K","cf"),"bnd":("BT","sl")}
CONS={"crl","more","optl","g","rgl","dl","ups","cl","stk"}      # certainly not empty
NIL={"n1","n2","n3","n4","n5"}
LISTS=set(LST)|CONS|NIL|{"ex","tail","maplist","cfr"}
@lru_cache(None)
def side(v,p):
    if "|" not in v: return v
    a,r=v.split("|"); return a if p=="A" else r
@lru_cache(None)
def sides(v,p): return [side(v,"A"),side(v,"R")] if p=="B" else [side(v,p)]
def join(a,r): return a if a==r else a+"|"+r
@lru_cache(None)
def _opened(v,p,tab,forbid_award_bnd=True):
    ss=sides(v,p)
    tab={'R':REC,'L':LST,'P':PAIR}[tab]
    if any(s not in tab for s in ss): return None
    if p in "BA" and side(v,"A") in("bnd",): return None      # an award may have no start
    if p in "BR" and side(v,"R") in("red","fs"): return None   # a refund's redeemer has no fields
    if p=="A": return tab[ss[0]]
    if p=="R": return tab[ss[-1]]
    return tuple(join(x,y) for x,y in zip(tab[ss[0]],tab[ss[1]]))
def opened(v,p,tab): return _opened(v,p,'R' if tab is REC else 'L' if tab is LST else 'P')
def vn(v): return "v_"+v.replace("|","_or_")
@lru_cache(None)
def find(env,m,p):
    """a named variable that means m on this path"""
    for v in env:
        if all(s==m for s in sides(v,p)): return v
    return None
def data(env,m,p,deep=2):
    """ways to write the Data value m: (text)"""
    o=[]; v=find(env,m,p)
    if v: return [vn(v)]
    for l,(h,t) in LST.items():
        if h==m and p!="B" or h==m and l in CONS:
            if l=="fs" and p!="A": continue
            u=find(env,l,p)
            if u: o.append(f"[#headList {vn(u)}]")
    if deep:
        for r,(h,t) in REC.items():
            if h==m and not (r=="bnd" and p!="R") and not (r=="red" and p!="A"):
                for x in data(env,r,p,deep-1): o.append(f"(case [#unConstrData {x}] SND)")
    return o
VAL="[O SND [S [O (\\ r res (case [#equalsData r OWN] false (constr 1 res)))] INS]]"
CONST="[#unListData (data 82d87980d87a80)]"
AWV={'C','own','ins','txr','w','red','fs','c','K','cf','T','ex','cl','low','range','n1','n2','n3','n4','n5'}
def awards(env,p): return _awards(frozenset(v for v in env if any(x in AWV for x in sides(v,p))),p)
@lru_cache(None)
def _awards(env,p,named=None):
    """comparisons for an award: (text of [equalsData C key], facts it proves)"""
    g=lambda m: find(env,m,p)
    if not(g("C") and g("own") and g("ins") and g("txr")): return []
    o=[]; val=VAL.replace("OWN",vn(g("own"))).replace("INS",vn(g("ins"))); outs=f"(case {vn(g('txr'))} SND)"
    nil=next((vn(v) for v in env if all(s in NIL for s in sides(v,p))),"nil"); T=g("T"); ex=g("ex"); K=g("K")
    ws=data(env,"w",p)[:2]; cs=data(env,"c",p) if not K else [None]
    cls=[]
    if g("cl"): cls.append(("{}",vn(g("cl"))))
    elif g("low"): cls.append((f"[O (\\ _ clx {{}}) {vn(g('low'))}]","clx"))
    tails=[(CONST,frozenset())]
    for wr,cl in cls:
        for a in (["T"] if T else [])+["K"]:
            for b in ["nil"]+(["ex"] if ex else []):
                tails.append((wr.format(f"[#mkCons [#constrData @{a} {vn(ex) if b=='ex' else nil}] {cl}]"),frozenset([a,b])))
    for w in ws:
        for c in cs:
            for P in ["K"]+(["T"] if T else []):
                for tl,s in tails:
                    for drop in ([False,True] if not K else [False]):
                        used={P}|(s&{"T","K"})
                        if drop and "K" in used: continue
                        if not drop and "K" not in used: continue
                        pay=f"[S [#equalsData [#constrData @{P} [#mkCons {w} [#mkCons {val} {tl}]]]] {outs}]".replace("@T",vn(T) if T else "??")
                        kv=vn(K) if K else "kt"; pay=pay.replace("@K",kv)
                        f={"pay","K"}|({"T"} if "T" in used else set())|({"ex"} if "ex" in s else set())
                        # a tag with leftover fields in the datum's place proves nothing unless that tag is proved elsewhere
                        if "ex" in s:
                            a=next(iter(s&{"T","K"}))
                            f.add("exif"+a); f.discard("ex")
                            if a not in (P,) and not(a=="K" and drop): f.discard(a)
                        if drop: key=f"[{pay} (case [#unConstrData {c}] #dropList)]"
                        elif K:
                            if not g("cf"): continue
                            key=f"[{pay} {vn(g('cf'))}]"
                        else: key=f"(case [#unConstrData {c}] (\\ kt {pay}))"
                        o.append((f"[#equalsData {vn(g('C'))} {key}]",frozenset(f)))
    return o
def refunds(env,p):
    o=[]
    for s in data(env,"s",p):
        for d in data(env,"d",p): o.append((f"[#lessThanEqualsInteger [#unIData {s}] [#unIData {d}]]",frozenset(["time"])))
    return o
@lru_cache(None)
def best_of(L,w):
    d={}
    for t,f in L:
        c=cost(tx(t),w)[1]
        if f not in d or c<d[f][0]: d[f]=(c,t)
    return [(t,f) for f,(c,t) in d.items()]
FIRST=False
def tx(t):
    if FIRST:
        while True:
            u=re.sub(r"\(case \[#unConstrData ((?:[^()\[\]]+)|\[first [^\[\]]+\]|\[first \[first [^\[\]]+\]\]|\[#headList [^\[\]]+\])\] SND\)",r"[first \1]",t)
            if u==t: break
            t=u
    return t.replace("SND","snd" if NAMED else SND)
import os
WITHOUT=set(os.environ.get("WITHOUT","").split())   # WITHOUT="K tail": what a program would cost if these needn't be proved
NEED={"A":{"signed","T","K","exok","tail","pay"},"R":{"signed","T","fs","time"}}
for q_ in "AR": NEED[q_]-=WITHOUT
if "R-T" in WITHOUT: NEED["R"]-={"T"}
def norm(F,p):
    """facts, with leftover fields proved when the tag beside them is"""
    F=set(F)
    if "exifT" in F and "T" in F or "exifK" in F and "K" in F and "KP" in F: F.add("exok")
    if "exifK" in F and "K" in F: F.add("exok")
    if "ex" in F: F.add("exok")
    return F
def result(v,p):
    if WITHOUT and side(v,p) in NIL: return set()
    return result_(v,p)
def result_(v,p):
    """what is proved if the last case accepts v on path p: None if it never does or if it accepts too much"""
    m=side(v,p)
    if p=="A": return {"tail":{"tail"}}.get(m)
    return {"T":{"T"},"fs":{"fs"}}.get(m)
def refused(m): return m in CONS or m in("junk","bnd","red","C","own","w","c","datum","info","low","range","dl") 
def choose(x,y,z,p):
    x,y,z=side(x,p),side(y,p),side(z,p)
    if x in NIL: return result(y,p)
    if x in CONS or (p=="A" and x=="fs"): return result(z,p)
    if (p=="R" and x=="fs"): 
        r=result(y,p); return r and (r|{"fs"} if refused(z) else None)
    if x in("ex","tail") and p=="A" and (refused(z) or z=="fs"):
        r={"ex":{"tail":{"ex","tail"}},"tail":{"ex":{"ex","tail"}}}[x].get(y); return r
    return None
SKIP={'g','more','optl','crl','rgl'}
W={"B":1,"A":.5,"R":.5}
USEA={'C','own','ins','txr','w','red','fs','c','K','cf','T','ex','cl','low','range','bnd','g','n1','tail'}; USER={'C','txr','T','fs','low','range','bnd','s','sl','dl','d','g'}
@lru_cache(None)
def useful(v,p,F):
    r=False
    if p in 'BA': r|=side(v,'A') in ({'tail','T','ex','fs'}|({'n1'} if WITHOUT else set())|(set() if 'signed' in F else {'C','g','txr'}) if 'pay' in F else USEA)
    if p in 'BR': r|=side(v,'R') in ({'T','fs'}|(set() if 'signed' in F else {'C','g','txr'}) if 'time' in F else USER)
    return r
@lru_cache(None)
def trim(env,p,F): F=F&{'pay','time','signed'}; return frozenset(v for v in env if useful(v,p,F))
def tr(st): return (trim(st[0],st[2],st[3]),)+st[1:]
def moves(st):
    """(text with one or two holes, cost, [next states])"""
    env,stack,p,F=st; w=W[p]; o=[]
    def add(t,*n): b,c=cost(tx(t),w); o.append((t,b,c,tuple(tr(x) for x in n)))
    names=set(env)
    def has(v): return v in names
    E=lambda *vs: env|frozenset(vs)
    fin="FIN" in F
    # endings
    def done(f2,p1): return NEED[p1]<=norm(set(F)|f2,p1)
    def end(txt,fn):
        ps="AR" if p=="B" else p; ok=True
        for q in ps:
            r=fn(q)
            if r is None or not done(r,q): ok=False
        if ok: add(txt)
    if fin:
        if not stack:
            for v in env:
                if all(side(v,q) in("tail","T","fs","n1") for q in ("AR" if p=="B" else p)): end(vn(v),lambda q:result(v,q))
        if len(stack)==1:
            if all(side(stack[0],q) in ("maplist","tail","fs") for q in ("AR" if p=="B" else p)):
                end("#tailList",lambda q:{"tail"} if q=="A" and side(stack[0],q)=="maplist" else None)
                end("#nullList",lambda q:result(stack[0],q) if side(stack[0],q)!="maplist" else None)
        if len(stack)==3: end("#chooseList",lambda q:choose(*stack,q))
    elif not stack: add("(case HOLE error unit)",(env,stack,p,F|{"FIN"}))
    # name what comes next
    if stack: add(f"(\\ {vn(stack[0]) if useful(stack[0],p,F) else '_'} HOLE)",(E(stack[0]),stack[1:],p,F))
    # open what comes next
    if stack:
        x=opened(stack[0],p,REC)
        if x and not (side(stack[0],"A")=="c" and p!="R"): add("[O HOLE]",(env,x+stack[1:],p,F))
    if len(stack)<=5 and not(p=='A' and 'pay' in F or p=='R' and 'time' in F or 'both' in F):
        # open a named or reachable record / list
        for r in REC:
            if r in("ctx","tx","datum","some","info","c"): continue
            x=opened(r,p,REC)
            if x and not find(env,x[0],p):
                for t in data(env,r,p,1)[:2]: add(f"[O HOLE {t}]",(env,x+stack,p,F))
        for v in env:
            if "|" in v and p=="B":
                x=opened(v,p,REC)
                if x and side(v,"A")!="c" and x[0] not in names: add(f"[O HOLE {vn(v)}]",(env,x+stack,p,F))
            x=opened(v,p,LST) if not ({v}&SKIP) else None
            if x and (all(s in CONS for s in sides(v,p)) or p=="A" and side(v,p)=="fs") and x[0] not in names and not all(find(env,q,p) for q in x): add(f"(case {vn(v)} HOLE)",(env,x+stack,p,F))
            x=opened(v,p,PAIR) if all(s in PAIR for s in sides(v,p)) else None
            if v=="red" and p=="B": x=("T","fs")
            if x and x[0] not in names and x[0] not in stack: add(f"(case [#unConstrData {vn(v)}] HOLE)",(env,x+stack,p,F))
    if len(stack)<=5:
        if has("txr") and not has("g") and "g" not in stack: add(f"(case [#dropList 6 {vn('txr')}] HOLE)",(env,("range","g")+stack,p,F))
        C=find(env,"C",p); g=find(env,"g",p)
        if C and g and "signed" not in F:
            M=f"[#unMapData (case {vn(g)} [S [#equalsData {vn(C)}]])]"
            add(f"(case {M} HOLE)",(env,("_pair","tail")+stack,p,F|{"signed"})); 
            if p in "BA": add(f"[HOLE {M}]",(env,("maplist",)+stack,p,F|{"signed"}))
        # things pushed to wait: only what an ending or an opening could use, and only while nothing better is known
        if p!="B" or has("T"):
            for v in env:
                if len(stack)<=2 and v not in stack and side(v,"A") in("bnd","fs","dl","tail","ex","cl","low","range") and (p!="A" or side(v,"A") in("fs","dl","tail","ex","cl")): add(f"[HOLE {vn(v)}]",(env,(v,)+stack,p,F))
        if "junk" not in stack and len(stack)<=1: add("[HOLE #unIData]",(env,("junk",)+stack,p,F))
        if p=="B" and has("T"):
            for a,r in (("red","low"),("red","range"),("w","bnd"),("w","low")):
                if has(a) and has(r) and a+"|"+r not in stack and a+"|"+r not in names: add(f"[O HOLE (case {vn('T')} {vn(a)} {vn(r)})]",(env,opened(a+"|"+r,"B",REC)+stack,p,F|{"T","byT"}))
            if has("fs") and has("bnd"): add(f"[O HOLE (case {vn('fs')} (\\ q _ q) {vn('bnd')})]",(env,("c|s","stk|n4")+stack,p,F|{"byfs","fs"}))
    # two ways
    if p=="B" and has("T") and "byfs" not in F and "both" not in F:
        add(f"(case {vn('T')} HOLE HOLE)",(env,stack,"A",F|{"T","split"}),(env,stack,"R",F|{"T","split"}))
        # both comparisons in one place, then on together
        aw=best_of(tuple(awards(env,"A")),.5); rf=best_of(tuple(refunds(env,"R")),.5)
        for a,fa in aw:
            for r,fr in rf[:1]: 
                b1,c1=cost(tx(a),.5); b2,c2=cost(tx(r),.5); b3,c3=cost(f"(case (case {vn('T')} unit unit) unit)",1)
                b3-=30; c3-=30*5.5+3*STEP; o.append((f"(case (case {vn('T')} {a} {r}) HOLE)",b1+b2+b3,c1+c2+c3,(tr((env,stack,p,F|fa|fr|{"T","both"})),)))
    if p=="B" and "ex|cl" in env and "both" not in F: add("(case v_ex_or_cl (\\ _ _ HOLE) HOLE)",(env,stack,"R",F|{"T","split"}),(env,stack,"A",F|{"T","split","ex"}))
    if p=="B" and has("fs") and "byT" not in F and "both" not in F:
        add(f"(case {vn('fs')} HOLE HOLE)",(env,("w","ex")+stack,"A",F|{"split"}),(env,stack,"R",F|{"split","fs"}))
    if p=="A" and "pay" not in F:
        for a,fa in best_of(tuple(awards(env,"A")),w): add(f"(case {a} HOLE)",(env,stack,p,F|fa))
    if p=="R" and "time" not in F:
        for r,fr in best_of(tuple(refunds(env,"R")),w): add(f"(case {r} HOLE)",(env,stack,p,F|fr))
    return o
def base(k,w=1):
    """least cost of a part that any plan still needs"""
    q=(k,w)
    if q not in HM:
        f=frozenset; al=["C","own","ins","txr","w","n1","ex","T"]
        c=lambda t:cost(tx(t),w)[1]
        if k[:3]=="pay":      # payKC: K named, closing list at hand
            HM[q]=min(cost(tx("(case "+t+" HOLE)"),.5)[1] for t,_ in awards(f(al+["c"]+(["K","cf"] if k[3]=="1" else [])+(["cl"] if k[4]=="1" else [])),"A"))
        else: HM[q]=c({"time":"(case [#lessThanEqualsInteger [#unIData s] [#unIData [#headList dl]]] HOLE)","O":"[O HOLE]","lam":"(\\ v HOLE)","map":"[HOLE [#unMapData (case g [S [#equalsData C]])]]","fin":"(case HOLE error unit)",
          "drop":"(case [#dropList 6 txr] HOLE)","case":"(case v HOLE)","U":"(case [#unConstrData v] HOLE)","disp":"(case v HOLE HOLE)","var":"v","CL":"#chooseList","TL":"#tailList","first":"(case [#unConstrData v] SND)"}[k])
    return HM[q]
HC={}
def h(st):
    if st in HC: return HC[st]
    env,stack,p,F=st; a=p in "BA"; r=p in "BR"; w=W[p]; have=lambda m,q=None:any(m in (sides(v,p) if q is None or p!="B" else [side(v,q)]) for v in env); onst=lambda m,q=None:any(m in (sides(v,p) if q is None or p!="B" else [side(v,q)]) for v in stack)
    o={"B":min(base("CL",1),base("TL",.5)+base("var",.5)),"A":base("TL",.5),"R":base("var",.5)}[p]
    if "FIN" not in F: o+=base("fin",w)
    if "signed" not in F:
        o+=base("map",w)
        if not have("g"):
            o+=base("lam",w)
            if not onst("g"): o+=base("drop",w)
    if a and "pay" not in F:
        K="1" if have("K","A") or onst("K","A") else "0"; low=have("cl","A") or onst("cl","A")
        o+=base("pay"+K+"1") if low else min(base("pay"+K+"0",.5),base("pay"+K+"1")+(base("O",.5)+base("lam",.5)))
        if K=="0" and not have("c","A") and not onst("c","A"): o+=min(base("first",.5)-base("var",.5),base("O",.5)+base("lam",.5))
        if not have("own"):
            o+=base("lam",w)
            if not onst("own"): o+=base("O",w)
    if r and "time" not in F:
        o+=base("time",.5)
        if not have("s","R"):
            if onst("s","R"): o+=base("lam",.5)
            else:
                o+=min(base("first",.5)-base("var",.5),base("O",.5)+base("lam",.5))
                if not have("bnd","R") and not onst("bnd","R"):
                    o+=base("O",.5)-base("var",.5) if False else base("O",.5)
                    if not have("low","R") and not onst("low","R"): o+=base("O",.5)
    if p=="B" and "both" not in F: o+=base("disp",1)-60
    if not have("T") and p=="B" and "both" not in F: 
        o+=base("lam",w)
        if not onst("T"): o+=base("U",w)
    if not have("C") and not("signed" in F and (p=="R" or "pay" in F)):
        o+=base("lam",w)
        if not onst("C"):
            o+=base("O",w)
            if not onst("datum"): o+=base("O",w)
    if not have("txr") and (a and "pay" not in F or "signed" not in F and not have("g") and not onst("g")):
        o+=2*base("lam",w)
        if not onst("txr"):
            o+=base("O",w)
            if not onst("tx"): o+=base("O",w)
    HC[st]=o; return o
START=(frozenset(),("ctx",),"B",frozenset())
AFTER=(frozenset(["ins","txr","red","own","C","dl","n1"]),(),"B",frozenset())      # everything up to the datum opened as in every good program
E0=AFTER[0]; FN=frozenset(["FIN"])
# other places for the last case, so that what a record leaves behind is still on the stack: (state, bits and run against AFTER, wrapper)
def off(new,old): return cost(tx(new),1)[1]-cost(tx(old),1)[1]
WRAP={
 "after":(AFTER,lambda:0,"[O [O (\\ v_ins v_txr v_crl (case v_crl (\\ v_red v_more (case v_more [O (\\ v_own v_optl _ (case v_optl [O [O (\\ v_C v_dl v_n1 _ HOLE)]]))]))))]]"),
 "nils3":((E0-{"n1"},("n1","n2","n3"),"B",FN),lambda:base("fin",1)-3*base("lam",1),"[O [O (\\ v_ins v_txr v_crl (case (case v_crl (\\ v_red v_more (case v_more [O (\\ v_own v_optl (case v_optl [O [O (\\ v_C v_dl HOLE)]]))]))) error unit))]]"),
 "nils2":((E0,("n2","n3"),"B",FN),lambda:base("fin",1)-2*base("lam",1),"[O [O (\\ v_ins v_txr v_crl (case (case v_crl (\\ v_red v_more (case v_more [O (\\ v_own v_optl (case v_optl [O [O (\\ v_C v_dl v_n1 HOLE)]]))]))) error unit))]]"),
 "nil1":((E0,("n3",),"B",FN),lambda:base("fin",1)-base("lam",1),"[O [O (\\ v_ins v_txr v_crl (case (case v_crl (\\ v_red v_more (case v_more [O (\\ v_own v_optl (case v_optl [O [O (\\ v_C v_dl v_n1 _ HOLE)]]))]))) error unit))]]"),
 "more":((E0,("more",),"B",FN),lambda:base("fin",1)+off("[HOLE (case v_crl SND)]","(case v_more HOLE)")-2*base("lam",1),"[O [O (\\ v_ins v_txr v_crl (case (case v_crl (\\ v_red [O (\\ v_own v_optl (case v_optl [O [O (\\ v_C v_dl v_n1 _ HOLE)]])) (case v_crl SND)])) error unit))]]"),
 "dl":((E0-{"dl"},("dl",),"B",FN),lambda:base("fin",1)+off("[HOLE v_datum]","HOLE"),"[O [O (\\ v_ins v_txr v_crl (case v_crl (\\ v_red v_more (case v_more [O (\\ v_own v_optl _ (case v_optl [O (\\ v_datum v_n1 _ (case [O (\\ v_C HOLE) v_datum] error unit))]))]))))]]"),
}
INF=1e9; MEMO={}; MV={}; HM={}

def mv(st):
    if st not in MV: MV[st]=moves(st)
    return MV[st]
# iterative bound: best cost to finish from a state, exact when it is at most the bound it was asked with
def solve(st,bound):
    lo=MEMO.get(st)
    if lo and (lo[1] or lo[0]>bound): return lo[0]
    hs=h(st)
    if hs>bound: return hs
    best=INF; low=INF
    for t,b,c,n in mv(st):
        if c>bound: low=min(low,c); continue
        hh=[h(x) for x in n]; s=c+sum(hh); ok=s<=min(bound,best)
        if ok:
            for i,x in enumerate(n):
                v=solve(x,min(bound,best)-(s-hh[i])); s+=v-hh[i]
                if s>min(bound,best): ok=False; break
        if ok: best=min(best,s)
        else: low=min(low,s)
    if best<=bound: MEMO[st]=(best,True); return best
    MEMO[st]=(max(min(low,best),bound+.001),False); return MEMO[st][0]
def plans(st,room):
    """every (cost, text) from st of cost at most room"""
    for t,b,c,n in mv(st):
        if c>room+1e-6: continue
        if not n: yield c,t; continue
        L=[solve(x,room-c) for x in n]
        if c+sum(L)>room+1e-6: continue
        if len(n)==1:
            for c1,t1 in plans(n[0],room-c): yield c+c1,t.replace("HOLE",t1,1)
        else:
            for c1,t1 in plans(n[0],room-c-L[1]):
                for c2,t2 in plans(n[1],room-c-c1): yield c+c1+c2,t.replace("HOLE","\0",1).replace("HOLE",t2,1).replace("\0",t1)
def program(t):
    t=WRAP[WHERE][2].replace('HOLE',t)
    d=f"(let (S (\\ T raw (case [#unListData raw] [(\\ p [p p]) (\\ s h t (case [T h] (case t [s s]) #headList))])) O (\\ k x (case [#unConstrData x] (\\ _ f (case f k)))){' snd '+SND if NAMED else ''}{' first (\\ z (case [#unConstrData z] '+('snd' if NAMED else SND)+'))' if FIRST else ''}) {tx(t)})"
    return d
if __name__=="__main__":
    import time; slack=float(sys.argv[1]); out=H/sys.argv[2]; out.mkdir(exist_ok=True); all_=[]; top=float(sys.argv[3]); NAMED="snd" in sys.argv[4]; FIRST="first" in sys.argv[4]
    for WHERE in sys.argv[5:]:
        BEGIN,o,_=WRAP[WHERE]; o=o(); MEMO.clear(); MV.clear(); HC.clear(); t0=time.time()
        extra=(27*5.5+3*STEP if NAMED else 0)+(((52 if NAMED else 59)+5)*5.5+3*STEP if FIRST else 0)
        room=top+slack-o-extra; v=solve(BEGIN,room); print(sys.argv[4],WHERE,"offset",round(o,1),"least",round(v+o+extra,2) if v<=room else f"over {top+slack}","against early-w's",top,"states",len(MV),round(time.time()-t0,1),"s",flush=True)
        if v<=room:
            for c,t in plans(BEGIN,room): all_.append((c+o+extra,program(t)))
    if not all_: sys.exit()
    import combos; all_=sorted({t:c for c,t in all_}.items(),key=lambda x:x[1]); print(len(all_),"programs")
    r=combos.sieve([t for t,c in all_],out); rows=sorted([(v,float(p) if p!="-" else 0,int(b),round(all_[int(i)][1],1),all_[int(i)][0]) for i,b,p,v in r],key=lambda x:(x[0]!="right",x[1]))
    (out/"plans.jsonl").write_text("".join(json.dumps(x)+"\n" for x in rows))
    from collections import Counter; print(Counter(x[0] for x in rows)); 
    seen=set()
    for x in rows:
        k=(x[0],x[2],round(x[1],2))
        if k in seen: continue
        seen.add(k); print(x[0],round(x[1],2),x[2],"smooth",round(x[1]-44*((x[2]//8)+3)+5.5*x[2],1),"model",x[3])
        if len(seen)>60: break
