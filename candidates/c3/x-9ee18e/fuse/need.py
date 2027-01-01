# what each exact Data program lacks, as written and on bytes (+30 bits; run -176.4 signers outside, -191.1 keys outside: measured on g668/g698 and c1/c1d)
import re
R=[]
for l in open('d.txt'):
    p,b,r,w,n=re.match(r'\s*([\d.]+)\s+(\d+) bits run\s+([\d.]+) wrong (\d+)\s+(\S+)',l).groups()
    if w!='0': continue
    b=int(b);r=float(r);n=n[:-6]
    for t,db,dr in (('d',0,0),('b',30,176.4 if '-so-' in n else 191.1)):
        B=b+db;Q=r-dr
        lo=(B+1)//8*8-1; opts=[]
        for u in (lo,lo+8):
            lim=5000-44*((u+1)//8+2); opts.append((max(0,B-u),round(max(0,Q-lim),1),u))
        s,k=min((5.5*o[0]+o[1],o) for o in opts)
        R.append((s,n,t,B,round(Q,1),k))
for s,n,t,B,Q,k in sorted(R)[:26]: print(f'{n+"-"+t:16} {B} bits run {Q:7} lacks {k[0]} bits and {k[1]} run at {k[2]}')
print(len(R)//2,'exact forms on Data')
