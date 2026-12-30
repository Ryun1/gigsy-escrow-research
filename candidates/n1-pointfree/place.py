"""Places the helper lets at every legal scope of the exact form (tag case), to fill the padding of the two $."""
import sys, itertools
sys.path.insert(0,'lab'); sys.path.insert(0,'candidates/n1-pointfree'); import uplc, cost, gen
base=dict(comp=(),hd=0,ada=1,id=0,nm=0,dat='datum',own=0,late=0,exact=2)
SC=['(\\ ctx ','(case (case [#unConstrData ctx] #dropList) (\\ tx rem ','(case rem (\\ red more ','(case more (\\ purpose nil ',
    '(case [#unConstrData red] (\\ tag fields ','(case [#unConstrData tx] (\\ zero ins ','(case [#dropList 7 ins] (\\ range signers ']
def parts(o):
    x=uplc.read(uplc.tokens(gen.build(o)))
    def sh(x): return x if isinstance(x,str) else ('['+' '.join(map(sh,x[1:]))+']' if x and x[0]=='APP' else '('+' '.join(map(sh,x))+')')
    l=x[2]; outer=[(l[1][i],sh(l[1][i+1])) for i in range(0,len(l[1]),2)]
    y=l[2]
    for _ in range(6): y=y[2][-1]
    return outer,[(y[1][i],sh(y[1][i+1])) for i in range(0,len(y[1]),2)],sh(y[2])
def compose(where,defs,inner,fin):
    s=''; n=1
    for i,h in enumerate(SC):
        s+=h; n+=2 if i else 0
        for d in where:
            if d[1]==i: s+=f"(let ({d[0]} {defs[d[0]]}) "; n+=1
    s+=f"(let ({' '.join(a+' '+b for a,b in inner)}) (case {fin[len('(case '):-len(' unit)')]} unit)"
    return s+')'*(s.count('(')+0-s.count(')'))
best={}
for exact,nm,hd,ada in itertools.product((1,2),(0,1,2),(0,1),(0,1)):
    o=dict(base,exact=exact,nm=nm,hd=hd,ada=ada); outer,inner,fin=parts(o); defs=dict(outer); names=[a for a,_ in outer]; top=None
    dep={'f0':['hd'],'f1':['hd'],'ada':['f1'] if ada else [],'find':['f0','f1']}
    for order in itertools.permutations(names):
        if any(order.index(d)>order.index(n) for n in names for d in dep.get(n,[]) if d in names): continue
        for lv in itertools.combinations_with_replacement(range(7),len(names)):
            for inn in ([inner] if exact else [inner]):
                s=compose(list(zip(order,lv)),defs,inn,fin); t=uplc.parse(s); b=uplc.bits(t)
                if top is None or b<top[0]: top=(b,s)
    r=cost.score(uplc.parse(top[1])); print(o['exact'],nm,hd,ada,r['award'],r['bytes'],r['bits'],round(r['steps'],1),flush=True)
    if exact not in best or r['award']<best[exact][0]: best[exact]=(r['award'],top[1]); open(f'candidates/n1-pointfree/place-exact{exact}.src','w').write(top[1]+'\n')
