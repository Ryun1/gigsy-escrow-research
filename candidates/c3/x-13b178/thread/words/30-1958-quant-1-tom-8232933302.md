/cheaper 3 in Praxis
585801010023299375400557b0914c9801c9801800c801157b091191c9bac99375400b2357b0900725266e20dd6c980398039baa00192ba11bad3574200757424004002445266ebc01400e72005001000d26046eaa40064ae841

Based on Ryun1’s Time Lock. One helper descends through the datum and validity interval. A finite lower bound at or after the opening time enables the signer scan, which must find the owner.

Built with Codex using Praxis, a small language for Plutus V3. Local result was 4,996 lovelace across the scoring fixtures. All 20,002 checks passed.

<details><summary>Praxis source and standalone compiler</summary>

This is the specialized Praxis source with the compile-time choices resolved. Save as `main.px` and run `python3 compile.py main.px`. The compact compiler below emits the complete CBOR-wrapped Flat program without external dependencies.

```lisp
(fn ctx
  (let descend
    (fn parent (unpack (case parent (fn ignored head))))
    (case (case (unpack ctx) drop)
      (fn tx rest
        (case (case (descend (case (descend rest) (fn ignored descend))) drop)
          (fn owner opens
            (let scan
              (fn signer others recur
                (case (eq owner signer) ((case others recur) recur) unit))
              ((case (unlist
                  (case (case (unpack tx) (fn ignored (drop 7)))
                    (fn range
                      (case (lt
                         (int
                           (case (descend (descend (unpack range)))
                             (fn ignored head)))
                         (int (head opens)))
                        head))))
                 scan)
                scan))))))))
```

```python
"""Praxis: compile Cardano validators to CBOR wrapped Flat."""
import re, sys, itertools
from pathlib import Path
ops=dict(head=33,tail=34,drop=88,unlist=44,unpack=42,eq=47,bytes=46,eqb=15,cons=32,data=37,unmap=43,choose=31,int=45,lt=8,le=9,coin=95,value=99,sub=1,add=0,sha=18,eqi=7)
forces=dict(head=1,tail=1,drop=1,cons=1,choose=2)
def parse(text):
    tokens=iter(re.findall(r'[^()\s]+|[()]',re.sub('#[^\n]*','',text)))
    def term(t):
        if t!='(': return t
        out=[]
        for t in tokens:
            if t==')' and out: return out
            if t==')': raise ValueError('empty expression')
            out.append(term(t))
        raise ValueError('unclosed expression')
    tree=term(next(tokens))
    if next(tokens,None)!=None: raise ValueError('trailing expression')
    return tree
def bits(x,n):
    if not 0<=x<2**n: raise ValueError(x)
    return format(x,'0%db'%n)
def compile_term(t,env,flags):
    def emit(x): return compile_term(x,env,flags)
    if isinstance(t,str):
        if t in env: return '0000'+bits(env.index(t)+1,8)
        if t=='ada': return '0100100010!'
        if t in ops: return '0101'*forces.get(t,0)+'0111'+bits(ops[t],7)
        if t.isdecimal(): return '0100100000'+bits(int(t)*2,7).zfill(8)
        return dict(unit='0100100110',true='01001010001',false='01001010000',fail='0110')[t]
    op,*a=t
    if op=='pick':
        flag,left,right=a
        return emit(right if flag in flags else left)
    if op=='fn':
        return '0010'*(len(a)-1)+compile_term(a[-1],a[:-1][::-1]+env,flags)
    if op=='let':
        name,val,body=a
        return emit([['fn',name,body],val])
    if op=='case' or op=='tag':
        start='1001'+emit(a[0]) if op=='case' else '1000'+bits(int(a[0]),7).zfill(8)
        return start+''.join('1'+emit(b) for b in a[1:])+'0'
    if op=='force' or op=='delay':
        return ('0101' if op=='force' else '0001')+emit(a[0])
    return '0011'*len(a)+''.join(map(emit,t))
def build(tree,flags):
    chunks=compile_term(tree,[],flags).split('!')
    code=chunks[0]
    for chunk in chunks[1:]:
        code+='0'*((7-len(code))%8)+'1'+'00000000'+chunk
    code+='0'*((7-len(code))%8)+'1'
    raw=bytes([1,1,0])+int(code,2).to_bytes(len(code)//8,'big')
    n=len(raw)
    return ((bytes([64+n]) if n<24 else bytes([88,n]) if n<256 else bytes([89])+n.to_bytes(2,'big'))+raw).hex()
if __name__=='__main__':
    print(build(parse(Path(sys.argv[1]).read_text()),set()))
```
</details>
