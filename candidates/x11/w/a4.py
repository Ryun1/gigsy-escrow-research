from g import *
from a3 import S1,HASH,VAL
# more (pairs) sits in the datum slot, where any entry is a type error; ex is judged by the input search
def EXP(win,nd='tag'): return cd('tag',cons(win,cons(VAL,cons(cd(nd,'more'),'ct'))))
OUT=lambda w,nd='tag':K(tl('txr'),S(eq(EXP(w,nd))))
AW1=U(L('cred _',ite(eq('cr',HASH),OUT(hd('fs')))))
AW2=L('win',U(L('cred _',ite(eq('cr',HASH),OUT('win'))),'win'))
AW3=L('win',U(L('cred _',K(uc('cred'),L('c hs',ite(eq('cr',hd('hs')),OUT('win','c'))))),'win'))
RE=U(L('time _',K(lte(ui('time'),ui(hd('ds'))),'tag')),'bound')
def prog(AW,RE=RE):
    BODY=K(dr('6','txr'),U(U(L('bound ct _ r',K(um(K('r',S(eq('cr')))),L('_ more',K(uc('red'),L('tag fs',K('fs',AW,RE)))))))))
    T=U(L('ref outs',K(eq('own','ref'),'false',BODY)))
    M=U(U(L('ins txr rest',K('rest',L('red pl',K('pl',U(L('own x',K('x',U(U(L('cr ds _ _ _',A(L('_','unit'),S(T,'ins'))))))))))))))
    return A(L('U S',M),Udef,S1)
if __name__=='__main__':
    price(d1=prog(AW1),d2=prog(AW2),d3=prog(AW3)); fast('d1','d2','d3')
