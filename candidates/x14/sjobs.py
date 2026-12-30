"""sjobs.py BASE OUT SITES SLACK [NAMES]: jobs for the search conventions. One line per (convention, caller)."""
import sys
from lay import *
HIT={}
def h(n,t): HIT[n]=t
for b in "headList tailList chooseList dropList unConstrData unListData unMapData listData nullList equalsData constrData mkCons ifThenElse".split(): h(b,"#"+b)
for v in "test raw s h t unit false true".split(): h(v,v)
h("id","(\\ z z)"); h("second","(\\ _ z z)")
for v in ["#headList","#tailList","h","t","raw","test","unit","s","#unConstrData","#chooseList"]: h("K-"+v.strip("#"),"(\\ _ %s)"%v)
h("KK-h","(\\ _ _ h)"); h("K-id","(\\ _ z z)"[:0]+"(\\ _ (\\ z z))")
h("open-h","[#unConstrData h]"); h("test-h","[test h]"); h("head-t","[#headList t]"); h("cons-h","[#mkCons h]"); h("cons-h-t","[#mkCons h t]"); h("eq-h","[#equalsData h]"); h("h-list","[#listData t]"); h("unlist-h","[#unListData h]")
h("snd","[open (\\ _ #headList)]"); h("snd-h","[open (\\ _ #headList) h]"); h("openhd","[open #headList]"); h("open-test","[open test]"); h("open","open")
for i in "01":
    h("c%s"%i,"(constr %s)"%i); h("c%s-h"%i,"(constr %s h)"%i); h("c%s-t"%i,"(constr %s t)"%i); h("c%s-h-t"%i,"(constr %s h t)"%i)
h("k-h","(\\ k [k h])"); h("k-t","(\\ k [k t])"); h("k-h-t","(\\ k [k h t])"); h("k-t-h","(\\ k [k t h])"); h("k-r-h","(\\ r k [k r])"); h("swap","(\\ r l [l r])"); h("caseof","(\\ l (case l))"[:0]+"(\\ l k (case l k))"); h("case-k","(\\ k (case h k))"[:0]+"(\\ r k (case r k))")
TP={"h":"[test h]","ht":"[test h t]","th":"[test t h]"}
def defs():
    o={}
    for tn,tt in TP.items():
        for hn,ht in HIT.items():
            for order in ("tr","rt"):
                if order=="rt" and hn not in ("headList","tailList","id","h","t","unit","snd","k-h","c1-h","K-h"): continue
                if tn!="h" and hn not in ("headList","tailList","id","h","t","unit","snd"): continue
                ar="test raw" if order=="tr" else "raw test"
                o["%s.%s.%s"%(hn,tn,order)]="(\\ %s (case [#unListData raw] [(\\ p [p p]) (\\ s h t (case %s (case t [s s]) %s))]))"%(ar,tt,ht)
    for tn,tt in {"u":"(case [#unConstrData h] test)","o":"[open test h]","uh":"[test [#unConstrData h]]","ho":"[(case [#unConstrData h] test) h]"}.items():
        for hn in ("headList","tailList","id","h","t","unit","snd"): o["%s.%s.tr"%(hn,tn)]="(\\ test raw (case [#unListData raw] [(\\ p [p p]) (\\ s h t (case %s (case t [s s]) %s))]))"%(tt,HIT[hn])
    # the loop written on the unwrapped list; the knot inside or outside; the caller ties the knot (Y8's other protocols)
    LB="(\\ s h t (case [test h] (case t [s s]) #headList))"
    o["branch"]="(\\ test [(\\ p [p p]) %s])"%LB
    o["branch-self"]="(\\ test s h t (case [test h] (case t [s test s]) #headList))"
    o["list"]="(\\ test l [(\\ p [p p]) (\\ s l (case l (\\ h t (case [test h] [s s t] #headList)))) l])"
    o["miss-unit"]="(\\ test raw (case [#unListData raw] [(\\ p [p p]) (\\ s h t (case [test h] (case t [s s] unit) #headList))]))"
    o["empty-unit"]="(\\ test raw (case [#unListData raw] [(\\ p [p p]) (\\ s h t (case [test h] (case t [s s]) #headList))] unit))"
    o["knot-test"]="(\\ test raw [(\\ p [p p raw]) (\\ s r (case [#unListData r] (\\ h t (case [test h] [s s [#listData t]] #headList))))])"
    # a hit handed in as an argument: first, middle, last
    for ar in ("k test raw","test k raw","test raw k"): o["given-%s.h"%ar.replace(" ","-")]="(\\ %s (case [#unListData raw] [(\\ p [p p]) (\\ s h t (case [test h] (case t [s s]) k))]))"%ar
    o["given-h.h"]="(\\ k test raw (case [#unListData raw] [(\\ p [p p]) (\\ s h t (case [test h] (case t [s s]) [k h]))]))"
    # the test's own result is the answer: the test gets the way on
    o["cps.h"]="(\\ test raw (case [#unListData raw] [(\\ p [p p]) (\\ s h t [test h (\\ _ (case t [s s]))])]))"
    o["miss-last"]="(\\ test raw (case [#unListData raw] [(\\ p [p p]) (\\ s h t [(case [test h] (\\ m (case t m)) (\\ _ #headList)) [s s]])]))"
    return o
EQ="[#equalsData r own]"
LIB3={"bool":"[open (\\ r _ %s)]"%EQ,"c-out":"[open (\\ r res (case %s false (constr 1 [#headList res])))]"%EQ,"c-val":"[open (\\ r res (case %s false (constr 1 [open (\\ _ #headList) [#headList res]])))]"%EQ,"c0":"[open (\\ r res (case %s false (constr 1)))]"%EQ,"c-2":"[open (\\ r res (case %s false (constr 1 r res)))]"%EQ,"swap":"[open (\\ r res (case %s true (constr 0 res)))]"%EQ,
 "pass":"[open (\\ r res (case %s false res))]"%EQ}
SITE={ # allowed outer names, builtins, constants, library, extra parts
 "s1":("new open g poster","headList tailList unMapData unListData equalsData chooseList","u f",[]),
 "s2":("new","headList tailList","u",[]),
 "s3":("new open ins own","headList tailList unConstrData unListData","u",list(LIB3.values())),
}
SND="[open (\\ _ #headList)]"; T3X=expand0=None
SPLIT={"s3b":("o6","[%1% [search %0% ins]]",["@o7@",SND])}
BIND={"s3b":"[%1% [#headList [search %0% ins]]]"}
for n,t in LIB3.items(): SPLIT["s3B."+n]=("o6","[%1% [search [2000 @o7@ ] ins]]".replace("[2000 @o7@ ]","%0%"),[t,SND])
for n,t in list(LIB3.items())+[("orig","@o7@")]: SPLIT["s3C."+n]=("o6","[open (\\ _ #headList) [search %0% ins]]",[t])
SPLIT["s2c"]=("s2","[%1% (case %0% #dropList)]",["[#unConstrData "+WC+"]","[new "+T2("tag")+" "+OUTS+"]"])
SPLIT["s1c"]=("s1",None,None)
SPLIT["s1b"]=("s1","[(\\ x x) %0%]",["(case g [new [#equalsData poster]])"])
for n,t in list(LIB3.items())+[("orig","@o7@")]: SPLIT["s3X."+n]=("o6","[%1% %0%]",["[new "+t+" ins]",SND])
SPLIT["s2b"]=("s2","(case %0% (\\ kt %1%))",["[#unConstrData "+WC+"]","[new "+T2("kt")+" "+OUTS+"]"])
def job(b,cid,site,new,slack,step=8,pre=0,lib=None,allow=None,name="new"):
    sub=None
    if site in SPLIT: sub=site; site=SPLIT[site][0]
    q=b.sites[site]
    if sub and SPLIT[sub][1]:
        o,k=SPLIT[sub][1:]
        
        q=dict(orig=o,kept=k)
    while re.fullmatch(r"@\w+@",q["orig"]): site=q["orig"].strip("@"); q=b.sites[site]
    al,bl,co,li=SITE[site if site in SITE else "s3"]
    if sub=='s1c': al,bl='new g','headList'
    if sub=='s1b': al,bl='new g poster','headList tailList chooseList unMapData listData'
    if sub and sub[:3]=='s3X': al,bl='open','headList tailList unConstrData'
    if sub=='s2c': al,bl='new','headList tailList chooseList listData dropList'
    if sub=='s2b': al,bl='new','headList tailList chooseList listData unConstrData unListData'; 
    if allow is not None: al=allow
    if sub: li=[]
    if lib is not None: li=lib
    region=fill(q["orig"],["[2000 %s]"%k for k in q["kept"]]); region=b.expand(region)
    txt=prog(b,{},"(let (%s %s) "%(name,new),")") if name else prog(b)
    # put the mark in: expand with the site overridden
    chain=[site]; over={site:"[1001 "+region+"]"}
    txt="(let (search %s open %s) (let (%s %s) %s))"%(b.search,b.open,name,new,b.expand(b.body,over))
    sc=scope(txt); lv=[i for i,n in enumerate(sc) if n in al.split()]
    size=uplc.bits(uplc.parse(txt.replace("[1001","[(\\ _ unit)").replace("[2000","[unit")),0)
    toks=" ".join(T.tok(uplc.parse(txt)))
    return "%s@%s|%s|%s|%s|%s|%s|"%(cid,sub or site,toks," ".join(map(str,lv)),bl,co,";".join(libtok(x,sc) for x in li)),sc
TODAY={'s2c':25,'s1c':34,'s2b':10,'s1b':0,**{k:4 for k in SPLIT if k[:3]=='s3X'},**{k:36 for k in SPLIT if k[:3]=='s3B'},**{k:36 for k in SPLIT if k[:3]=='s3C'},'s1':34,'s2':30,'s3':71,'s3b':36,'s3c':71,'o1':32,'o3':16,'o4':32,'o6':39,'o7':16,'o8':48}
def sz(txt,free):
    t=uplc.parse("(\\ %s %s)"%(" ".join(free),txt)); return uplc.bits(t,0)-4*len(free)
if __name__=="__main__":
    b=BASES[sys.argv[1]]; out=open(sys.argv[2],"w"); D=defs(); names=sys.argv[5].split(",") if len(sys.argv)>5 else list(D); slack=int(sys.argv[4]); n=0
    for c in names:
        for s in sys.argv[3].split(","):
            j,sc=job(b,c,s,D[c],slack); o=TODAY[s]
            out.write("%s%d|%d|8\n"%(j,o-24+(slack%8) if s[:3]!='s3C' else 18,o+slack if s[:3]!='s3C' else 42)); n+=1
    print(n,"jobs",len(D),"conventions")
