"""route.py [N]: every consistent assignment of the contract's checks to the places that can swallow them, as complete programs, priced smoothly
(5.5 a bit with the Data constant's padding taken out, plus run time on the 12 priced awards). Writes out/table2.json and the N cheapest as out/rNN.src."""
import sys, json, itertools, math
from pathlib import Path
R=Path(__file__).resolve().parents[2]; H=Path(__file__).resolve().parent
sys.path[:0]=[str(R/"lab/r2"),str(R/"lab")]; sys.setrecursionlimit(100000)
import engine,uplc,gen,price
def rd(s): return uplc.read(uplc.tokens(s))
def sub(x,m): return m.get(x,x) if isinstance(x,str) else [sub(y,m) for y in x]
def T(s,**m): return sub(rd(s),{"%"+k:v for k,v in m.items()})   # template with %holes
def uses(x,n): return int(x==n) if isinstance(x,str) else sum(uses(y,n) for y in x)
def drop_tail(b,n):
    """body b ending in an application to n on every live path -> b without it, else None"""
    if isinstance(b,str) or not b: return "error" if b=="error" else None
    if b[0]=="APP":
        if b[-1]==n and uses(b,n)==1: return b[1] if len(b)==3 else b[:-1]
        if len(b)==3 and isinstance(b[1],list) and b[1][0]=="\\" and len(b[1])==3 and uses(b[2],n)==0:     # [(\x B) A]
            r=drop_tail(b[1][2],n); return r and ["APP",["\\",b[1][1],r],b[2]]
        return None
    if b[0]=="case" and uses(b[1],n)==0:
        bs=[]
        for x in b[2:]:
            if x=="error": bs.append(x); continue
            if isinstance(x,list) and x[0]=="\\":   # a branch that takes arguments first
                r=drop_tail(x[-1],n); r=r and [*x[:-1],r]
            else: r=drop_tail(x,n)
            if r is None: return None
            bs.append(r)
        return ["case",b[1],*bs]
    return None
def eta(x):
    if isinstance(x,str): return x
    x=[eta(y) for y in x]
    while x[0]=="\\":
        r=drop_tail(x[-1],x[-2])
        if r is None or r=="error": break
        x=[*x[:-2],r]
        if len(x)==2: return x[1]
    return x
def early(m):
    """drop the binder of the map's tail: it waits for chooseList"""
    if isinstance(m,str): return m
    if m[0]=="\\" and m[1:-1]==["_","rt"]: return ["\\","_",m[-1]]
    if m[0]=="\\" and m[1:-1]==["rd","_"]: return [*m[:-1],early(m[-1])]
    return [m[0],*map(early,m[1:])] if m[0]=="case" else m
def out(x): 
    if isinstance(x,str): return x
    if x[0]=="APP": return "["+" ".join(map(out,x[1:]))+"]"
    return "("+" ".join(map(out,x))+")"
class P:  # like engine.Program
    def __init__(s,src): s.term=uplc.parse(src); s.bits=uplc.bits(s.term); s.size=uplc.size(s.term); s.f=engine.comp(s.term); s.spare=0
def waste(t):
    b=[]
    def go(t,at):
        k=t[0]
        if k in("lam","force","delay"): return go(t[1],at+4)
        if k=="app": return go(t[2],go(t[1],at+4))
        if k in("case","constr"):
            at=go(t[1],at+4) if k=="case" else uplc.bits(t,at)
            if k=="case":
                for x in t[2]: at=go(x,at+1)
                at+=1
            return at
        if k=="con" and t[1] in("bytes","data"): b.append(7-(at+10)%8)
        return uplc.bits(t,at)
    go(t,24); return sum(b)
HIT=dict(id="(\\ x x)",head="#headList",unit="unit",drop="#dropList")
CMP="[#lessThanEqualsInteger [#unIData (case [#unConstrData bnd] (\\ _ #headList))] [#unIData [#headList dl]]]"
K0="(case [#unConstrData (case [#unConstrData w] (\\ _ #headList))] (\\ kq (case kq #headList)))"; K1="[#headList (case [#unConstrData (case [#unConstrData w] (\\ _ #headList))] #dropList)]"
CONSTS=dict(old="[#unListData (data 82d87980d87a80)]",extra="[#mkCons [#constrData %i e] closed]",nil="[#mkCons [#constrData %i nil] closed]")
END=dict(E1="(case %b error unit)",E0="(case %b unit)",EU="%b")
OKV=dict(E1="true",E0="false",EU="unit")      # a value that the end accepts
RT="[#tailList [#unMapData rd]]"
LK=rd("[open (\\ r res (case [#equalsData r own] false %h))]")
class No(Exception): pass
def build(c):
    """c: nest I/O, sel fields/tag, end E1/E0/EU, sig F/L, hits (sig,pay,inp), tag kt key extra rt: sinks; rtb: how the map's tail is had"""
    hs,hp,hi=c["hits"]; par=len({hs,hp,hi})>1; end=c["end"]
    def search(which,test,raw):
        h={"s":hs,"p":hp,"i":hi}[which]
        return ["APP","search",*([rd(HIT[h])] if par else []),test,*([raw] if raw is not None else [])]
    ob={k:c[k] for k in("tag","kt","key","extra","rt")}; I=c["nest"]=="I"
    rtv=rd(RT) if c["rtb"]=="expr" else "rt"; choose=c["fin"]=="choose"; X=rd("(\\ _ error)")
    if choose and not(c["rtb"]=="early" and c["sig"]=="F" and end=="E1" and c["extra"]==c["rt"]=="fin"): raise No
    if c["fin"]=="null" and not(c["extra"]=="fin" and end=="E1"): raise No
    val=dict(tag="tag",kt="kt",extra="e",rt=rtv)
    inner="tag" if ob["tag"]!="fin" else "0"
    CONST=CONSTS[c["dat"]].replace("%i",inner)
    if (c["extra"]=="datum")!=(c["dat"]=="extra"): raise No
    if c["fin"]=="tail" and not(c["rt"]=="fin" and end=="E1" and hs=="head" and c["sig"]=="F" and c["rtb"]=="early"): raise No
    ty=dict(tag="Z",kt="Z",key="B",extra="L",rt="L")
    def guard(k,x,v=None):
        if k=="key": return ["case",["APP","#equalsData","poster",v] if v is not None else ["APP","#equalsData",rd(K1 if c["kexp"]=="K1" else K0),"poster"],x]
        return ["case",val[k],"error",x] if ty[k]=="L" else ["case",val[k],x]
    if ob["kt"]=="ctor" and ob["key"]=="fin-wait" and I: pass
    # payment
    z=[k for k in("kt","tag") if ob[k]=="ctor"]
    ctor="0" if not z else z[0] if len(z)==1 else ["case",z[0],z[1]]
    money="[#headList money]" if I else {"head":"[[open (\\ _ #headList)] %s]","id":"[[open (\\ _ #headList)] %s]"}.get(hi)
    if money is None: raise No
    if I: money=rd(money)
    else:
        t=rd("[open (\\ r o (case [#equalsData own r] false %c))]"); t=sub(t,{"%c":rd("(constr 1 o)" if hi=="head" else "(constr 1 [#headList o])")})
        money=sub(rd(money.replace("%s","%S")),{"%S":search("i",t,"ins")})
    pay=search("p",["APP","#equalsData",T("[#constrData %c [#mkCons w [#mkCons %m "+CONST+"]]]",c=ctor,m=money)],rd("(case txr (\\ _ #headList))"))
    KW=rd("(case [#unConstrData (case [#unConstrData w] (\\ _ #headList))] #dropList)") if c["kt"]=="wexpr" else "kf"
    def after(s,h,nxt,kf):
        """search s with hit h, then nxt; kf: the key's fields wait here, and nxt is a function of the key"""
        if kf:
            if c["kt"]!="wexpr":        # open the credential around this search only
                a=["APP",s,"kt","kf"] if h=="drop" else ["APP",s,"kf"]
                if h=="unit": raise No
                a=["case",rd("[#unConstrData (case [#unConstrData w] (\\ _ #headList))]"),["\\","kt","kf",["case","kt",a] if ob["kt"]=="guard" else a]]
                return nxt(a if h=="head" else ["APP","#headList",a])
            if h=="head": return nxt(["APP",s,KW])
            if h=="id": return nxt(["APP","#headList",["APP",s,KW]])
            if h=="drop": return nxt(["APP","#headList",["APP",s,"kt","kf"]])
            raise No
        if h=="id": return ["APP",s,nxt]
        if h=="unit": return ["case",s,nxt]
        if h=="drop": return ["APP",s,"tag",nxt]
        return ["APP",["\\","_",nxt],s]
    def level(name,s,h,ok):
        """s, then the value that this level's sink takes. The obligation routed to `name` is the value; else a constant."""
        at=[k for k in ob if ob[k]==name]; at=["choose"] if choose and name=="fin" else at; kfhere=ob["key"]==name+"-wait"
        if len(at)>1: raise No
        end_=None
        for k in at:
            if k=="choose": end_="#chooseList"; continue
            if k=="rt" and name=="fin" and c["fin"]=="tail": end_="#tailList"; continue
            t=ty[k]
            good=t=="L" and ok=="E1" or t in"ZB" and ok=="E0" or (k=="tag" and t=="Z" and ok=="E0")
            if not good: raise No
            end_="#nullList" if k=="extra" and name=="fin" and c["fin"]=="null" else val[k] if k!="key" else ["APP","#equalsData",rd(K1),"poster"]
        if kfhere:
            if end_ is None and ok=="E0": return after(s,h,lambda v:["APP","#equalsData","poster",v],True)
            return after(s,h,lambda v:guard("key",end_ or OKV[ok],v),True)
        return after(s,h,end_ or OKV[ok],False)
    if ob["kt"]=="ctor" and not I and False: raise No
    needkf="-wait" in ob["key"]
    if ob["kt"]=="wexpr" and (not needkf or {"pay":hp,"fin":hi if I else hp}[ob["key"][:3]]=="drop"): raise No
    if ob["key"]=="guard" and ob["kt"]=="expr" : pass
    elif ob["kt"]=="expr": raise No
    elif ob["key"] =="guard" or ob["key"]=="fin": raise No          # kt already forced by the key's expression
    if ob["kt"]=="hit" and not(needkf and {"pay":hp,"fin":hi if I else hp}[ob["key"][:3]]=="drop"): raise No
    if ob["kt"]!="hit" and needkf and {"pay":hp,"fin":hi if I else hp}[ob["key"][:3]]=="drop": raise No
    if I:
        inner=level("pay",pay,hp,"E1")
        body=sub(rd("(case res [open (\\ _ money _ %X)])"),{"%X":inner}); 
        if ob["rt"]=="pay" and c["rtb"]=="lam": body=["case",rd("[#unMapData rd]"),["\\","h","rt",body]]
        x=search("i",sub(LK,{"%h":body}),"ins"); x=level("fin",x,hi,end)
    else:
        if ob["key"]=="pay-wait" or "pay" in ob.values(): raise No
        x=level("fin",pay,hp,end)
    for k in("key","extra","rt","tag"):
        if ob[k]=="guard": x=guard(k,x)
    if c["rtb"]=="lam" and not(ob["rt"]=="pay"): x=["case",rd("[#unMapData rd]"),["\\","h","rt",x]]
    aw=["case","f",["\\","w","e",x]]
    cmp=rd(CMP); V=(lambda v:["\\","_","_",v]) if choose else (lambda v:["\\","_",v]) if c["fin"]=="tail" else (lambda v:v); aw=["case","f",["\\","w",x]] if choose or c["fin"]=="null" else aw; acc={"E1":None,"E0":cmp,"EU":["case",cmp,"unit"]}[end]
    if c["sel"]=="fields":
        if ob["tag"]=="branch": raise No
        br=[*aw,["case",cmp,V("tag")] if end=="E1" else ["case","tag","error",acc]]
    else:
        if ob["tag"]!="branch": raise No
        br=["case","tag",aw,["case",cmp,V("f")] if end=="E1" else ["case","f","error",acc]]
    br=["case",rd("[#unConstrData red]"),["\\","tag","f",br]]
    e=sub(rd(END[end]),{"%b":br}); eq=rd("[#equalsData poster]")
    if c["sig"]=="F":
        s=search("s",eq,None)
        if c["rtb"]=="early":
            if c["fin"]=="tail": m=["APP",br,sub(rd("[#unMapData (case g %s)]"),{"%s":s})]
            elif hs=="head": m=sub(rd("(case [#unMapData (case g %s)] (\\ _ rt %b))"),{"%s":s,"%b":br})
            elif hs=="id": m=sub(rd("(case (case g %s) (\\ rd _ (case [#unMapData rd] (\\ _ rt %b))))"),{"%s":s,"%b":br})
            else: raise No
            if choose: m=["APP",drop_tail(["APP",sub(m,{"rt":"_"}),"%q"],"%q") if 0 else early(m),X]
        elif hs=="id": m=sub(rd("(case (case g %s) (\\ rd _ %b))"),{"%s":s,"%b":br})
        elif hs=="head": m=sub(rd("[(\\ rd %b) (case g %s)]"),{"%s":s,"%b":br})
        elif hs=="unit": m=sub(rd("(case g (\\ sg z [(\\ rd (case %s %b)) [#headList z]]))"),{"%s":search("s",eq,"sg"),"%b":br})
        else: m=sub(rd("(case g (\\ sg z (case [%s 0 z] (\\ rd _ %b))))"),{"%s":search("s",eq,"sg"),"%b":br})
        m=sub(rd("(case [#dropList 6 txr] [open [open (\\ bnd closed _ g %m)]])"),{"%m":m}); m=sub(rd(END[end]),{"%b":m})
    else:
        s=search("s",eq,"sg"); s=s if hs=="unit" else ["APP",s,"unit"] if hs=="id" else ["APP",["\\","_","unit"],s]
        n=uses(br,"rd"); br=sub(br,{"rd":rd("[#headList z]")})
        e={"E1":["case",br,"error",s],"E0":["case",br,s],"EU":["case",br,s]}[end]
        m=sub(rd("(case [#dropList 6 txr] [open [open (\\ bnd closed _ g (case g (\\ sg z %m)))]])"),{"%m":e})
    sd="(\\ test raw (case [#unListData raw] [(\\ p [p p]) (\\ s h t (case [test h] (case t [s s]) %H))]))"
    sd=sub(rd(sd),{"%H":"hit" if par else rd(HIT[hs])})
    if par: sd=["\\","hit",*sd[1:]]
    shell="""[(\\ open [(\\ search [open [open (\\ ins txr cr (case cr (\\ red more (case more [open (\\ own opt _ (case opt [open [open (\\ poster dl nil _ %m)]]))]))))]]) %s]) (\\ k x (case (case [#unConstrData x] (\\ _ fs fs)) k))]"""
    return out(eta(sub(rd(shell),{"%m":m,"%s":sd})))
def space():
    H3=[("head",)*3,("id",)*3,("unit",)*3,("head","drop","head"),("head","head","id")]
    KK=[(kt,key,"K0") for kt in("ctor","guard","hit","wexpr") for key in("pay-wait","fin-wait")]+[("expr",key,"K1") for key in("guard","fin")]
    for dat,nest,end,sig,hits,rtb in itertools.product(("extra","nil","old"),"IO",("E1","E0","EU"),"FL",H3,("lam","early")):
        if rtb=="early" and (sig=="L" or hits[0]=="unit"): continue
        for tag,(kt,key,kexp),extra,rt,fin in itertools.product(("ctor","guard","fin","branch"),KK,("datum",) if dat=="extra" else("guard","pay","fin"),("guard","pay","fin"),("var","null","choose","tail")):
            if end!="E1" and (extra=="fin" or rt=="fin" or fin!="var") or end!="E0" and (tag=="fin" or key=="fin"): continue
            if nest=="O" and "pay" in(extra,rt,key[:3]): continue
            if extra==rt!="guard" and fin!="choose" or fin=="choose" and not(extra==rt=="fin" and rtb=="early" and sig=="F") or fin=="null" and extra!="fin": continue
            yield dict(nest=nest,sel="tag" if tag=="branch" else "fields",end=end,sig=sig,hits=hits,rtb=rtb,tag=tag,kt=kt,key=key,extra=extra,rt=rt,kexp=kexp,fin=fin,dat=dat)
if __name__=="__main__":
    cfg=gen.load_config("round2"); aw,rf=price.contexts(cfg); N=int(sys.argv[1]) if len(sys.argv)>1 else 30
    seen={}; bad={}; tried=0; M=int(sys.argv[2]) if len(sys.argv)>2 else 300; q={}; unb={}
    for c in space():
        try: s=build(c)
        except No: continue
        tried+=1
        if s in q: continue
        try: t=uplc.parse(s)
        except NameError as e: q[s]=None; unb[str(e)]=unb.get(str(e),0)+1; continue
        q[s]=(uplc.bits(t)-waste(t),c)
    q={k:v for k,v in q.items() if v}; print('unbound',unb)
    print('assignments',tried,flush=True); order=sorted(q,key=lambda s:q[s][0]); print("distinct programs",len(q),"bits",q[order[0]][0],"to",q[order[-1]][0],flush=True)
    json.dump([[q[s][0],q[s][1],s] for s in order],open(H/"out/all2.json","w"))
    for s in order[:M]:
        p=P(s); c=q[s][1]; r=engine.score(p,aw)
        if not r: bad[s]=c; seen[s]=None; continue
        w=waste(p.term); seen[s]=(round(5.5*(p.bits-w)+r["award"]-44*p.size),p.bits-w,round(r["steps"],1),r["award"],c)
    ok=sorted((v[0],s) for s,v in seen.items() if v)
    print("assignments",tried,"programs",len(seen),"fail a priced award",len(bad))
    for s,c in list(bad.items())[:3]: print("BAD",c)
    json.dump([[*seen[s][:4],seen[s][4],s] for _,s in ok],open(H/"out/table2.json","w"))
    for i,(v,s) in enumerate(ok[:N]):
        x=seen[s]; c=x[4]; (H/f"out/s{i:02}.src").write_text(s+"\n")
        print(i,*x[:4],c["nest"],c["sel"],c["end"],c["sig"],"/".join(c["hits"]),*(f"{k}:{c[k]}" for k in("tag","kt","key","extra","rt")),c["rtb"],c["kexp"],c["fin"],"datum="+c["dat"])
