import os
os.makedirs('jobs',exist_ok=True)
def key(h,st='C1'): return f"C0(C0(B{h}) {st})"
def scr(h,st='C1'): return f"C0(C1(B{h}) {st})"
def val(n,tok=''): return f"M(B M(B I{n}) {tok})"
TOK="B33 M(B44 I1)"
def out(a,v,d='C0'): return f"C0({a} {v} {d} C1)"
def ref(h,i): return f"C0(B{h} I{i})"
def inp(r,o): return f"C0({r} {o})"
def job(n,vars,goal,extra=''):
    m=len(goal)
    with open(f'jobs/{n}','w') as f:
        for k,v in vars.items(): f.write(f"var {k} "+(" | ".join(v) if isinstance(v,list) else v)+"\n")
        if extra: f.write(extra+"\n")
        f.write("goal "+" | ".join(goal)+"\n")
ST="C0(C0(C0(B77)))"
os_=[out(key('22'),val(5)),out(scr('5c'),val(9,TOK),'C2(I1)'),out(key('33',ST),val(700000)),out(key('22'),val(9,TOK))]
F={'f0':'#f0','f1':'#f1'}
job('lov',{'o':os_,**F,'ada':'#lookupCoin(b b)'},['i5','i9','i700000','i9'])
job('lov_noada',{'o':os_,**F},['i5','i9','i700000','i9'])
# own-lock: h skipped input, z the output found; allowed -> z, same credential -> fail
hs=[inp(ref('aa',1),out(key('22'),val(5))),inp(ref('ab',1),out(scr('5c',ST),val(5))),inp(ref('aa',0),out(scr('5c'),val(6))),inp(ref('ab',0),out(scr('5d'),val(5),'C2(I1)')),inp(ref('ac',1),out(scr('66'),val(8)))]
zs=[out(scr('5c'),val(5)),out(scr('5c'),val(5)),out(scr('5c',ST),val(7,TOK)),out(scr('5c'),val(5)),out(scr('5c'),val(8))]
job('own',{'h':hs,'z':zs,**F},[zs[0],'F','F',zs[3],zs[4]])
job('own_eq',{'h':hs,'z':zs,**F},['false','true','true','false','false'],'split')
# output predicate
W=key('33'); 
o2=[out(W,val(5)),out(W,val(9,TOK)),out(W,val(3)),out(key('22'),val(4)),out(W,val(5),'C2(I1)')]
dat='C0(B22 I1000)'
job('outp',{'o':o2,**F,'ada':'#lookupCoin(b b)','funded':'#lessThanEqualsInteger(i5)','datum':dat},[W,W,dat,dat,W])
job('outp_any',{'o':o2,**F,'ada':'#lookupCoin(b b)','funded':'#lessThanEqualsInteger(i5)','datum':dat},[W,W,'!'+W,'!'+W,W])
job('outp_lov',{'o':o2,**F,'ada':'#lookupCoin(b b)','funded':'#lessThanEqualsInteger(i5)','datum':dat,'n':['i5','i9','i3','i4','i5']},[W,W,dat,dat,W])
# refund time: range, datum
def rng(b): return f"C0(C0({b} C1) C0(C2 C1))"
rs=[rng('C1(I999)'),rng('C1(I1000)'),rng('C1(I1001)'),rng('C1(I5000)'),rng('C0'),rng('C1(I5)')]
ds=[dat,dat,dat,dat,dat,'C0(B44 I4)']
job('time',{'range':rs,'datum':ds,**F},['true','true','false','false','F','false'])
job('time_split',{'range':rs,'datum':ds,**F},['true','true','false','false','*','false'],'split')
job('time_l',{'range':rs,**F},['i999','i1000','i1001','i5000','F','i5'])
job('time_n',{'t':['i999','i1000','i1001','i5000','i5'],'d':['i1000']*4+['i4']},['true','true','false','false','false'])
# opening
pur='C1(C0(Baa I1) C0(C0(B22 I1000)))'
tx='C0(L(I1) L I3)'
cs=[(tx,'C0(C0(B33))',pur),('C0(L(I2) L I4)','C1','C1(C0(Bab I0) C0(C0(B23 I1001)))')]
cx=[f"C0({a} {b} {c})" for a,b,c in cs]
job('open1',{'ctx':cx,'need':'#need'},[f'#need({a} {c})' for a,b,c in cs])
job('open',{'ctx':cx,'need':'#need'},[f'#need({a} {b} {c})' for a,b,c in cs])
job('open_f0f1',{'ctx':cx,'need':'#need',**F},[f'#need({a} {b} {c})' for a,b,c in cs])
job('open_l',{'ctx':cx},[f'l({a} {b} {c})' for a,b,c in cs])
# glue of the find step. e = key matched, bad z = same credential
hh=[inp(ref('aa',1),os_[0]),inp(ref('ab',1),os_[1]),inp(ref('aa',0),os_[2])]
def step(n,cT,cF,ks,extra=''):
    V={k:[] for k in 'e c t s h v bad'.split()}; G=[]
    for isT,eq,nil,bad in ks:
        i=len(G)%3; h=hh[i]; t=[hh[(i+1)%3],hh[(i+2)%3],hh[i]][:3 if i in (2,7) else 2]; z=out(key('9%d'%len(G)),val(5)); v=f"C0(C0(B4{len(G)}))"
        V['e'].append('true' if eq else 'false'); V['c'].append(cT if isT else cF); V['h'].append(h); V['v'].append(v)
        V['t'].append('l' if nil else 'l('+' '.join(t)+')'); V['s'].append('#rec(F l(I99))' if nil else f"#rec({z} l({' '.join(t)}))")
        V['bad'].append(f"#tab({z} {'F' if isT else 'true' if bad else 'false'})")
        o=hh[i][len('C0('+(ref('aa',1) if i==0 else ref('ab',1) if i==1 else ref('aa',0)))+1:-1]
        G.append((v if isT else o) if eq else ('F' if nil or bad else z))
    job(n,{**V,'f1':'#f1'},G,extra)
ks=[(1,1,0,0),(1,1,1,0),(1,0,0,0),(1,0,1,0),(0,1,0,0),(0,1,1,0),(0,0,0,0),(0,0,0,1),(0,0,1,0)]
step('step','true','false',ks); step('step_l','l','l(I1)',ks); step('step_01','1','0',ks)
# without the nil test (t cases given)
# dispatch: tag, tx fields, late test on datum, search, purpose
def disp(n,own=False):
    R=[out(W,1),'F'];V={k:[] for k in 'tag tf fields T S purpose datum'.split()};G=[]
    outs='L(I7 I8)'
    for i,(tag,late,r) in enumerate([(0,'false',W),(0,'F',W),(0,'true','F'),(1,'false',W),(1,'true',W),(1,'F',W)]):
        o=f'L(I7 I{i})'; w=key('6%d'%i); d=f'C0(B22 I{1000+i})'; res='F' if r=='F' else w
        V['tag'].append(f'i{tag}'); V['tf'].append(f'l(L(I1) L(I2) {o} I3 M M)'); V['fields'].append(f'l({w})' if tag==0 else 'l')
        V['T'].append(f'#tab({d} {late})'); V['datum'].append(d); V['S'].append(f'#srch({w} {o} {res})'); p=f'C1(C0(Baa I{i}) C0({d}))'; V['purpose'].append(p)
        G.append(res if tag==0 else p if late=='false' else 'F')
    job(n,V,G)
disp('disp')
# final: result r, datum, signers list, sg = find id
rs2=[W,key('22'),scr('22'),pur,W,pur]
def fin(n):
    r=[W,key('22'),key('34'),pur,W,pur]; ok=[1,1,1,1,0,0]; d='C0(B22 I1000)'
    job(n,{'r':r,'datum':[d]*6,'sigs':[f'l(L(I{i}) M I2)' for i in range(6)],'fid':[f'#srch(B22 L(I{i}) {"unit" if ok[i] else "F"})' for i in range(6)],'f0':'#f0'},['*','F','*','*','F','F'])
fin('final')
job('time_neg',{'range':rs,'datum':ds,**F},['false','false','true','true','F','true'])
job('time_nf',{'range':rs,'datum':ds,**F},['F','F','*','*','F','*'])
# lovelace: cut a lock value to its ADA; joint test ADA(ov) >= ADA(lv)
T1="B33 M(B44 I1)"; T2="B33 M(B44 I3 B45 I2) B34 M(B I9)"; T3="B32 M(B46 I50)"
lv=[val(5),val(7,T1),val(100,T2),val(3,T3)]
job('cut',{'lv':lv},['v(B B i5)','v(B B i7)','v(B B i100)','v(B B i3)'])
job('cut_f',{'h':[out(key('5c'),x,dat) for x in lv],**F},['v(B B i5)','v(B B i7)','v(B B i100)','v(B B i3)'])
job('amount',{'lv':lv},['i5','i7','i100','i3'])
J=[(val(5),val(5)),(val(7,T1),val(7)),(val(7,T1),val(6,T2)),(val(5),val(100,T2)),(val(100,T2),val(5,T2)),(val(6,T2),val(6,T1)),(val(7),val(6,T1)),(val(5,T1),val(9,T3)),(val(5),val(4))]
ok=lambda a,b:int(a.split()[2][1:].rstrip(')'))<=int(b.split()[2][1:].rstrip(')'))
G=['true' if ok(a,b) else 'false' for a,b in J]; print(G)
job('joint',{'lv':[a for a,b in J],'ov':[b for a,b in J]},G)
job('joint_split',{'lv':[a for a,b in J],'ov':[b for a,b in J]},G,'split')
# exact self-award: credential c (or address a) against the poster's key; true/false must be told apart
K='B22'; D='C0(B22 I1000)'
cr=['C0(B22)','C1(B22)','C0(B33)','C1(B5c)','C0(B22)','C1(B44)']; ks_=['B22']*4+['B44','B44']; ds_=[f'C0({k} I{1000+i})' for i,k in enumerate(ks_)]
G=['true','false','false','false','false','false']; G2=['F' if g=='true' else '*' for g in G]
sc={'key':ks_,'nil':'l','zero':'i0','datum':ds_,'dl':[f'l({k} I{1000+i})' for i,k in enumerate(ks_)],**F}
for tail,g,x in (('eq',G,'split'),('fail',G2,'')):
    job('cred_'+tail,{'cred':cr,**sc},g,x)
    job('addr_'+tail,{'a':[f'C0({c} {"C1" if i%2 else ST})' for i,c in enumerate(cr)],**sc},g,x)
# sig: the signer search returns the key itself, used once
# opening: cheapest binder chain for everything the body needs (use COUNT VALUE)
def opening(n,exact,uses):
    C=[]
    for i,(tag) in enumerate((0,0)):
        d=f'C0(B2{i} I100{i})'; p=f'C1(C0(Baa I{i}) C0({d}))'; w=key('3%d'%i); rg=rng(f'C1(I99{i})')
        f=[f'L(I1{i})',f'L(I2{i})',f'L(I3{i})',f'I4{i}','M',f'L(I5{i})',f'M(I6 I6{i})',rg,f'L(B2{i} B7{i})','M(I9 I9)',f'M(I10 I1{i})',f'B1{i}','M','L','C1','C1']
        C.append(dict(ctx=f"C0(C0({' '.join(f)}) C0({w}) {p})",f0='#f0',f1='#f1',nil='l',zero='i0',tag=f'i{tag}',fields=f'l({w})',ins=f"l({' '.join(f)})",t2=f"l({' '.join(f[2:])})",rgd=rg,red=f'C0({w})',sig=f"l({' '.join(f[8:])})",pur=p,ref=f'C0(Baa I{i})',datum=d))
    with open(f'jobs/{n}','w') as f:
        for k in ('ctx','f0','f1'): f.write(f"var {k} {' | '.join(c[k] for c in C)}\n")
        for w,k in uses: f.write(f"use {w} {' | '.join(c[k] for c in C)}\n")
opening('path',0,[(1,'tag'),(1,'fields'),(1,'ins'),(1,'t2'),(1,'rgd'),(1,'sig'),(1,'pur'),(1,'ref'),(4,'datum')])
opening('path_exact',1,[(1,'tag'),(1,'fields'),(1,'ins'),(1,'t2'),(1,'rgd'),(1,'sig'),(1,'pur'),(1,'ref'),(2,'datum'),(1,'zero'),(1,'nil')])
# small fixed pieces, for certification
A=['L(I1)','L(I2)','L(I3)','I4','M','L(I5)','M(I6 I6)','L(I7)','L(B22 B7)','M(I9 I9)','M(I10 I1)','B1f','M','L','C1','C1']
IN=[f"l({' '.join(A)})",f"l({' '.join(reversed(A))})"]
job('drop7',{'ins':IN},[f"l({' '.join(A[7:])})",f"l({' '.join(A[::-1][7:])})"])
job('drop2',{'ins':IN},[f"l({' '.join(A[2:])})",f"l({' '.join(A[::-1][2:])})"])
P2=['C1(C0(Baa I1) C0(C0(B22 I1000)))','C1(C0(Bab I0) C0(C0(B23 I1001)))']
job('datum',{'p':P2,**F},['C0(B22 I1000)','C0(B23 I1001)'])
job('keytest',{'k':['#f0','#f0','#f1'],'h':[hs[0],hs[1],hs[2]],'v':[ref('aa',1),ref('aa',7),'I6'],**F},['true','false','false'])
job('selfeq',{'r':[W,key('22'),scr('44'),W],'datum':['C0(B22 I1000)','C0(B22 I1000)','C0(B44 I7)','C0(B66 I7)'],**F},['false','true','true','false'],'split')
def sub(n,src,keep,rows):
    L=[l.rstrip('\n') for l in open('jobs/'+src)]
    with open('jobs/'+n,'w') as f:
        for l in L:
            h,r=l.split(' ',1)
            if h=='var':
                k,r=r.split(' ',1)
                if k not in keep: continue
                p=r.split(' | '); f.write(f"var {k} "+(r if len(p)==1 else ' | '.join(p[i] for i in rows))+"\n")
            else: p=r.split(' | '); f.write('goal '+' | '.join(p[i] for i in rows)+"\n")
sub('mism','step',('c','t','s','bad'),(2,6,7,8)); sub('match','step',('c','h','v','f1'),(0,1,4,5))
# two jobs in one equality. accept 1/0 per example
def joint(n,drop=(),hashonly=False,rows=None,pre=True):
    ex=[] # tag, fields, sig?, paid?, late(T value: true = too early), key, winner, accept
    pk=lambda h:key(h); 
    ex+=[(0,[key('33')],1,1,'F','22',1),(0,[scr('22') if not hashonly else scr('44')],1,1,'true','22',1),(1,[],1,1,'false','22',1),(1,[],1,1,'false','44',1),(0,[key('55',ST)],1,1,'false','44',1)]
    ex+=[(0,[key('22')],1,1,'false','22',0),(0,[key('44',ST)],1,1,'true','44',0),(0,[key('33')],0,1,'false','22',0),(1,[],0,1,'false','22',0),(0,[key('33')],1,0,'false','22',0),(1,[],1,1,'true','22',0),(0,[],1,1,'false','22',0),(1,[key('33')],1,1,'false','22',0)]
    if rows: ex=[ex[i] for i in rows]
    V={k:[] for k in 'tag fields outs T S purpose datum red nil zero sigs fid'.split()}
    for i,(t,fl,sg,pd,late,kk,a) in enumerate(ex):
        d=f'C0(B{kk} I{1000+i})'; o=f'L(I7 I{i})'; si=f'L(B{kk} B0{i%10} I{i})'; w=fl[0] if fl else 'I0'
        V['tag'].append(f'i{t}'); V['fields'].append(f"l({' '.join(fl)})" if fl else 'l'); V['outs'].append(f'l({o} I3 I{i})'); V['T'].append(f'#tab({d} {late})')
        V['S'].append(f"#srch({w} {o} {w if pd else 'F'})"); V['purpose'].append(f'C1(C0(Baa I{i}) C0({d}))'); V['datum'].append(d); V['red'].append(f"C{t}({' '.join(fl)})" if fl else f'C{t}')
        V['nil'].append('l'); V['zero'].append('i0'); V['sigs'].append(f'l({si} M I{i})'); V['fid'].append(f"#srch(B{kk} {si} {'B'+kk if sg else 'F'})")
    V['f0']='#f0'; V['fidk']=[x[:-1]+f" B{ex[i][5]} l)" for i,x in enumerate(V['fid'])]
    if 'fid' not in drop and pre: V.pop('fid')
    if not pre: V.pop('fidk')
    with open(f'jobs/{n}','w') as f:
        for k,v in V.items():
            if k in drop: continue
            f.write(f"var {k} "+(v if isinstance(v,str) else ' | '.join(v))+"\n")
        f.write('without unMapData unBData unIData unValueData lessThanEqualsInteger lessThanInteger lookupCoin subtractInteger valueContains mapData mkNilPairData mkPairData unionValue insertCoin scaleValue valueData iData bData equalsByteString\n')
        f.write('accept '+' '.join(str(e[-1]) for e in ex)+"\n")
joint('two_all')
AW=[0,1,4,5,6,7,9]
joint('two_award',drop=('tag','T','purpose','red'),rows=AW)      # payout + signer + exact self-award
joint('two_refund',drop=('S','outs','red','nil','zero'),rows=[2,3,8,10]) # signer + time

opening('path_z',1,[(1,'tag'),(1,'fields'),(1,'ins'),(1,'t2'),(1,'rgd'),(1,'sig'),(1,'pur'),(1,'ref'),(2,'datum'),(1,'zero'),(1,'nil'),(1,'red')])
