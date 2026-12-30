"""lay.py: the bases as templates. @sN@ = a caller; %j% inside a caller = its kept part j. Programs are built by plain text substitution, names are unique."""
import sys,re
from pathlib import Path
R0=Path(__file__).resolve().parents[2]; sys.path[:0]=[str(R0/"lab"),str(Path(__file__).resolve().parent)]
import uplc, tok as T
S0="(\\ test raw (case [#unListData raw] [(\\ p [p p]) (\\ s h t (case [test h] (case t [s s]) #headList))]))"
O0="(\\ k x (case [#unConstrData x] (\\ _ fs (case fs k))))"
SID=S0.replace("#headList))]","(\\ z z)))]")
WC="(case [#unConstrData w] (\\ _ #headList))"
OUTS="(case txr (\\ _ #headList))"
NN="[#unListData (data 82d87980d87a80)]"
def T2(k): return "[#equalsData [#constrData %s [#mkCons w [#mkCons @s3@ %s]]]]"%(k,NN)
T3="[@o7@ (\\ r res (case [#equalsData r own] false (constr 1 res)))]"
class B:  # base: body text with sites
    def __init__(s,name,search,body,sites,open_=O0): s.name=name; s.search=search; s.body=body; s.sites=sites; s.open=open_
    def expand(s,txt,over={}):
        while True:
            m=re.search(r"@(\w+)@",txt)
            if not m: return txt
            k=m[1]; v=over.get(k)
            if v is None: q=s.sites[k]; v=fill(q["orig"],q["kept"])
            txt=txt[:m.start()]+v+txt[m.end():]
def fill(orig,kept): return re.sub(r"%(\d)%",lambda m:kept[int(m[1])],orig)
REF="[@o8@]"
snap5=B("snap5",S0,"@o1@",{
 "o1":dict(orig="[open [open %0%]]",kept=["(\\ ins txr cr (case cr (\\ red more @o3@)))"]),
 "o3":dict(orig="(case more [open %0%])",kept=["(\\ own opt _ @o4@)"]),
 "o4":dict(orig="(case opt [open [open %0%]])",kept=["(\\ poster dl _ _ (case [#dropList 6 txr] (\\ range g (case [(case [#unMapData @s1@] (\\ _ (case [#unConstrData red] (\\ tag fields (case tag (case fields (\\ w (case [#equalsData @s2@ poster] #chooseList))) (\\ _ @o8@)))))) range] error unit))))"]),
 "s1":dict(orig="(case g [search %0%])",kept=["[#equalsData poster]"]),
 "s2":dict(orig="(case %0% (\\ kt [search %1% %2%]))",kept=["[#unConstrData "+WC+"]",T2("kt"),OUTS]),
 "s3":dict(orig="@o6@",kept=[]),
 "o6":dict(orig="[open (\\ _ #headList) [search %0% ins]]",kept=["@o7@"]),
 "o7":dict(orig="[open %0%]",kept=["(\\ r res (case [#equalsData r own] false (constr 1 res)))"]),
 "o8":dict(orig="[open [open [open %0%]]]",kept=["(\\ s _ _ _ (case [#lessThanEqualsInteger [#unIData s] [#unIData [#headList dl]]] fields))"]),
})
import copy
c10=copy.deepcopy(snap5); c10.name="c10"
c10.sites["o4"]["kept"]=["(\\ poster dl _ _ (case [#dropList 6 txr] (\\ range g (case [(case [#unMapData @s1@] (\\ _ (case [#unConstrData red] (\\ tag fields (case fields (\\ w (case [#equalsData @s2@ poster] #chooseList)) (\\ _ @o8@)))))) range] error unit))))"]
c10.sites["s2"]=dict(orig="[[search %1% %2%] (case %0% #dropList)]",kept=["[#unConstrData "+WC+"]",T2("tag"),OUTS])
c10.sites["o8"]["kept"]=[c10.sites["o8"]["kept"][0].replace("fields","tag")]
blind=copy.deepcopy(snap5); blind.name="blind2"; blind.search=SID
blind.sites["s1"]["orig"]="(case g (\\ sg sr [#headList [search %0% sg sr]]))"
blind.sites["s2"]["orig"]="(case %0% (\\ kt kf [#headList [search %1% %2% kf]]))"
blind.sites["o6"]["orig"]="[open (\\ _ #headList) [#headList [search %0% ins]]]"
plk=copy.deepcopy(snap5); plk.name="plantk"; plk.open="(\\ x k (case [#unConstrData x] (\\ _ fs (case fs k))))"
D2="(\\ xa [open xa (\\ xb [open xb %0%])])"
plk.sites["o1"]["orig"]=D2; plk.sites["o3"]["orig"]="(case more (\\ xa [open xa %0%]))"; plk.sites["o4"]["orig"]="(case opt %s)"%D2
plk.sites["o6"]["orig"]="[open [search %0% ins] (\\ _ #headList)]"; plk.sites["o7"]["orig"]="(\\ xa [open xa %0%])"; plk.sites["o8"]["orig"]="(\\ xa [open xa (\\ xb [open xb (\\ xc [open xc %0%])])])"
BASES={plk.name:plk,**{b.name:b for b in (snap5,c10,blind)}}
def prog(b,over={},pre="",post=""): return "(let (search %s open %s) %s%s%s)"%(b.search,b.open,pre,b.expand(b.body,over),post)
def norm(s): return T.tok(uplc.parse(s))
def scope(txt,mark="1001"):
    """names in scope at the mark, by level"""
    def go(x,env):
        if isinstance(x,str): return None
        if x[0]=="APP":
            if x[1]==mark: return env
            for y in x[1:]:
                r=go(y,env)
                if r is not None: return r
            return None
        if x[0]=="\\": return go(x[-1],env+x[1:-1])
        if x[0]=="let":
            b=x[1]; ns=b[0::2]; es=b[1::2]
            # nested [(\ a b ..) e ..]
            for e in es:
                r=go(e,env)
                if r is not None: return r
            return go(x[2],env+ns)
        for y in x[1:]:
            r=go(y,env)
            if r is not None: return r
        return None
    return go(uplc.read(uplc.tokens(txt)),[])
def libtok(txt,sc):
    """library part: outer names become 3000+level"""
    for i,n in reversed(list(enumerate(sc))):
        if n=="_": continue
        txt=re.sub(r"(?<![\w#])%s(?!\w)"%re.escape(n),str(3000+i),txt)
    return " ".join(T.tok(uplc.parse(txt)))
def untok(t,sc,kept,tag):
    """solution text from the searcher -> source with names; kept part j printed as (constr 21j v..)"""
    def nm(m):
        i=int(m[1]); return sc[i] if i<len(sc) else ("_" if i==255 else "z%d%s"%(i,tag))
    t=re.sub(r"\bv(\d+)\b",nm,t)
    def kp(m):
        j=int(m[1])-210; k,fr=kept[j]; vs=m[2].split()
        for a,b in zip(fr,vs): k=re.sub(r"(?<![\w#])%s(?!\w)"%a,b,k)
        return k
    return re.sub(r"\(constr (21\d)((?: \w+)*)\)",kp,t)
if __name__=="__main__":
    open('plantk.src','w').write(prog(plk)+'\n')
    for b,f in ((snap5,"r2-bits/snap5.src"),(c10,"x0/try/c10.src"),(blind,"w0/plant-blind2.src")):
        a=norm(prog(b)); c=norm((R0/"candidates"/f).read_text()); print(b.name,a==c,uplc.bits(uplc.parse(prog(b))))
