"""real.py SOL [N] [M]: turns pj's lines into programs, compares its price with fractions/price.py on the first M, checks the first N right and N wrong ones with check.sh. HL=1, TEST=1 as in the run."""
import sys, re, subprocess, os, hashlib; from parts import *
HL,TEST=os.environ.get("HL")=="1",os.environ.get("TEST")=="1"
SIG="(case g [W t])" if TEST else S.SIG
T={"START":S.START,"STARTDATA":f"(case [#unConstrData bnd] {S.N})","RAW":"[#unConstrData bnd]","SIG":SIG,"KEYkk":S.KEY(),"KEYtk":S.KEY(a="tag"),"KEYkt":S.KEY(b="tag"),"CRED":S.CRED}
def rd(t):
    k=t.pop(0)
    if k in "([":
        o=[k]
        while t[0] not in ")]": o.append(rd(t))
        t.pop(0); return o
    return k
def wr(x):
    if isinstance(x,str): return T.get(x,x)
    if x[0]=="[" and str(x[1]).startswith("KEY") and len(x)==3 and x[1] not in T:
        z=wr(x[2]); k=x[1][3:]
        if k[0]=="c": return S.KEY(cred=z,**({"a":"tag"} if k=="co" else {"b":"tag"} if k=="cd" else {}))
        if k=="w": return S.KEY().replace("[#constrData kt ex]",z)
        return S.KEY(**{{"o":"a","d":"b","l":"ex"}[k]:z})
    a,b=("[","]") if x[0]=="[" else ("(",")"); return a+" ".join(map(wr,x[1:]))+b
def prog_of(cls,line,named=False):
    b=wr(rd(re.findall(r"[()\[\]]|[^\s()\[\]]+",line)))
    if named or os.environ.get("NAMED")=="1" or re.search(r"(?<![\w#])m(?![\w])"," "+re.sub(r"[()\[\]]"," ",line)+" "): b=f"[(\\ m {b}) {SIG}]"
    b={"0":f"(case {b} unit)","1":f"(case {b} error unit)","L":f"[(\\ _ unit) {b}]"}.get(cls,b)
    if TEST: b=f"[(\\ t {b}) [#equalsData cre]]"
    s=S.prog(b)
    if cls=="E": s=s.replace("(\\ cre dl nil _ ","(\\ cre dl nil ",1)
    if HL: s=s.replace("#headList","HD").replace("(let (W ","(let (HD #headList W ",1)
    return s
def check(f): return subprocess.run([str(H.parents[1]/"tools-b87ff1/check.sh"),"escrow",str(f)],capture_output=True,text=True).stdout.strip().split("\n")[-1]
if __name__=="__main__":
    N=int(sys.argv[2]) if len(sys.argv)>2 else 10; M=int(sys.argv[3]) if len(sys.argv)>3 else 60
    L=sorted({tuple(l.strip().split(" ",5)) for l in open(sys.argv[1])},key=lambda x:float(x[0])); diff=0; n={True:0,False:0}
    print(len(L),"lines,",sum(x[3]=="0{}" for x in L),"right on the small cases")
    for i,(p,bits,run,wrong,cls,line) in enumerate(L):
        good=wrong=="0{}"
        if i>=M and n[good]>=N: continue
        s=prog_of(cls,line); r=P.price(s,ctx)
        if r is None: print("REFUSES a scored one",p,line); diff+=1; continue
        if r[0]!=int(bits) or abs(r[2]-float(p))>.02: diff+=1; print(f"  differs: said {p} {bits}, is {r[2]:.2f} {r[0]}: {line}") if diff<9 else None
        if n[good]<N:
            n[good]+=1; f=H/f"tmp-{hashlib.sha1(s.encode()).hexdigest()[:8]}.src"; f.write_text(s+"\n"); c=check(f)
            print(f"{r[2]:.2f} {r[0]} bits run {r[1]:.1f} small cases {wrong} | {c.split('.src ',1)[-1]}\n    {cls} {line}   {f.name}")
    print("price or bits differ on",diff)
