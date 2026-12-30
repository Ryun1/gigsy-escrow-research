from g import *
S1=L('test raw',K(A('#unListData','raw'),A(L('q',A('q','q')),L('s h t',K(A('test','h'),K('t',A('s','s')),'#headList')))))
HASH=hd(K(uc('cred'),'#dropList'))
VAL=U(L('a','#headList'),hd('outs'))
def EXP(win): return cd('tag',cons(win,cons(VAL,cons(cd('tag','ex'),'ct'))))
OUT=lambda w:K(tl('txr'),S(eq(EXP(w))))
AW1=U(L('cred _ ex',ite(eq('cr',HASH),OUT(hd('fs')))))
AW2=L('win ex',U(L('cred _',ite(eq('cr',HASH),OUT('win'))),'win'))
RE=U(L('time _ _',K(lte(ui('time'),ui(hd('ds'))),'tag')),'bound')
def prog(AW,RE=RE):
    BODY=K(dr('6','txr'),U(U(L('bound ct _ r',K(um(K('r',S(eq('cr')))),L('_',K(uc('red'),L('tag fs',K('fs',AW,RE)))))))))
    T=U(L('ref outs',K(eq('own','ref'),'false',BODY)))
    M=U(U(L('ins txr rest',K('rest',L('red pl',K('pl',U(L('own x',K('x',U(U(L('cr ds _ _ _',A(L('_','unit'),S(T,'ins'))))))))))))))
    return A(L('U S',M),Udef,S1)
if __name__=='__main__':
    price(c1=prog(AW1),c2=prog(AW2)); fast('c1','c2')
