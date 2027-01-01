import re,os
M='candidates/c3/x-f4d10f/arch/micro/'; T=dict(swap=6229,counter=7774,secret=2233,owner=3306,escrow=10288); T.update({'time-lock':4995,'shop':5934,'two-of-three':5086})
for n,t in T.items():
    toks=open(f'{M}pool/{n}.tok').read().splitlines(); fs=open(f'{M}pool/{n}.txt').read().splitlines(); L=[]
    for l in open(f'{M}pool/{n}.chk'):
        m=re.match(r'program (\d+): approx ([\d.]+) (\d+) bits \| (\d+) of',l)
        if m and m[4]=='0': i=int(m[1]); b=int(m[3]); by=44*(b//8+3+(b//8+1>255)); r=float(m[2])-by; L.append((5.5*b+r,b,r,i))
    L.sort(); s=set(); out=[]
    for sm,b,r,i in L:
        if (b,round(r,1)) in s: continue
        s.add((b,round(r,1))); out.append((sm,b,r,i))
    base=out[0][0]; out=[o for o in out if o[0]<base+70][:40]; print(n,len(L),'right,',len(s),'prices;',len(out),'picked:',[(o[1],round(o[2])) for o in out][:14])
    os.makedirs(M+'seeds',exist_ok=True)
    with open(f'{M}seeds/{n}.list','w') as g:
        for sm,b,r,i in out: open(f'{M}seeds/{n}-{b}-{r:.0f}.tok','w').write(toks[i]+'\n'); g.write(f'{n}-{b}-{r:.0f} {fs[i]}\n')
