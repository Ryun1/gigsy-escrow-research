"""priced.py LIST: puts each award branch of the planner's list into d6b and prices it. Prints the frontier."""
import sys; sys.path[:0]=['/Users/xxxx/auto-research/gigsy-escrow-research/candidates/c3/x-c05188/fractions']
import price as p, uplc
src=(p.H.parent/'e-pairs/d6b.src').read_text(); a=src.index(r"(\ w ex [#equalsData"); i=a; n=0
while 1:
    n+=src[i] in '(['; n-=src[i] in ')]'; i+=1
    if n==0: break
A,B=src[:a],src[i:]; ctx=p.scored('escrow'); R=[]
if len(sys.argv)>2:   # helpers named: N, H, F
    d={'N':r"N (\ _ #headList) ",'F':r"F [O (\ h _ h)] "}
    for k in sys.argv[2]: 
        if k=='F': B0=B
        A=A.replace(") [O [O (\\ ins",") [O [O (\\ ins"); A=A.replace("(let (","(let ("+d[k],1) if k=='N' else A
    if 'N' in sys.argv[2]: A=A.replace(r"(case [#unConstrData bnd] (\ _ #headList))","(case [#unConstrData bnd] N)"); B=B.replace(r"(case [#unConstrData bnd] (\ _ #headList))","(case [#unConstrData bnd] N)")
bad=0
for l in open(sys.argv[1]):
    c,t=l.split(' ',1); q=p.price(A+t.strip()+B,ctx)
    if q is None: bad+=1; continue
    R.append((q[2],q[0],q[1],int(c),t.strip()))
R.sort(); print(len(R),'priced',bad,'refused'); seen=set()
for x in R:
    k=(round(x[0],1),x[1])
    if k in seen: continue
    seen.add(k); print(f"{x[0]:.2f} {x[1]} bits run {x[2]:.1f} branch {x[3]}  {x[4][:int(sys.argv[3]) if len(sys.argv)>3 else 420]}")
    if len(seen)>=14: break
