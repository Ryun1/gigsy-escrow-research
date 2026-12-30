from hand import *
b=open('b1.src').read()
sc('b1',b,False)
m="(case c (case [#equalsData [f0 [f0 [f1 h]]] [f0 [f0 z]]] z) z)"
x=r(b,m,"(case (case c [#equalsData [f0 [f0 [f1 h]]] [f0 [f0 z]]] false) z)"); sc('h-eqfalse',x)
x=r(b,"datum [f0 o]","o [f0 o]"); sc('h-o',x)
# order of lets
import itertools
