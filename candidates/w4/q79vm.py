"""Runs q79-set and q79-notposter on the judge's own machine: priced awards and refunds, plus poster-wins and poster-not-signing versions."""
import sys, subprocess, json, q79
import engine as E, gen, price
T={v:k for k,v in E.TAGS.items()}
def flat(t):
    o=[]
    def b(n,v): o.append(format(v,'0%db'%n))
    def var(n):
        while True:
            c=n&127;n>>=7; b(8,c|(128 if n else 0))
            if not n: break
    def bs(x):
        n=sum(map(len,o)); p=8-n%8; o.append('0'*(p-1)+'1')
        for i in range(0,len(x),255): b(8,len(x[i:i+255])); [b(8,y) for y in x[i:i+255]]
        b(8,0)
    def go(t):
        k=t[0]
        if k=='var': b(4,0); var(t[1]+1)
        elif k=='delay': b(4,1); go(t[1])
        elif k=='lam': b(4,2); go(t[1])
        elif k=='app': b(4,3); go(t[1]); go(t[2])
        elif k=='force': b(4,5); go(t[1])
        elif k=='error': b(4,6)
        elif k=='builtin': b(4,7); b(7,T[t[1]])
        elif k=='constr': b(4,8); var(t[1]); [(b(1,1),go(x)) for x in t[2]]; b(1,0)
        elif k=='case': b(4,9); go(t[1]); [(b(1,1),go(x)) for x in t[2]]; b(1,0)
        elif k=='con':
            b(4,4); ty=t[1]; b(1,1); b(4,{'int':0,'bytes':1,'unit':3,'bool':4,'data':8}[ty]); b(1,0); v=t[2]
            if ty=='int': var(2*v if v>=0 else -2*v-1)
            elif ty=='bytes': bs(v)
            elif ty=='bool': b(1,int(v))
            elif ty=='data': bs(bytes.fromhex(v) if isinstance(v,str) else E.cbor(E.constant('data',v)))
        else: raise Exception(k)
    var(1);var(1);var(0); go(t); n=sum(map(len,o)); o.append('0'*(7-n%8)+'1')
    s=''.join(o); return bytes(int(s[i:i+8],2) for i in range(0,len(s),8))
cfg=gen.load_config('round2'); aw,rf=price.contexts(cfg)
def ctxs(l): return [c for r in l for c in (r if isinstance(r,(list,tuple)) else [r]) if isinstance(c,E.D)]
def swap(d,a,b):
    if d.key==a.key: return b
    if d.k=='C': return E.D('C',(d.v[0],[swap(x,a,b) for x in d.v[1]]))
    if d.k=='L': return E.D('L',[swap(x,a,b) for x in d.v])
    if d.k=='M': return E.D('M',[(swap(x,a,b),swap(y,a,b)) for x,y in d.v])
    return d
def poster(c): return c.v[1][2].v[1][1].v[1][0].v[1][0].v[1][0] if c.v[1][2].v[1][1].v[1][0].v[1][0].k=='C' else c.v[1][2].v[1][1].v[1][0].v[1][0]
def winner(c): return c.v[1][1].v[1][0].v[1][0].v[1][0]
def unsigned(c):
    f=list(c.v[1][0].v[1]); f[8]=E.D('L',[E.D('B',b'\x77'*28)]); return E.D('C',(0,[E.D('C',(0,f)),*c.v[1][1:]]))
A,F=ctxs(aw),ctxs(rf)
sets=dict(award=A,refund=F,poster_wins=[swap(c,winner(c),poster(c)) for c in A],award_unsigned=[unsigned(c) for c in A],refund_unsigned=[unsigned(c) for c in F])
def runvm(h,cs):
    i=''.join('%s %s %s\n'%('x',h,E.cbor(c).hex()) for c in cs)
    r=subprocess.run(['node',str(gen.HERE/'vm.mjs')],input=i,capture_output=True,text=True); return [json.loads(x) for x in r.stdout.splitlines()]
ref=gen.reference(cfg)
for n in ('base-11038','q79-set','q79-notposter'):
    p=E.Program(q79.R/('candidates/x0/base-11038.src' if n[0]=='b' else f'candidates/w4/{n}.src')); fl=flat(p.term); h=(E.head(2,len(fl))+fl).hex()
    print(n,'bytes',len(h)//2,'kit',p.size)
    for k,cs in sets.items():
        out=runvm(h,cs); mine=[E.run(p.f,c) for c in cs]; want=[E.run(ref.f,c) is not None for c in cs]
        print('  ',k,'judge passes',sum(o[1] is True for o in out),'of',len(cs),'reference',sum(want),'same cost',all(m is None or (m>>60,m&E.MEM-1)==(o[2],o[3]) for m,o in zip(mine,out)),(out[0][4] or '')[:90])
