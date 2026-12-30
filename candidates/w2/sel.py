# sel.py PROG.tok B LO HI OUT: pieces of at most B bits that use at least one node numbered LO..HI
import sys; a=sys.argv; sys.argv=[a[0],a[1],a[2]]; import jobs as J
sys.argv=a; LO,HI=int(a[3]),int(a[4])
B=int(a[2])
for r in range(len(J.N)):
    if J.N[r][0]<=B: J.grow(r,J.N[r][0],[],list(J.N[r][1]))
def nodes(r,k):
    if r in k: return
    yield r
    for c in J.N[r][1]: yield from nodes(c,k)
o=[(own,r,k) for own,r,k in J.out if any(LO<=x<=HI for x in nodes(r,set(k)))]
o.sort(key=lambda t:(t[1],len(t[2])))
open(a[5],"w").write("\n".join(":".join(map(str,(r,0,*k))) for own,r,k in o)+"\n"); print(B,len(o))
