"""Price of each builtin alone (lovelace, no steps, no size) at sizes that occur here, on the judge's machine."""
from probe import *
h28=B(b"\7"*28); T=1766900000000; l8=L(*map(I,range(8))); BS="[#unBData x]"
Q=[("addInteger",["5","7"],0),("multiplyInteger",[str(T),"7"],0),("divideInteger",[str(T),"7"],0),("equalsInteger",[str(T)]*2,0),("lessThanInteger",[str(T)]*2,0),("lessThanEqualsInteger",[str(T)]*2,0),
("consByteString",["7",BS],h28),("indexByteString",[BS,"7"],h28),("sliceByteString",["0","9",BS],h28),("lengthOfByteString",[BS],h28),("equalsByteString",[BS,BS],h28),("lessThanByteString",[BS,BS],h28),("appendByteString",[BS,BS],h28),
("sha2_256",[BS],h28),("blake2b_224",[BS],h28),("keccak_256",[BS],h28),("ripemd_160",[BS],h28),("decodeUtf8",[BS],h28),("verifyEd25519Signature",[R(32),"$",R(64)],0),
("headList",[UL],l8),("tailList",[UL],l8),("nullList",[UL],l8),("mkCons",["x",UL],l8),("dropList",["1",UL],l8),("dropList",["6",UL],l8),("chooseData",["x"]+["0"]*5,0),("chooseList",[UL,"0","0"],l8),("chooseUnit",["unit","0"],0),("ifThenElse",["true","0","0"],0),
("unConstrData",["x"],C(0)),("unMapData",["x"],M()),("unListData",["x"],L()),("unIData",["x"],0),("unBData",["x"],h28),("constrData",["0",UL],l8),("listData",[UL],l8),("iData",["7"],0),("bData",["$"],0),("mkNilData",["unit"],0),("equalsData",["x","x"],h28),("serialiseData",["x"],h28),
("integerToByteString",["true","0",str(T)],0),("byteStringToInteger",["true",BS],h28),("andByteString",["true",BS,BS],h28),("readBit",[BS,"7"],h28),("replicateByte",["8","0"],0),("shiftByteString",[BS,"7"],h28),("countSetBits",[BS],h28),("findFirstSetBit",[BS],h28),
("expModInteger",["1","1",str(T)],0),("expModInteger",["1","1","7"],0),("listToArray",[UL],l8),("lengthOfArray",[A],l8),("indexArray",[A,"3"],l8),
("unValueData",["x"],ada(5)),("lookupCoin",["$","$",UV],ada(5)),("insertCoin",["$","$","7",UV],ada(5)),("unionValue",[UV,UV],ada(5)),("scaleValue",["2",UV],ada(5)),("valueContains",[UV,UV],ada(5)),("valueData",[UV],ada(5)),
("g1hash",["$","$"],0),("g1uncompress",[f"[#consByteString 192 {R(47,0)}]"],0),("g2uncompress",[f"[#consByteString 192 {R(95,0)}]"],0),("g1mul",["7","[#g1hash $ $]"],0),("g1add",["[#g1hash $ $]"]*2,0),("g1eq",["[#g1hash $ $]"]*2,0),("g1compress",["[#g1hash $ $]"],0),("millerLoop",["[#g1hash $ $]","[#g2hash $ $]"],0)]
def prg(args,core): 
    for i,a in reversed(list(enumerate(args))): core=f"[(\\ a{i} {core}) {a}]"
    return uplc.parse(f"(\\ x {core})")
ts=[]
for i,(n,a,d) in enumerate(Q):
    vs=" ".join(f"a{j}" for j in range(len(a))); d=I(0) if d==0 else d
    ts+= [(f"{i}o",prg(a,f"[(\\ r unit) [#{n} {vs}]]"),[d]),(f"{i}b",prg(a,"[(\\ r unit) a0]"),[d])]
r=vm(ts)
for i,(n,a,d) in enumerate(Q):
    o,b=r[f"{i}o"],r[f"{i}b"]; assert o[0] and b[0],(n,o,b); st=2*len(a)+1+uplc.FORCES[n]-1
    print(f"{n:24} args {len(a)} forces {uplc.FORCES[n]} bits {11+4*uplc.FORCES[n]} price {(o[1]-b[1]-100*st)*.0577+(o[2]-b[2]-16000*st)*.0000721:9.1f}")
