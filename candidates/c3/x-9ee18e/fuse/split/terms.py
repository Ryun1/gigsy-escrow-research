"""terms.py: every term up to a size, in core2's notation. Bits exact. K = KEYS counted 0 (its opening is priced apart).
terms(scope, size, k): exact size; scope = tuple of names; k = how many KEYS (0 or 1). No [(\\ v ..) a] with v used less than twice unless a holds KEYS (then the place where it's dug matters)."""
import functools,sys
@functools.lru_cache(None)
def terms(sc,z,k,fresh,lit=True):
    o=[]
    if k==0:
        if z==12: o+=list(sc)
        if z==10: o.append('unit')
        if z==4: o.append('error')
    if k==1 and z==0: o.append('KEYS')
    if z>=4 and lit:
        v='v%d'%fresh; o+=[f'(\\ {v} {b})' for b in terms(sc+(v,),z-4,k,fresh+1)]
    for h,n in ((4,2),(6,2),(7,3)):       # application, case with one branch, with two
        if z<h: continue
        for zs in split(z-h,n):
            for ks in split(k,n):
                ps=[]
                for i,(a,b) in enumerate(zip(zs,ks)):
                    t=terms(sc,a,b,fresh)
                    if i==0: t=[x for x in t if x not in('unit','error') and not (x[0]=='(' and x[1]=='\\' and (h!=4 or red(x,zs[1],ks[1])))]
                    elif h==4: t=[x for x in t if x!='error']
                    if h!=4 and i==1 : t=[x for x in t if x not in ('error',)]
                    ps.append(t)
                if h==4: o+=[f'[{a} {b}]' for a in ps[0] for b in ps[1]]
                elif h==6: o+=[f'(case {a} {b})' for a in ps[0] for b in ps[1]]
                else: o+=[f'(case {a} {b} {c})' for a in ps[0] for b in ps[1] for c in ps[2]]
    return tuple(o)
def red(x,za,ka):  # a redex only as a real let: used twice, or it holds KEYS
    v=x.split()[1]; import re
    return ka==0 and len(re.findall(r'\b%s\b'%v,x))-1<2
def split(z,n):
    if n==1: yield (z,); return
    for a in range(z+1):
        for r in split(z-a,n-1): yield (a,)+r
if __name__=='__main__':
    tot=0
    for z in range(16,int(sys.argv[1])+1):
        n=len(terms((),z,1,0)); tot+=n; print(z,n,tot)
