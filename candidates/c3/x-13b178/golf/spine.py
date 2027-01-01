"""spine.py: longest application spines and lambda chains in the live programs (is one `case (constr 0 a b c ..) f` cheaper than f a b c?)"""
import sys; from pathlib import Path
R=Path(__file__).resolve().parents[4]; sys.path.insert(0,str(R/'lab')); import uplc
uplc.ARITY.update({'sha2_256':1,'blake2b_256':1}); C=R/'candidates/c3'
def spines(t,out,top=True):
    if not isinstance(t,tuple) or not t: return
    if t[0]=='app':
        n=0; u=t
        while isinstance(u,tuple) and u[0]=='app': spines(u[2],out); u=u[1]; n+=1
        out.append((n,u[0])); spines(u,out); return
    for x in t[1:]:
        if isinstance(x,tuple): spines(x,out)
        elif isinstance(x,list):
            for y in x: spines(y,out)
for f in ['secret/best-2234','owner/batch-gap/3307c','time-lock/best-4996','two-of-three/batch-gap/5001c','shop/best-5935','swap/best-6230','counter/best-7721','escrow/best-10289']:
    o=[]; spines(uplc.parse((C/(f+'.src')).read_text()),o); print(f,sorted((n for n,_ in o),reverse=True)[:12])
def b(s): return uplc.bits(uplc.parse(s))
for k in range(1,7):
    v=' '.join(['x']*k); print(k,'args: app',b(f'(\\ f x [f {v}])'),'constr',b(f'(\\ f x (case (constr 0 {v}) f))'),'steps app',2*k+1,'constr',k+3)
