from g import *
HASH=hd(K(uc('cred'),'#dropList'))
VAL=U(L('a','#headList'),hd('outs'))
def EXP(win): return cd('tag',cons(win,cons(VAL,cons(cd('tag','ex'),'ct'))))
AW1=U(L('cred _ ex',K(tl('txr'),S(eq(EXP(hd('fs'))),K(eq('cr',HASH),L('_ m','m'))))))
AW2=L('win ex',K(tl('txr'),S(eq(EXP('win')),L('_',U(L('cred',ite(eq('cr',HASH))),'win')))))
AW3=U(L('cred _ ex',K(tl('txr'),S(eq(EXP(hd('fs'))),ite(eq('cr',HASH))))))
RE=U(L('time _ _',K(lte(ui('time'),ui(hd('ds'))),'tag')),'bound')
def prog(AW,RE=RE):
    BODY=K(dr('6','txr'),U(U(L('bound ct _ r',K(um(K('r',S(eq('cr'),'#headList'))),L('_',K(uc('red'),L('tag fs',K('fs',AW,RE)))))))))
    T=U(L('ref outs',K(eq('own','ref'),'false',BODY)))
    M=U(U(L('ins txr rest',K('rest',L('red pl',K('pl',U(L('own x',K('x',U(U(L('cr ds _ _ _',S(T,'unit','ins')))))))))))),'ctx')
    return L('ctx',A(L('U S',M),Udef,Sdef))
if __name__=='__main__':
    price(b1=prog(AW1),b2=prog(AW2),b3=prog(AW3)); fast('b1','b2','b3')
