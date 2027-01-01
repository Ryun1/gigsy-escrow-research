import json,sys,subprocess
R='/Users/xxxx/auto-research/gigsy-escrow-research/'
sys.path[:0]=[R+'lab/r2',R+'lab/c3',R+'lab']
import engine
from engine import uncbor
d=json.load(open(R+'lab/c3/work/escrow.json'))
p=engine.Program(sys.argv[1])
n=0
for r in d['rows']:
    if not r['runs']: continue
    try: g=all(engine.run(p.f,uncbor(bytes.fromhex(c))) is not None for c in r['runs'])
    except Exception as e: g=repr(e)
    if g!=bool(r['want']):
        n+=1
        for c in r['runs']:
            tx,red,info=uncbor(bytes.fromhex(c)).v[1]; print(r['want'],g,'red',engine.cbor(red).hex(),'info',engine.cbor(info).hex(), 'time',engine.cbor(tx.v[1][7]).hex())
print(n,'wrong')
