from g import *
from a3 import S1,HASH,VAL
EXP=cd('tag',cons('win',cons(VAL,TAIL)))
def mk(EQ):
    OUT=K(tl('txr'),S(EQ))
    W=U(L('cred _',ite(eq('cr',HASH),OUT)),'win')
    AW=L('win ex',K('ex','error',W))
    RE=K(dr('6','txr'),U(U(U(L('time _ _ _ _ _',K(lte(ui('time'),ui(hd('ds'))),'tag'))))))
    BODY=K(um(K(dr('7','txr'),S(eq('cr')))),L('_',K(uc('red'),L('tag fs',K('fs',AW,RE)))))
    T=U(L('ref outs',K(eq('own','ref'),'false',BODY)))
    M=U(U(L('ins txr rest',K('rest',L('red pl',K('pl',U(L('own x',K('x',U(U(L('cr ds _ _ _',A(L('_','unit'),S(T,'ins'))))))))))))))
    return A(L('U S',M),Udef,S1)
if __name__=='__main__':
    price(e1=mk(eq(EXP)),e2=mk(L('o',eq('o',EXP)))); fast('e1')
