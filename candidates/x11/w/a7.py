from g import *
from a3 import S1,HASH
# input search hands its find to headList through a constr: S T ins IS the lock's output
T=U(L('ref outs',K(eq('own','ref'),'false','(constr 1 outs)')))
VAL=U(L('a','#headList'),S(T,'ins'))
BAD=eq('cr',HASH)
def wrap(J): return A(L('U S',U(U(L('ins txr rest',K('rest',L('red pl',K('pl',U(L('own x',K('x',U(U(L('cr ds _ _ _',K(J,'error','unit')))))))))))))),Udef,S1)
SP=lambda a,r:K(uc('red'),L('tag fs',K('fs',a,r)))
CMP=K(lte(ui('time'),ui(hd('ds'))),'tag')
def X(form):
    E=lambda w:K(tl('txr'),S(eq(cd('tag',cons(w,cons(VAL,cons(cd('tag','ex'),'ct')))))))
    AW=U(L('cred _ ex',ite(BAD,E(hd('fs'))))) if form==1 else L('win ex',U(L('cred _',ite(BAD,E('win'))),'win'))
    return wrap(K(dr('6','txr'),U(U(L('bound ct _ r',K(um(K('r',S(eq('cr')))),L('_',SP(AW,U(L('time _ _',CMP),'bound')))))))))
def Y(form):
    E=lambda w,n='tag':K(tl('txr'),S(eq(cd(n,cons(w,cons(VAL,TAIL))))))
    AW={1:U(L('cred _',ite(BAD,E(hd('fs'),K('more','error','tag'))))),2:K('more','error',U(L('cred _',ite(BAD,E(hd('fs')))))),3:L('win',U(L('cred _',ite(BAD,E('win',K('more','error','tag')))),'win'))}[form]
    return wrap(K(dr('6','txr'),L('range r',K(um(K('r',S(eq('cr')))),L('_ more',SP(AW,U(U(U(L('time _ _ _',CMP))),'range')))))))
if __name__=='__main__':
    d=dict(h1=X(1),h2=X(2),h3=Y(1),h4=Y(2),h5=Y(3)); price(**d); fast(*d)
