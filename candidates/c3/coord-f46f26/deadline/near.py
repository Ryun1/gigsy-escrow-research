"""near.py: the best named version (named.tsv) of each program that's right on the quick cases."""
import glob,subprocess; from concurrent.futures import ThreadPoolExecutor
R='/Users/xxxx/auto-research/gigsy-escrow-research/'; E=R+'candidates/c3/'
L=[l.rstrip('\n').split('\t') for l in open(E+'coord-f46f26/deadline/named.tsv')]; best={}
for q,b,w,n,s in L:
    if w!='as it is' and (n not in best or float(q)<best[n][0]): best[n]=(float(q),int(b),w)
F={}
for f in [x for g in ("escrow/best-10[12]*.src","x-c05188/e-*/*.src","x-9ee18e/**/*.src","coord-f46f26/rivals/*.src","coord-f46f26/repair/two/*.src") for x in glob.glob(E+g,recursive=True)]: F.setdefault('/'.join(f.split('/')[-2:]),f)
def ok(n):
    if ':' in n: return True
    if n not in F: return None
    return '| 0 of 17418 wrong' in subprocess.run([E+'tools-b87ff1/check.sh','escrow',F[n]],capture_output=True,text=True,cwd=R).stdout
C=sorted((v,n) for n,v in best.items() if v[0]<10232)
with ThreadPoolExecutor(4) as P: r=list(P.map(lambda c:ok(c[1]),C))
G=[c for c,o in zip(C,r) if o]; print(len(C),'near ones,',len(G),'right,',r.count(None),'files gone'); seen=set()
for (q,b,w),n in G:
    k=(round(q,1),b,w)
    if k not in seen: seen.add(k); print(f'{q:.2f} {b} bits run {q-44*(-(-(b+1)//8)+2):.1f}',w,n)
