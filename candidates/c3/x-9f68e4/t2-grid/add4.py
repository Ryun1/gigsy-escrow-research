import gen; from gen import *
L.clear()
# N h _ m = open the outer list m, begin the inner walk h on its first element. It is the start, and it is the inner end: a miss at the end leaves h, the element and m on the stack.
def NN(inner,outer,a,b): return f'[(\\ N [(\\ g [{WR} [g [g {outer}]]]) [N (\\ {a} n h {b} (case EQ [(case n h N) h {b}] (\\ m m))) unit]]) (\\ h _ m (case m [(case {inner} h) h]))]'
L['UNSAFE-N-sig']=CT(NN(K,S,'x','y'))
L['N-key']=CT(NN(S,K,'y','x'))
L['UNSAFE-N-sig-l']=CT(f'[(\\ l {NN("l",S,"x","y")}) {K}]')
L['N-key-l']=CT(f'[(\\ l {NN("l",K,"y","x")}) {S}]')
L['N-key-s']=CT(CELL(NN('[#unListData s]',K,'y','x')))
if __name__=='__main__':
    for n,p in L.items(): (W/f'{n}.src').write_text(p.replace('EQ',B)+'\n')
