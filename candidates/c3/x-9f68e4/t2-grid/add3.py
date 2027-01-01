import gen; from gen import *
L.clear()
# p = the walk over the inner list from its beginning; used at the start and at the inner end (honest misses)
F=lambda inner,outer,v:CT(f'[(\\ p [(\\ g [{WR} (case (case {outer} g) g)]) [p {v}]]) (\\ h (case {inner} [h h]))]')
VX='(\\ h x n y (case EQ [(case n [h h] (\\ _ m (case m [p h]))) y] (\\ m m)))'
VY='(\\ h y n x (case EQ [(case n [h h] (\\ _ m (case m [p h]))) x] (\\ m m)))'
L['UNSAFE-p-sig']=F(K,S,VX)      # signers outside: the keys are dug out for every signer
L['p-key']=F(S,K,VY)             # keys outside: the signers are dug out for every key
if __name__=="__main__":
  for n,p in L.items(): (W/f'{n}.src').write_text(p.replace('EQ',B)+'\n')
