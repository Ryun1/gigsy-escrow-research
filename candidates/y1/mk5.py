"""name #headList (hd) or (\\ _ #headList) (sk) once, in c10, c11, c12 and e1; hd as first or last binder"""
import re
for n,f in dict(c10="candidates/y0/mix/h/c10.src",c11="candidates/y0/mix/h/c11.src",e1="candidates/x8/e1.src",c12="candidates/y1/c12-0.src").items():
    s=" ".join(open(f).read().split())
    a=s.replace("#headList","hd").replace("(let (","(let (hd #headList) (let (",1); assert a!=s
    b=s.replace("(\\ _ #headList)","sk").replace("(let (","(let (sk (\\ _ #headList)) (let (",1)
    for k,t in dict(hd=a,sk=b).items(): open(f"candidates/y1/{n}-{k}.src","w").write(t+")\n")
