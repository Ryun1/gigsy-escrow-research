"""asm.py: puts the cheapest solution of each caller together into a whole program without the old helper"""
import sys,re,json; from sjobs import *
def sols(files):
    S={}
    for f in files:
        for l in open(f):
            p=l.rstrip("\n").split("|",6) if l.startswith("SOL") else None
            if p: S.setdefault(p[1],[]).append((int(p[2]),float(p[3]),p[6]))
    return S
def region(b,site,cid,A,text):
    """solution text -> source for the site"""
    j,sc=job(b,cid,site,A,8); 
    if site in SPLIT:
        q=SPLIT[site]; kept=q[2] or b.sites[q[0]]["kept"]; orig=q[1] or b.sites[q[0]]["orig"]
    else: kept=b.sites[site]["kept"]; orig=b.sites[site]["orig"]
    kept=[kept[int(i)] for i in re.findall(r"%(\d)%",orig)]
    fr=lambda k:["kt"] if site in("s2","s2b") and re.search(r"(?<!\w)kt(?!\w)",k) and b.name!="c10" else []
    return untok(text,sc,[(k,fr(k)) for k in kept],"_"+site.replace(".","_"))
def build(b,new,over,openn=None):
    over={k:v.replace("@o6@","") if False else v for k,v in over.items()}
    body=b.expand(b.body,over); body=re.sub(r"(?<![\w#])search(?!\w)","OLD",body); body=re.sub(r"(?<![\w#])new(?!\w)","search",body)
    assert "OLD" not in body,"a caller still uses the old helper"
    return "(let (open %s search %s) %s)"%(openn or b.open,new,body) if re.search(r"(?<!\w)open(?!\w)",new)==None else "(let (open %s) (let (search %s) %s))"%(openn or b.open,new,body)
if __name__=="__main__":
    base,cid,out=sys.argv[1:4]; b=BASES[base]; A=json.load(open("defs.json"))[cid]; S=sols(sys.argv[4:]); over={}
    for l,site in (("s1","s1"),("s2","s2"),("o6","s3")):
        c=[(p,k,t) for k,v in S.items() if k.startswith(cid+"@"+site) for (_,p,t) in v]; c.sort(); p,k,t=c[0]; over[l]=region(b,k.split("@")[1],cid,A,t); print(k,over[l][:200])
    s=build(b,A,over); open(out,"w").write(s+"\n"); print(uplc.bits(uplc.parse(s)),"bits; same as snap5:",uplc.parse(s)==0 or norm(s)==norm(prog(snap5)))
