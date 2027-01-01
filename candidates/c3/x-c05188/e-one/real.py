"""real.py FILE [MAXBITS] [N]: turns the lines joins.cpp writes into whole programs, prices them, lists the cheapest and checks the first N with check.sh"""
import sys, re, subprocess; from shapes import *
T={"START":START,"STARTDATA":f"(case [#unConstrData bnd] {N})","SIG":SIG,"KEYkk":KEY(),"KEYtk":KEY(a="tag"),"KEYkt":KEY(b="tag"),"CRED":CRED}
def rd(t):
    k=t.pop(0)
    if k in "([":
        o=[k]
        while t[0] not in ")]": o.append(rd(t))
        t.pop(0); return o
    return k
def wr(x):
    if isinstance(x,str): return T.get(x,x)
    if x[0]=="[":
        if x[1]=="KEYOF": return KEY(cred=wr(x[2]))
        if x[1]=="OW": return f"[O {wr(x[2])} w]"
        if x[1]=="OB": return f"[O {wr(x[2])} bnd]"
        return "["+" ".join(map(wr,x[1:]))+"]"
    return "("+" ".join(map(wr,x[1:]))+")"
def whole(line,named=None):
    b=wr(rd(re.findall(r"[()\[\]]|[^\s()\[\]]+",line)))
    named=" m " in f" {re.sub(r'[()\\[\\]]',' ',line)} " if named is None else named
    return prog(f"[(\\ m {b}) {SIG}]" if named else b)
if __name__=="__main__":
    named=None if len(sys.argv)<5 else sys.argv[4]=="1"
    ls=sorted({(int(l.split(" ",1)[0]),l.split(" ",1)[1].strip()) for l in open(sys.argv[1])}); mx=int(sys.argv[2]) if len(sys.argv)>2 else 9999; R=[]
    for b,l in ls:
        if b>mx: break
        try: s=whole(l,named)
        except Exception as e: print("?",l,e); continue
        r=P.price(s,ctx); R.append((r[2] if r else 1e9,b,r[0] if r else 0,l,s))
    R.sort(); print(len(R),"programs, counted bits differ from real on",sum(x[1]!=x[2] and x[2]!=0 for x in R))
    for i,(p,b,rb,l,s) in enumerate(R[:int(sys.argv[3]) if len(sys.argv)>3 else 10]):
        f=H/f"tmp-{i}.src"; f.write_text(s+"\n"); o=subprocess.run([str(H.parents[1]/"tools-b87ff1/check.sh"),"escrow",str(f)],capture_output=True,text=True).stdout.strip().split("\n")[-1]
        print(f"{p:.2f} {rb} bits (counted {b}) {o.split('|')[-1].strip()}\n    {l}")
