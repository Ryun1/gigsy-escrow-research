"""ident.py: the outputs and inputs callers with an identity hit, each with its leftover check inside the region (snap5's layout; signers stay as today, on the old search).
Reports the program's bits for the region against today's code for the same region."""
import sys,json; from open_rows import *; L.clear()
A["id"]=A["id.h.tr"]; b=snap5; import copy
bb=copy.deepcopy(snap5); o4=bb.sites["o4"]["kept"][0]
AW="(case [#equalsData @s2@ poster] #chooseList)"; assert AW in o4; bb.sites["o4"]["kept"][0]=o4.replace(AW,"@aw@"); bb.sites["aw"]=dict(orig=AW,kept=[])
FR="open search new ins own txr w g poster kt tag fields v r mt rest".split()
def S(t): return uplc.bits(uplc.parse("(\\ %s %s)"%(" ".join(FR),bb.expand(t).replace("(data 82d87980d87a80)","unit"))),0)-4*len(FR)
TODAYAW=S(AW); meta={}
def run(name,reg,al,bl,co,lo,hi):
    mk("id","aw",reg,al,bl,co,lo,hi,base=bb,tag=name); plain=re.sub(r"\[1001 (.*)\]$",r"\1",reg) if reg.startswith("[1001") else reg
    ks=re.findall(r"\[2000 ",reg); meta["id@"+name]=None
def outer(name,pre,hole_kept,post,orig,al,bl,co,lo,hi):
    """pre/post = fixed code round the hole; orig = any text that holds the kept parts"""
    reg=pre+"[1001 "+fill(orig,["[2000 %s]"%k for k in hole_kept])+"]"+post; mk("id","aw",reg,al,bl,co,lo,hi,base=bb,tag=name)
    meta["id@"+name]=S(pre+"error"+post)-4+sum(S(k) for k in hole_kept)-TODAYAW
VAL=snap5.expand("@s3@"); K0="[#unConstrData "+WC+"]"
def TT(k,val): return "[#equalsData [#constrData %s [#mkCons w [#mkCons %s %s]]]]"%(k,val,NN)
E="[#equalsData poster]"; KEY="[#headList (case %s #dropList)]"%K0; P="[#equalsData poster %s]"%KEY
X=lambda k,val:"[new %s %s]"%(TT(k,val),OUTS); XO=lambda k,val:"[search %s %s]"%(TT(k,val),OUTS)
BL="headList tailList dropList chooseList"
# control: today's outputs caller and check, old search, must give today's 39
outer("ctl-old","",[E,K0,XO("kt",VAL)],"","(case [%0% (case %1% (\\ kt %2%))] #chooseList)","poster tag fields w",BL,"u",15,39)
# outputs: identity hit, leftover fields, map tail and range waiting
outer("out-key-by-hit","",[E,K0,X("kt",VAL)],"","(case [%0% (case %1% (\\ kt %2%))] #chooseList)","poster tag fields w",BL,"u",21,69)
outer("out-key-apart","",[P,X("tag",VAL)],"","(case %0% %1%)","tag fields w",BL,"u",6,54)
# inputs: the rest of the award runs inside the input test, the value comes as v; the hit is the identity
def inv(inner): return "[new [open (\\ r res (case %s false (case res [open (\\ _ v _ %s)])))] ins"%(EQ,inner)
VV="[#headList v]"; Cold="[#equalsData poster (case %s (\\ kt %s))]"%(K0,XO("kt",VV))
for n,i in (("true-false","(case %s true false)"%Cold),):
    outer("in-"+n,"",[inv(i)+"]"],"","%0%","fields w",BL,"u f",4,60)
# inputs and outputs both: the output search returns the map's tail, the input search the leftover fields
outer("both-inner","(\\ rest mt _ "+inv("")[:-len(")])))] ins")] ,[P,X("tag",VV)],")])))] ins rest])","(case %0% [%1% mt])","tag fields w mt",BL,"u f",6,48)
outer("both-outer","",["(\\ mt %s])"%inv("(case %s [%s mt])"%(P,X("tag",VV)))],"","%0%","fields w",BL,"u",4,60)
open("j.id","w").write("\n".join(L)+"\n"); json.dump(meta,open("id.meta","w")); print(len(L),"today",TODAYAW,meta)
