from g import *; import itertools,re
from a3 import S1,HASH
from pad import pad
def build(tail,fetch,aw,bad,val,pre,drp,junk):
    T1=U(L('ref outs',K(eq('own','ref'),'false','(constr 1 outs)')))
    out=S(T1,'ins') if fetch=='c' else hd('outs')
    BADE=eq('cr',HASH)
    num='tag'
    if tail=='Y' and pre!='mfirst': num=K('more','error','tag')
    if bad=='num': num=num.replace(' tag)',' '+K(BADE,'tag')+')') if '(' in num else K(BADE,'tag')
    nd=lambda: cons(cd('tag','ex'),'ct') if tail=='X' else TAIL
    w={1:hd('fs'),2:'win'}[aw]
    if val=='u': V=U(L('a','#headList'),out); E=cd(num,cons(w,cons(V,nd())))
    else: E=cd(num,U(L('a vr',cons(w,cons(hd('vr'),nd()))),out)) if val=='l' else None
    if val=='l' : # junk-free: U k out gives a vr only
        pass
    O=K(tl('txr'),S(eq(E)))
    G=ite(BADE,O) if bad=='ite' else A(L('_','#nullList'),O)   # nullList reads the list left on the spine as true or false
    exl=' ex' if tail=='X' else ''
    AW=U(L('cred _'+exl,G)) if aw==1 else (L('win'+exl,U(L('cred _',G),'win')))
    if tail=='Y' and pre=='mfirst': AW=K('more','error',AW)
    CMP=K(lte(ui('time'),ui(hd('ds'))),'tag')
    SP=lambda a,r:K(uc('red'),L('tag fs',K('fs',a,r)))
    if tail=='X':
        J=K(dr('6','txr'),U(U(L('bound ct _ r',K(um(K('r',S(eq('cr')))),L('_',SP(AW,U(L('time _ _',CMP),'bound'))))))))
    elif drp==6:
        J=K(dr('6','txr'),L('range r',K(um(K('r',S(eq('cr')))),L('_ more',SP(AW,U(U(U(L('time _ _ _',CMP))),'range'))))))
    else:
        J=K(um(K(dr('7','txr'),S(eq('cr')))),L('_ more',SP(AW,K(dr('6','txr'),U(U(U(L('time _ _ _ _',CMP))))))))
    if fetch=='c': fin=K(J,'error','unit')
    else: fin=A(L('_','unit'),S(U(L('ref outs',K(eq('own','ref'),'false',J))),'ins'))
    if junk==0: M=K('x',U(U(L('cr ds _ _ _',fin))))
    else: M=U(U(L('cr ds _ _',fin)),hd('x'))
    return A(L('U S',U(U(L('ins txr rest',K('rest',L('red pl',K('pl',U(L('own x',M)))))))) ),Udef,S1)
V={}
for c in itertools.product('XY','cn',(1,2),('ite','num'),'ul',('','mfirst'),(6,7),(0,1)):
    if c[0]=='X' and (c[5] or c[6]==7): continue
    V['v'+''.join(map(str,c))]=build(*c)
if __name__=='__main__':
    fs=[]
    for n,s in V.items(): f=D/'v'/f'{n}.src'; f.write_text(s+'\n'); fs.append(str(f))
    o=subprocess.run(['nice','-n','15',str(R/'.venv/bin/python'),str(R/'lab/r2/price.py'),'round2',*fs],capture_output=True,text=True,cwd=R)
    r=[]
    for l in o.stdout.split('\n')[1:]:
        m=re.match(r'(\S+)\.src: award (\d+).*?(\d+) bytes \((\d+) bits, (\d+) spare.*?([\d.]+) steps',l)
        if m: r.append((int(m[2]),m[1],m[3],m[4],m[5],m[6]))
    print(len(V),len(r),o.stderr[-300:]); r.sort(); [print(*x) for x in r[:24]]
