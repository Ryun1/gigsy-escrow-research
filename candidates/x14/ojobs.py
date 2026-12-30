"""ojobs.py OUT SITES SLACK HIDE [NAMES]: jobs for the conventions of `open`. HIDE=1: the old open may not be used in the region (all callers moved); 0: both may stay side by side."""
import sys,json; from sjobs import *; import mut
U="(case [#unConstrData x] %s)"
OD={
"ht":"(\\ k x "+U%"(\\ _ fs (case fs k))"+")",
"ht-nest":"(\\ k x (case "+U%"(\\ _ f f)"+" k))",
"t-ht":"(\\ k x "+U%"(\\ t fs (case fs [k t]))"+")",
"ht-t":"(\\ k x "+U%"(\\ t fs [(case fs k) t])"+")",
"t-f":"(\\ k x "+U%"k"+")","f-t":"(\\ k x "+U%"(\\ t f [k f t])"+")","f":"(\\ k x "+U%"(\\ _ f [k f])"+")",
"fval":"(\\ x "+U%"(\\ _ f f)"+")","drop":"(\\ x "+U%"#dropList"+")","drop-k":"(\\ k x (case "+U%"#dropList"+" k))",
"h":"(\\ k x "+U%"(\\ _ f [k [#headList f]])"+")","th":"(\\ k x "+U%"(\\ t f [k t [#headList f]])"+")","hval":"(\\ x "+U%"(\\ _ #headList)"+")","tl":"(\\ x "+U%"(\\ _ #tailList)"+")",
"tl-h":"(\\ k x "+U%"(\\ _ fs (case fs (\\ h tl [k tl h])))"+")",
"kl-ht":"(\\ x k "+U%"(\\ _ fs (case fs k))"+")","kl-tht":"(\\ x k "+U%"(\\ t fs (case fs [k t]))"+")","kl-tf":"(\\ x k "+U%"k"+")","kl-f":"(\\ x k "+U%"(\\ _ f [k f])"+")",
"t0-ht":"(\\ k x "+U%"(\\ t fs (case t (case fs k)))"+")","t0-f":"(\\ k x "+U%"(\\ t f (case t [k f]))"+")","t0-fval":"(\\ x "+U%"(\\ t f (case t f))"+")",
"tag-ab":"(\\ a b x "+U%"(\\ t fs (case t (case fs a) (case fs b)))"+")","tag-ab-f":"(\\ a b x "+U%"(\\ t fs (case t [a fs] [b fs]))"+")","tag-a-ht":"(\\ a b x "+U%"(\\ t fs (case t (case fs a) b))"+")","tag-ab0":"(\\ a b x "+U%"(\\ t fs (case t a b))"+")","tag-fs2":"(\\ a b x "+U%"(\\ _ fs (case fs a b))"+")","ab-t":"(\\ a b x "+U%"(\\ t fs [(case fs a b) t])"+")",
"dbl":"(\\ k [open [open k]])","dbl-x":"(\\ k x [open [open k] x])","tri":"(\\ k [open [open [open k]]])","dblown":"(\\ k x "+U%"(\\ _ fs (case fs [open k]))"+")",
"snd":"[open (\\ _ #headList)]","fst":"[open (\\ h _ h)]","sec":"(\\ _ #headList)","sndl":"(\\ l (case l (\\ _ #headList)))","flip":"(\\ k l (case l k))","c-open":"(\\ k l (case l [open k]))","c-dbl":"(\\ k l (case l [open [open k]]))",
"open-self":"(\\ k x (case x [open k]))","skip1":"(\\ k [open (\\ _ k)])","only":"(\\ k [open (\\ h _ [k h])])","drop1":"(\\ k [open (\\ h _ k)])",
"case-raw":"(\\ k r (case [#unListData r] k))","unw":"(\\ f k x (case [f x] k))",
}
OT={"o1":32,"o3":34,"o4":50,"o6":39,"o7":16,"o8":48,"red":41,"wc":52}
import lay,os
if os.environ.get('OMUT'): OD={**OD,**json.load(open('omut.json'))}
KR="(case tag (case fields (\\ w (case [#equalsData @s2@ poster] #chooseList))) (\\ _ @o8@))"
def bits_of(d): return mut.bt(mut.of(d,["search","open"]))
if __name__=="__main__":
    out,sites,slack,hide=sys.argv[1],sys.argv[2].split(","),int(sys.argv[3]),int(sys.argv[4]); names=(list(OD) if sys.argv[5]=="*" else [k for k in OD if k[0]=="w" and k[1:].isdigit()] if sys.argv[5]=="w*" else sys.argv[5].split(",")) if len(sys.argv)>5 else list(OD)
    b=BASES[os.environ.get('BASE','snap5')]; o4=b.sites["o4"]["kept"][0]
    b.sites["red"]=dict(orig="(case [#unConstrData red] (\\ tag fields %0%))",kept=[KR]); b.sites["o4"]["kept"][0]=o4.replace("(case [#unConstrData red] (\\ tag fields (case tag (case fields (\\ w (case [#equalsData @s2@ poster] #chooseList))) (\\ _ @o8@))))","@red@")
    assert "@red@" in b.sites["o4"]["kept"][0]
    b.sites["wc"]=dict(orig=WC,kept=[]); b.sites["s2"]["kept"][0]="[#unConstrData @wc@]"
    b.sites["o6"]=dict(orig=b.sites["o6"]["orig"].replace("[search %0% ins]","%0%"),kept=["[search @o7@ ins]"])
    al=("new" if hide else "new open"); ex={"o3":" more","o4":" opt","red":" red","wc":" w","o6":""}
    n=0
    with open(out,"w") as o:
        for c in names:
            for s in sites:
                SITE[s]=(al+ex.get(s,""),"headList tailList unConstrData dropList chooseList" if s!="red" else "headList tailList unConstrData","u 0" if s!="red" else "u",[])
                j,_=job(b,"O."+c,s,OD[c],slack); t=OT[s]; o.write("%s%d|%d|8\n"%(j,max(8,t-24+slack%8),t+slack)); n+=1
    json.dump({k:[v,bits_of(v)] for k,v in OD.items()},open("odefs.json","w"),indent=0); print(n,{k:bits_of(v) for k,v in OD.items()})
