"""protogen.py: protocols.md from the logs"""
import json,re,glob,sys,os; sys.argv=["x"]
import mut; from sjobs import *; from ojobs import OD,OT
import sana
FILES="s1c.log x1.log s1b.log s1cc.log s2.log s2o.log x3a.log x3b.log s3x.log new.log new2.log new3.log".split()
J={};S={}
D=json.load(open("defs.json")); D.update(defs())
LS=sana.LS; T3s=sana.T3s
for f in FILES:
    if not os.path.exists(f): continue
    for l in open(f):
        p=l.rstrip("\n").split("|",6)
        if p[0]=="SOL": S.setdefault(p[1],[]).append((int(p[2]),float(p[4]),float(p[5])))
        if p[0]!="JOB": continue
        c,q=p[1].split("@")
        if c.startswith("O."): continue
        m=re.match(r"to (-?\d+)( CUT)?",p[3]); L=re.match(r"least (-?\d+)",p[4]); x=0
        if q[:3] in("s3X","s3B","s3C"): x=LS[q[4:]]-T3s; t={"s3X":4,"s3B":36,"s3C":71}[q[:3]]
        else: t=TODAY[q]
        J.setdefault(c,{}).setdefault(q[:2],[]).append(((int(L[1]) if L else max(int(m[1]),-99)+1)-t+x,bool(L),q,int(m[1])))
def edit(c):
    h=c.split(".")[0]; t=c.split(".")[1] if "." in c else ""; o=c.split(".")[2] if c.count(".")>1 else ""
    if c=="headList.h.tr": return "today's"
    if c.startswith("given"): return "yes: add a parameter"
    if c in("branch","list"): return "yes: move a step on an argument out"
    if t in("u","o","uh"): return "yes: move a step on an argument in" if h=="headList" else "no"
    if t in("ht","th","ho"): return "no"
    if h=="id": return "yes: move a step from the result to the callers"+(" + swap parameters" if o=="rt" else "")
    if h=="headList" and o=="rt": return "yes: swap parameters"
    return "no"
DER={}
for c in list(D):
    if c.count(".")==2 and c not in(None,):
        h,t,o_=c.split("."); src=h+".h.tr"
        if c!=src and src in J and (o_=="rt" or t in("ht","th")): DER[c]=(src,4 if t in("ht","th") else 0)
for c,(src,x) in DER.items():
    J.setdefault(c,{})
    for g in("s2","s3"):
        if g in J[src]: J[c][g]=[(v+x,f,q,to) for v,f,q,to in J[src][g]]; 
        for v in J[src].get(g,[]):
            k=src+"@"+v[2]
            if k in S: S[c+"@"+v[2]]=[(a+x,b,c2) for a,b,c2 in S[k]]
rows=[]
for c,r in J.items():
    if c not in D or re.fullmatch(r"m\d+",c): continue
    d=mut.bt(mut.of(D[c],["search","open"])); tot=d-185; e=0; st=0; cells=[]; ok=True; to=[]
    for g in("s1","s2","s3"):
        if g not in r: cells.append("not searched"); ok=False; tot+={"s1":-2,"s2":-2,"s3":-35}[g]; continue
        fd=[x for x in r[g] if x[1]]
        if fd:
            b=min(fd); cells.append("%+d"%b[0]); z=min(S[c+"@"+b[2]],key=lambda s:5.5*s[0]+s[1]); e+=z[1]-20.8; st+=z[2]-3; tot+=b[0]
        else:
            
            if g!="s3": b=max(r[g])
            else:
                per={}
                for x in r[g]: k=x[2].split(".")[1] if "." in x[2] else "orig"; per[k]=max(per.get(k,(-999,)),x)
                for k in LS:
                    if k not in per: per[k]=(LS[k]-T3s-36,False,k,0)
                b=min(per.values())
            cells.append("over %+d"%(b[0]-1)); ok=False; tot+=b[0]
    rows.append((ok,tot,c,d,cells,st,5.5*tot+e,edit(c)))
def smooth(x): return 11038+x
FIX={}
for c in("given-k-test-raw.h","given-test-k-raw.h","given-test-raw-k.h"): FIX[c]=(True,58,["+19","+19 (complete to +16)","+19 (test answers `constr 1 res`)"],9,5.5*58+62.3)
FIX["given-h.h"]=(False,36,["+23","+23","+23; over -28 if the test answers a bare bool"],0,0)
FIX["cps.h"]=(False,62,["over +64 (test included)","over +26","over -17 (test and value included)"],0,0)
FIX["miss-last"]=(False,24,["+0","+0","none possible: on a hit the test's fields are dropped or crash, so the item is lost"],0,0)
rows=[(FIX[r[2]][0],FIX[r[2]][1],r[2],r[3],*FIX[r[2]][2:],r[7]) if r[2] in FIX else r for r in rows]
o=[open("proto-head.md").read().rstrip("\n"),"",
"All numbers are bits against today's (11,038: `search` 185, `open` 79, 1511 in all). A caller's number is the least code found for it, minus today's. `over +20` = searched to 20 bits above today's, nothing found.",
"Price = 11,038 + 5.5 a bit + measured steps and builtins, before rounding to bytes. `at least` = one or more callers were not found, so the total is a bound, not a price.",
"Last column: does one of 370e7f's seven edits reach it from today's?","",
"## `search`: what a hit returns, what the test receives, argument order","",
"Names: hit.test.order. `h` item, `t` rest of the list, `raw` the list as Data, `K-x` = drop the next argument and return x, `c1-h` = `constr 1 h`, `k-h` = `\\k. k h`. Test gets: h item, ht item and rest, th rest and item, u item opened by unConstrData, o item opened by `open`, uh the opened pair, ho opened item then the item. tr = test first, rt = list first.","",
"| Protocol | Helper bits | Signers | Outputs | Inputs | Total | Steps | Price | One of the seven edits? |","|---|---|---|---|---|---|---|---|---|"]
for ok,tot,c,d,cells,st,pr,ed in sorted(rows,key=lambda r:(not r[0],r[1])):
    o.append("| %s | %d | %s | %s | %s | %s%+d | %s | %s | %s |"%(c,d,*cells,"" if ok else "at least ",tot,"%+.0f"%st if ok else "",("{:,.0f}".format(smooth(pr)) if ok else ""),ed))
import subprocess
OJ={}
for f in ("o1.log","o2.log","h1.log","h2.log"):
    for l in open(f):
        p=l.rstrip("\n").split("|",6)
        if p[0]=="JOB":
            m=re.match(r"to (-?\d+)( CUT)?",p[3]); L=re.match(r"least (-?\d+)",p[4]); c,q=p[1][2:].split("@"); OJ[("s" if f[0]=="o" else "h",c,q)]=(int(L[1]) if L else None,int(m[1]))
def oed(c): return {"ht":"today's","kl-ht":"yes: swap parameters","fval":"yes: move a step from the result to the callers","drop":"no","dbl":"no","flip":"no"}.get(c,"no")
o+=["","## `open`: every caller moved to the new version (old one gone)","","Callers: o1 context and transaction, o3 the script's info, o4 the datum, o6 value out of the lock's output, o7 the input test, o8 the validity range (refund).","",
"| Hands over | Helper bits | o1 | o3 | o4 | o6 | o7 | o8 | Total at least | One of the seven edits? |","|---|---|---|---|---|---|---|---|---|---|"]
R=[]
for c,d in OD.items():
    if ("h",c,"o7") not in OJ: continue
    b=mut.bt(mut.of(d,["search","open"])); tot=b-79; cs=[]
    for q in("o1","o3","o4","o6","o7","o8"):
        L,to=OJ[("h",c,q)]; v=(L if L is not None else to+1)-OT[q]; tot+=v; cs.append("%+d"%v if L is not None else "over %+d"%(v-1))
    R.append((tot,c,b,cs))
for t,c,b,cs in sorted(R): o.append("| %s `%s` | %d | %s | %+d | %s |"%(c,OD[c],b,(" | ".join(cs)),t,oed(c)))
o+=["","## Two versions side by side","","The old `open` stays; the new helper costs its own bits + 8 to bind, and each caller takes whichever is cheaper, so the total is the best split. Also direct uses of unConstrData: red (redeemer), wc (winner's credential). None is reached by the seven edits.","",
"| Second helper | Bits with binding | Callers that gain | Best split, total |","|---|---|---|---|"]
R=[]
for c,d in OD.items():
    b=mut.bt(mut.of(d,["search","open"]))+8; g=[]; tot=b; miss=False
    for q in OT:
        x=OJ.get(("s",c,q))
        if x is None: miss=True; continue
        if x[0] is not None and x[0]<OT[q]: tot+=x[0]-OT[q]; g.append("%s %+d"%(q,x[0]-OT[q]))
    R.append((tot,c,b,g,miss))
for t,c,b,g,miss in sorted(R): o.append("| %s `%s` | %d | %s | %+d%s |"%(c,OD[c],b,", ".join(g) or "none",t," (+6 with the outputs list `(case txr sec)`, a use not searched; built)" if c=="sec" else " (not all callers searched)" if miss else ""))
extra=open("proto-tail.md").read() if os.path.exists("proto-tail.md") else ""
open("protocols.md","w").write("\n".join(o)+"\n"+extra); print(len(rows),"search rows",sum(r[0] for r in rows),"complete")
