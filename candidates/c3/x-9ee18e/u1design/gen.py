import re
S8='(case [#unConstrData tx] (\\ _ [#dropList 8]))'
OPT='(case [#unConstrData (case r (\\ _ #headList))] #dropList)'
K='[#unListData (case [#unConstrData o] (\\ _ #headList))]'
def prog(E,B,start='[(\\ E [E %B]) %E]',wrap='[(\\ _ unit) %X]',tail=''):
    x='(case '+S8+' (\\ s [(case '+OPT+' (\\ o '+start.replace('%B',B).replace('%E',E)+')) [#unListData s]'+tail+']))'
    return '(\\ c (case (case [#unConstrData c] #dropList) (\\ tx r '+wrap.replace('%X',x)+')))\n'
E0='(\\ h _ m (case m [(case '+K+' h) h]))'
F={}
g='[(case n h E) h]'
# n0: count by the spare tail, whole keys again after a hit
F['n0']=prog(E0,'(\\ x n h y (case [#equalsData x y] [(case n h E) h y] (\\ m t [E h t m])))')
# asc in the new frame: loses an adjacent signer whose key stands earlier
F['UNSAFE-asc']=prog(E0,'(\\ x n h y [(\\ g (case [#equalsData x y] [g y] (\\ m t (case m g)))) '+g+'])')
# chain: levels closed over the next one, built once per opening of the keys
F['n1c']=prog(E0,'(\\ x n h [(\\ g y (case [#equalsData x y] [g y] (\\ m t [g [#headList m] m]))) '+g+'])')
# choice first, next walk as its argument
F['n1t']=prog(E0,'(\\ x n h y [(case [#equalsData x y] (\\ g [g y]) (\\ g m t [g [#headList m] m])) '+g+'])')
# hit goes on with the same signer to the end of the keys (they differ), then the next signer
F['n2']=prog(E0,'(\\ x n h y [(case [#equalsData x y] (\\ g g) (\\ g y m t [g y m])) '+g+' y])')
# J: one knot only, start through the end of the keys (nil from the option, y a dummy)
J='(\\ j l (case l (\\ x n y [(\\ g (case [#equalsData x y] [g y] (\\ m t [g [#headList m] m]))) [j j n]]) (\\ _ m (case m [j j '+K+']))))'
F['j1']=('(\\ c (case (case [#unConstrData c] #dropList) (\\ tx r [(\\ _ unit) (case '+S8+' (\\ s [(case '+OPT+' (\\ o [(\\ j [j j]) '+J+'])) unit [#unListData s]]))])))\n')
# signers opened by the walk itself, stack holds the whole list
F['n3']=prog('(\\ h m [(case '+K+' h) h [#headList m] m])','(\\ x n h y (case [#equalsData x y] [(case n h (\\ h y m [E h [#tailList m]])) h y] (\\ m t [(case n h (\\ h y m [E h m])) h [#headList [#tailList m]] [#tailList m]])))').replace('(\\ o ','(\\ o _ ')
for k,v in F.items(): open(k+'.src','w').write(v)
# --- second round
G={}
Kr='[#unListData (case [#unConstrData [#headList (case [#unConstrData (case r (\\ _ #headList))] #dropList)]] (\\ _ #headList))]'
asc='(\\ x n h y [(\\ g (case [#equalsData x y] [g y] (\\ m t (case m g)))) '+g+'])'
def prog2(E,B): return '(\\ c (case (case [#unConstrData c] #dropList) (\\ tx r [(\\ _ unit) (case '+S8+' (\\ s (case [#unListData s] [(\\ E [E '+B+']) '+E+'])))])))\n'
G['UNSAFE-endless']=prog2('(\\ h y [(case '+Kr+' h) h y])',asc)
nb=open('n1.src').read()
G['n1b']=nb.replace('[#equalsData x y]','[#equalsByteString [#unBData x] [#unBData y]]')
# u3 with the opened walk made when E gets its dummy
E3='(\\ h [(\\ s _ m (case m s)) [(case '+K+' h) h]])'
u3=open('../own/u3.src').read(); G['u3e']=u3.replace(E0,E3); assert G['u3e']!=u3
# the counter is #headList itself, signers without a cell
G['n1h']='(\\ c (case (case [#unConstrData c] #dropList) (\\ tx r [(\\ _ unit) [(case '+OPT+' (\\ o [(\\ E [E (\\ x n h y [(\\ g (case [#equalsData x y] [g y] (\\ m t [g [t m] m]))) '+g+'])]) '+E0+'])) [#unListData [#headList '+S8+']] #headList]])))\n'
# second signer as the test after the hit, laid out once by the main line
G['n4']='(\\ c (case (case [#unConstrData c] #dropList) (\\ tx r [(\\ _ unit) [(\\ s (case [#tailList s] [(case '+OPT+' (\\ o [(\\ E [E (\\ x n h y [(\\ g (case [#equalsData x y] [g y] (\\ m t [g t m]))) '+g+'])]) '+E0+'])) s])) [#unListData [#headList '+S8+']]]])))\n'
for k,v in G.items(): open(k+'.src','w').write(v)
# --- third round (after the coordinator's second message)
H={}
S='[#unListData [#headList '+S8+']]'
# m1: any signer is a right guess: the second one waits below the list, the hit takes three things
H['m1']='(\\ c (case (case [#unConstrData c] #dropList) (\\ tx r [(\\ _ unit) [(\\ s (case [#tailList s] [(case '+OPT+' (\\ o [(\\ E (E1)) '+E0+'])) s])) '+S+']])))\n'
Bm1='(\\ x n h y [(\\ g (case [#equalsData x y] [g y] (\\ m t _ [g t m]))) '+g+'])'
H['m1']=H['m1'].replace('(E1)','[E '+Bm1+']')
# m2: no let of E: E stands in the end of the keys, the start enters through it with the option's cell (o, nil) and the transaction as a signer that matches nothing
Bm2='(\\ h x n y [(\\ g (case [#equalsData x y] [g y] (\\ m t [g [#headList m] m]))) (case n [h h] (\\ _ m (case m (case '+K+' [h h]))))])'
H['m2']='(\\ c (case (case [#unConstrData c] #dropList) (\\ tx r [(\\ _ unit) (case '+S8+' (\\ s [(case '+OPT+' (\\ o [(\\ b [b b o]) '+Bm2+'])) tx [#unListData s]]))])))\n'
# m3: E knows itself, B written inside it, the signer dropped by the start's dummy
Bm3='(\\ h x n y [(\\ g (case [#equalsData x y] [g y] (\\ m t [g [#headList m] m]))) (case n [h h] [e e])])'
Em3='(\\ e _ m (case m [(\\ q (case '+K+' [q q])) '+Bm3+']))'
H['m3']=prog(Em3,'','[(\\ e [e e]) %E]')
# m4: the guess turned round: the next key against the later signers (fails when the hit was on the last key)
H['UNSAFE-m4']=prog(E0,'(\\ x n h y (case [#equalsData x y] [(case n h E) h y] (\\ m t [(case m h) h [#headList n] m])))')
# m5: the walk holds lists: y is the head of a list (the start hands over m and its rest)
Bm5='(\\ x n h l [(\\ g (case [#equalsData x [#headList l]] [g l] (\\ m t [g m m]))) '+g+'])'
H['m5']=prog(E0.replace('(case m [','(case m (\\ _ [').replace(' h) h]',' h) h m]'),Bm5)
H['m5']=H['m5'].replace(' h) h m]))',' h) h m])))')
for k,v in H.items(): open(k+'.src','w').write(v)
