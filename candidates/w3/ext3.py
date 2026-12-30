"""Adds byteStringToInteger (flat tag 74) to the kit's engine, in this process only, with the judge's cost list."""
import sys; sys.path[:0]=["lab/r2","lab"]
import engine,uplc
W=engine.W; I0=next(i for i in range(300) if W[i:i+5]==[1006041,43623,251,0,1])
def _b2i(e,b):
    if e.__class__ is not bool or b.__class__ is not bytes: raise engine.Bad
    n=engine.bsz(b); engine.pay(W[I0]+W[I0+1]*n+W[I0+2]*n*n,W[I0+3]+W[I0+4]*n); return int.from_bytes(b,"big" if e else "little")
engine.BI["byteStringToInteger"]=_b2i; engine.TAGS[74]="byteStringToInteger"; engine.ARITY["byteStringToInteger"]=2; uplc.ARITY["byteStringToInteger"]=2
