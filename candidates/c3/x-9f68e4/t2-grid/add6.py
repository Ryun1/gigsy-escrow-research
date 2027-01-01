import gen; from gen import *
L.clear()
# c: the hit and the end of the keys are one value c = (\ _ [(case m z) z]). The end eats the walk h that every miss hands on, a hit eats a waiting unit; the second hit has nothing to eat and is a value, which the wrapper takes.
L['c1']=CT(f'[(\\ g [{WR} [(case {S} g) g unit]]) [(\\ k y m z [(\\ c [(\\ h [(case k h) h]) (\\ x n h (case EQ [(case n h c) h] c))]) (\\ _ [(case m z) z])]) {K}]]')
# b: r1 with the outer step b named; a hit is (\ m _ [b m]), the end is (\ _ b)
L['b1']=CT(f'[(\\ b [(\\ g [{WR} [b {S} g g]]) [(\\ h (case {K} [h h])) (\\ h x n y (case EQ [(case n [h h] (\\ _ b)) y] (\\ m _ [b m])))]]) (\\ m z [(case m z) z])]')
if __name__=='__main__':
    for n,p in L.items(): (W/f'{n}.src').write_text(p.replace('EQ',B)+'\n')
