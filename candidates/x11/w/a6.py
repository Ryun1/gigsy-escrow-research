from g import *
from a3 import S1,HASH,VAL
def EXP(w,num='tag'): return cd(num,cons(w,cons(VAL,TAIL)))
OUT=lambda *a:K(tl('txr'),S(eq(EXP(*a))))
BAD=eq('cr',HASH)
A1=L('win',U(L('cred _',ite(BAD,OUT('win',K('more','error','tag')))),'win'))
A2=U(L('cred _',ite(BAD,OUT(hd('fs'),K('more','error','tag')))))
A3=K('more','error',U(L('cred _',ite(BAD,OUT(hd('fs'))))))
A4=L('win',K('more','error',U(L('cred _',ite(BAD,OUT('win'))),'win')))
def mk(AW,pre=1):
    RE=U(U(U(L('time _ _ _',K(lte(ui('time'),ui(hd('ds'))),'tag')))),'range')
    B=lambda M:K(um(M),L('_ more',K(uc('red'),L('tag fs',K('fs',AW,RE)))))
    BODY=K(dr('6','txr'),L('range r',B(K('r',S(eq('cr'))))))
    T=U(L('ref outs',K(eq('own','ref'),'false',BODY)))
    M=U(U(L('ins txr rest',K('rest',L('red pl',K('pl',U(L('own x',K('x',U(U(L('cr ds _ _ _',A(L('_','unit'),S(T,'ins'))))))))))))))
    return A(L('U S',M),Udef,S1)
if __name__=='__main__':
    price(f1=mk(A1),f2=mk(A2),f3=mk(A3),f4=mk(A4)); fast('f1','f2','f3','f4')
