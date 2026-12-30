import subprocess,sys,re
from pathlib import Path
sys.path[:0]=[str(Path(__file__).resolve().parents[3]/'lab')]
import uplc
D=Path(__file__).resolve().parent; R=D.parents[2]
def L(ns,b): return f"(\\ {ns} {b})"
def A(*a): return "["+" ".join(a)+"]"
def K(*a): return "(case "+" ".join(a)+")"
hd=lambda x:A('#headList',x); tl=lambda x:A('#tailList',x); dr=lambda n,x:A('#dropList',n,x)
uc=lambda x:A('#unConstrData',x); eq=lambda *a:A('#equalsData',*a); ui=lambda x:A('#unIData',x); um=lambda x:A('#unMapData',x)
cons=lambda *a:A('#mkCons',*a); cd=lambda *a:A('#constrData',*a); ite=lambda *a:A('#ifThenElse',*a); lt=lambda *a:A('#lessThanInteger',*a)
U=lambda k,*x:A('U',k,*x); S=lambda *a:A('S',*a)
Udef=L('k x',K(uc('x'),L('_ fs',K('fs','k'))))
Sdef=L('test hit raw',K(A('#unListData','raw'),A(L('q',A('q','q')),L('s h t',K(A('test','h'),K('t',A('s','s')),'hit')))))
TAIL='[#unListData (data 82d87980d87a80)]'
def bits(s): return uplc.bits(uplc.parse(s))-24
def price(**kw):
    fs=[]
    for n,s in kw.items():
        f=D/f'{n}.src'; f.write_text(s+"\n"); fs.append(str(f))
    o=subprocess.run(['nice','-n','15',str(R/'.venv/bin/python'),str(R/'lab/r2/price.py'),'round2',*fs],capture_output=True,text=True,cwd=R)
    print(o.stdout.split('\n',1)[-1]+o.stderr[-800:])
def fast(*ns):
    o=subprocess.run([str(R/'candidates/x0/fast/fast.sh'),*[str(D/f'{n}.src') for n in ns]],capture_output=True,text=True,cwd=R); print(o.stdout[-3000:]+o.stderr[-1500:])
lte=lambda *a:A('#lessThanEqualsInteger',*a)
# the fast checker lacks ifThenElse: test an equal program with it spelled out
def fast(*ns):
    fs=[]
    for n in ns:
        f=D/f'fast-{n}.src'; f.write_text((D/f'{n}.src').read_text().replace('#ifThenElse','(\\ c0 a0 b0 (case c0 b0 a0))')); fs.append(str(f))
    o=subprocess.run([str(R/'candidates/x0/fast/fast.sh'),*fs],capture_output=True,text=True,cwd=R); print(o.stdout[-3000:]+o.stderr[-1500:])
def fast(*ns):
    o=subprocess.run([str(R/'candidates/x0/fast/fast.sh'),*[str(D/f'{n}.src') for n in ns]],capture_output=True,text=True,cwd=R); print(o.stdout[-3000:]+o.stderr[-1500:])
