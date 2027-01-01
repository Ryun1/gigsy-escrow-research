"""limit.py: the most a program may cost per signer before the owner, given its cost for one lock with the owner first. Same model as batch.py (sizes, 16,384 bytes, 16.5M mem, 10G cpu)."""
M,U=16_500_000,10_000_000_000; ta,ts=(19027,6048007),(3130,903053)
h=lambda n:1 if n<24 else 2 if n<256 else 3
def size(L,N,mem):
    body=1+(1+h(L)+36*L)+(1+1)+(1+5)+(1+1+36)+(1+h(N)+30*N)+(1+34)
    wits=1+(1+h(N)+101*N)+(1+h(L)+sum(1+1+(1 if i<24 else 2 if i<256 else 3)+1+1+(3 if mem<65536 else 5)+5 for i in range(L)))
    return 1+body+wits+2
P=set()
for L in range(1,340):
    for n in range(124):
        if size(L,n+1,ta[0]+n*ts[0])>16384: break
        S=min(L*n,(M-L*ta[0])//ts[0],(U-L*ta[1])//ts[1])
        if S<0: break
        if S: P.add((L,S,n))
for name,a in (('cheapest start, 3,307',(6401,2901111)),('3,350',(6469,2833961)),('start + 6 steps',(7001,2997111)),('start + 12 steps',(7601,3093111)),('o1',(8241,3155522))):
    m=min(((M-L*a[0])/S,L,n,S) for L,S,n in P); c=min(((U-L*a[1])/S,L,n,S) for L,S,n in P)
    print(f'{name:24} start {a} | mem a signer at most {m[0]:.1f} (locks, others, places {m[1:]}) | cpu at most {c[0]:.0f} {c[1:]}')
