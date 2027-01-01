"""gen3.py: third lot: one start only, the second hit ends in unit or in a function still waiting for the closure"""
from gen import *
P={}
B=lambda hit:st(f'(\\ s x n y (case {T} [(case n [s s] {END}) y] {hit}))')
P['v-one']=v(B('(\\ m t (case m t unit))'),f'[{W} [(case {S} t) t t]]')
P['UNSAFE-v-one-last']=v(B('(\\ m t (case m t))'),f'[{W} [(case {S} t) t t]]')
P['r-one']=r4(f'(\\ h x n y (case {T} [(case n [h h] (\\ _ m (case m (case l [h h])))) y] (\\ m g (case m g))))',f'[{W} [(case {S} g) g]]')
P['UNSAFE-tom-one']=top(let('p',f'(\\ h (case {K} [h h]))',let('g',f'[p (\\ h x n y (case {T} [(case n [h h] (\\ _ m (case m [p h]))) y] (\\ m g (case m g))))]',f'[{W} [(case {S} g) g]]')))
if __name__=='__main__':
    for n,s in P.items(): (H/f'{n}.src').write_text(s+'\n')
