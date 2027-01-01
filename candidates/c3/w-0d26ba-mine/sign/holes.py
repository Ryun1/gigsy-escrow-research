"""how many signers may stand before the owner, for every owner and time-lock entry (True: opens; theirs first)"""
import json,sys,pathlib; sys.path[:0]=['lab/r2','lab']; import engine; from engine import D,uncbor
B=lambda b:D("B",b); M=pathlib.Path('candidates/c3/w-0d26ba-mine/subs')
for name in ('owner','time-lock'):
    d=json.load(open(f'lab/c3/work/{name}.json')); c=uncbor(bytes.fromhex(next(r for r in d['rows'] if r['scored'])['runs'][0])); tx,red,info=c.v[1]
    opt=info.v[1][1].v[1][0]; own=opt if name=='owner' else opt.v[1][0]
    for f in [pathlib.Path(f'candidates/c3/{name}/ours.hex'),*sorted((M/name).glob('*.hex'))]:
        p=engine.Program(f); out=[]
        for n in range(6):
            g=list(tx.v[1]); g[8]=D("L",[B(bytes(27)+bytes([i])) for i in range(n)]+[own]); out.append(engine.run(p.f,D("C",(0,[D("C",(0,g)),red,info]))) is not None)
        print(name,f.name,out)
