from g import *
W=U(L('cred',ite(eq('cr',hd(K(uc('cred'),'#dropList'))))),'win')
EXP=cd('tag',cons('win',cons(U(L('a','#headList'),hd('outs')),cons(cd('tag','ex'),'ct'))))
AW=L('win ex',K(tl('txr'),S(eq(EXP),L('_',W))))
RE=U(L('time _ _',K(lt(ui(hd('ds')),ui('time')),'error','tag')),'bound')
BODY=K(dr('6','txr'),U(U(L('bound ct _ r',K(um(K('r',S(eq('cr'),'#headList'))),L('_',K(uc('red'),L('tag fs',K('fs',AW,RE)))))))))
T=U(L('ref outs',K(eq('own','ref'),'false',BODY)))
M=U(U(L('ins txr rest',K('rest',L('red pl',K('pl',U(L('own x',K('x',U(U(L('cr ds _ _ _',S(T,'unit','ins')))))))))))),'ctx')
P=lambda M:L('ctx',A(L('U S',M),Udef,Sdef))
if __name__=='__main__':
    price(x2=P(M)); fast('x2')
