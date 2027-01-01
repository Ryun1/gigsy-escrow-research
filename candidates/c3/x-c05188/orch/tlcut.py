"""Time-lock with the time test cut out, from several layouts, and the test as a ready piece."""
import sys,os
R='/Users/xxxx/auto-research/gigsy-escrow-research/'; C=R+'candidates/c3/'; os.chdir(R)
sys.path[:0]=[R+'lab/c3',R+'lab']; import cases, uplc
def end(s,i):
    d=0
    while True:
        d+=s[i] in '(['; d-=s[i] in ')]'; i+=1
        if d==0: return i
for n,f in {'tl-live':'time-lock/best-4996.src','tl-twice':'x-c05188/signers/t-context-twice.src','tl-named':'x-c05188/signers/t-fields-named.src'}.items():
    s=''.join(l for l in open(C+f) if not l.startswith('#')); i=s.index('(case [#lessThanInteger'); j=end(s,i); a=i+6; b=end(s,a); lt=s[a:b]; assert s[b:j].strip()=='#headList)',s[b:j]
    open(C+f'x-c05188/orch/cut/{n}-notime.src','w').write(s[:i]+'#headList'+s[j:])
    t=cases.tok(uplc.parse(s)).split(); k=next(k for k in range(len(t)) if t[k:k+4]==['a','a','b','lessThanInteger'])
    sys.path.insert(0,C+'x-c05188/orch')
    def term(t,i):
        x=t[i]
        if x=='a': return term(t,term(t,i+1))
        if x in('l','f','d'): return term(t,i+1)
        if x in('v','b','ki'): return i+2
        if x=='c':
            m=int(t[i+1]); q=term(t,i+2)
            for _ in range(m): q=term(t,q)
            return q
        return i+1
    open(C+f'x-c05188/orch/cut/{n}-notime.piece','w').write(' '.join(t[k:term(t,k)]))
