"""per-function step counts: which let-bound function bodies the steps are in"""
import sys; sys.path.insert(0,'lab'); sys.path.insert(0,'candidates/n2-cleanroom')
import uplc, ctx, squash
from squash import *
T=uplc.parse(load(sys.argv[1]))
# peel lets: find app(lam body) def ; label nodes by id
lab={}
def mark(t,l):
    lab[id(t)]=l
    if t[0]=='app' and t[1][0]=='lam' and t[2][0] in('lam','app') and B(t[2])>30:
        lab[id(t[1])]=l; mark(t[1][1],l); mark(t[2],'def:'+show2(t[2])); return
    for x in kids(t): mark(x,l)
def show2(t): 
    try: return show(t,tuple('abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ'))[:70]
    except Exception: return 'b%d'%B(t)
mark(T,'main')
cnt={}
src=open('lab/uplc.py').read()
import types
m=types.ModuleType('u2'); m.__file__=uplc.__file__
src=src.replace("            tick(k)\n","            tick(k); HOOK(t)\n")
exec(compile(src,'u2','exec'),m.__dict__)
m.HOOK=lambda t: cnt.__setitem__(lab.get(id(t)),cnt.get(lab.get(id(t)),0)+1)
for a in ctx.AWARDS: m.evaluate(T,a)
for k,v in sorted(cnt.items(),key=lambda q:-q[1]): print('%.1f'%(v/12),k)
