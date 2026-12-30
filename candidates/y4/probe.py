"""Failure edges of every V3 builtin (flat tags 0-100) on the judge's machine (Scalus). expect: 1 passes, 0 fails, per Plutus source f239a9a. '!' marks a difference."""
import sys; sys.path.insert(0,"candidates/n1-exotic")
from ext import *
import ext
def _h(n,m): return bytes([m<<5|n]) if n<24 else bytes([m<<5|24,n]) if n<256 else bytes([m<<5|25])+n.to_bytes(2,"big") if n<65536 else bytes([m<<5|27])+n.to_bytes(8,"big")
def _b(v): return _h(len(v),2)+v if len(v)<=64 else b"\x5f"+b"".join(_h(len(v[i:i+64]),2)+v[i:i+64] for i in range(0,len(v),64))+b"\xff"
def cbor2(d):
    k,v=d
    if k=="I":
        n=v if v>=0 else -v-1
        return _h(n,0 if v>=0 else 1) if n<2**64 else bytes([0xc2 if v>=0 else 0xc3])+_b(n.to_bytes((n.bit_length()+7)//8,"big"))
    if k=="B": return _b(v)
    if k=="L": return _h(len(v),4)+b"".join(map(cbor2,v))
    if k=="M": return _h(len(v),5)+b"".join(cbor2(a)+cbor2(b) for a,b in v)
    return b"\xd8"+bytes([121+v[0]])+_h(len(v[1]),4)+b"".join(map(cbor2,v[1]))
ext.cbor=cbor2
I,B,C,L,M=ctx.I,ctx.B,ctx.C,ctx.L,ctx.M
def V(*e): return M(*[(B(p),M(*[(B(n),I(q)) for n,q in ts])) for p,ts in e])
ada=lambda q:V((b"",[(b"",q)])); P=[]
def t(n,expect,e,d=I(0)): P.append((n,expect,e,d))
R=lambda n,b=1:f"[#replicateByte {n} {b}]"
Z="[#unIData x]"; UV="[#unValueData x]"; UL="[#unListData x]"
for op in("divideInteger","quotientInteger","remainderInteger","modInteger"): t(op,0,f"[#{op} 1 0]"); t(op,1,f"[#{op} 1 -1]"); t(op,0,f"[#{op} 0 0]")
for op in("addInteger","subtractInteger","multiplyInteger","equalsInteger","lessThanInteger","lessThanEqualsInteger"): t(op+" 2^9000",1,f"[#{op} {Z} {Z}]",I(-2**9000))
t("consByteString 255",1,"[#consByteString 255 $]"); t("consByteString 256",0,"[#consByteString 256 $]"); t("consByteString -1",0,"[#consByteString -1 $]")
t("slice -5 99",1,f"[#sliceByteString -5 99 {R(3)}]"); t("slice 9 -1",1,f"[#sliceByteString 9 -1 {R(3)}]"); t("slice 2^63",0,f"[#sliceByteString {Z} 1 {R(3)}]",I(2**63)); t("slice 2^63-1",1,f"[#sliceByteString {Z} 1 {R(3)}]",I(2**63-1))
t("indexBS last",1,f"[#indexByteString {R(3)} 2]"); t("indexBS len",0,f"[#indexByteString {R(3)} 3]"); t("indexBS -1",0,f"[#indexByteString {R(3)} -1]"); t("indexBS 2^64",0,f"[#indexByteString {R(3)} {Z}]",I(2**64))
for h in("sha2_256","sha3_256","blake2b_256","keccak_256","blake2b_224","ripemd_160"): t(h+" 5000 bytes",1,f"[#{h} {R(5000)}]")
t("decodeUtf8 0x7f",1,f"[#decodeUtf8 {R(2,127)}]"); t("decodeUtf8 0x80",0,f"[#decodeUtf8 {R(1,128)}]"); t("decodeUtf8 0xc0 80",0,f"[#decodeUtf8 [#consByteString 192 {R(1,128)}]]"); t("encodeUtf8/append/eq",1,f"[#equalsString [#appendString [#decodeUtf8 $] [#decodeUtf8 $]] [#decodeUtf8 [#encodeUtf8 [#decodeUtf8 $]]]]")
t("ed25519 32/64",1,f"[#verifyEd25519Signature {R(32)} $ {R(64)}]"); t("ed25519 key 31",0,f"[#verifyEd25519Signature {R(31)} $ {R(64)}]"); t("ed25519 sig 63",0,f"[#verifyEd25519Signature {R(32)} $ {R(63)}]")
GX="[#sliceByteString 0 32 [#unBData x]]"; gx=B(bytes.fromhex("79be667ef9dcbbac55a06295ce870b07029bfcdb2dce28d959f2815b16f81798"))
t("schnorr good key",1,f"[#verifySchnorrSecp256k1Signature {GX} $ {R(64)}]",gx); t("schnorr key 31",0,f"[#verifySchnorrSecp256k1Signature {R(31)} $ {R(64)}]"); t("schnorr sig 63",0,f"[#verifySchnorrSecp256k1Signature {GX} $ {R(63)}]",gx); t("schnorr key off curve (ff*32)",0,f"[#verifySchnorrSecp256k1Signature {R(32,255)} $ {R(64)}]")
E=f"[#consByteString 2 {GX}]"; t("ecdsa good",1,f"[#verifyEcdsaSecp256k1Signature {E} {R(32)} {R(64)}]",gx); t("ecdsa msg 31",0,f"[#verifyEcdsaSecp256k1Signature {E} {R(31)} {R(64)}]",gx); t("ecdsa key prefix 5",0,f"[#verifyEcdsaSecp256k1Signature [#consByteString 5 {GX}] {R(32)} {R(64)}]",gx); t("ecdsa sig ff*64",0,f"[#verifyEcdsaSecp256k1Signature {E} {R(32)} {R(64,255)}]",gx)
for op in("headList","tailList"): t(op+" []",0,f"[#{op} {UL}]",L()); t(op+" [1]",1,f"[#{op} {UL}]",L(I(1)))
t("nullList []",1,f"[#nullList {UL}]",L()); t("mkCons int on data list",0,f"[#mkCons 1 {UL}]",L()); t("mkCons data",1,f"[#mkCons x {UL}]",L()); t("mkCons data on pair list",0,"[#mkCons x [#unMapData x]]",M())
sh={"C":C(0),"M":M(),"L":L(),"I":I(0),"B":B(b"")}
for op,k in(("unConstrData","C"),("unMapData","M"),("unListData","L"),("unIData","I"),("unBData","B")):
    for s in sh: t(f"{op} on {s}",int(s==k),f"[#{op} x]",sh[s])
t("constrData -1",0,f"[#constrData -1 {UL}]",L()); t("constrData 2^64-1",1,f"[#constrData {2**64-1} {UL}]",L()); t("constrData 2^64",0,f"[#constrData {2**64} {UL}]",L())
t("mapData",1,"[#mapData [#unMapData x]]",M()); t("listData on pair list",0,"[#listData [#unMapData x]]",M()); t("listData on (array) ",0,f"[#listData [#listToArray {UL}]]",L()); t("equalsData mixed",1,"[#equalsData x [#iData 0]]",B(b"")); t("serialiseData",1,"[#serialiseData x]",M()); t("iData/bData",1,"[#mkPairData [#iData 1] [#bData $]]"); t("mkNil",1,"[#mkCons [#mkPairData x x] [#mkNilPairData unit]]"); t("mkNilData int",0,"[#mkNilData 0]")
t("chooseData",1,"[#chooseData x 0 1 2 3 4]"); t("chooseUnit on 0",0,"[#chooseUnit 0 1]"); t("ifThenElse on 0",0,"[#ifThenElse 0 1 1]"); t("chooseList on data",0,"[#chooseList x 1 1]"); t("trace on bytes",0,"[#trace $ 1]"); t("fstPair on list",0,f"[#fstPair {UL}]",L())
t("i2b w0 0",1,"[#integerToByteString true 0 0]"); t("i2b w0 -1",0,"[#integerToByteString true 0 -1]"); t("i2b w1 255",1,"[#integerToByteString true 1 255]"); t("i2b w1 256",0,"[#integerToByteString true 1 256]"); t("i2b w-1",0,"[#integerToByteString true -1 0]"); t("i2b w8192",1,"[#integerToByteString true 8192 0]"); t("i2b w8193",0,"[#integerToByteString true 8193 0]")
t("i2b w0 2^65536-1",1,f"[#integerToByteString true 0 {Z}]",I(2**65536-1)); t("i2b w0 2^65536",0,f"[#integerToByteString true 0 {Z}]",I(2**65536)); t("b2i 9000 bytes",1,f"[#byteStringToInteger true [#appendByteString {R(8000)} {R(1000)}]]")
t("and/or/xor unequal",1,f"[#andByteString true {R(3)} [#orByteString false {R(1)} [#xorByteString true $ {R(2)}]]]"); t("complement",1,"[#complementByteString $]")
t("readBit 7",1,f"[#readBit {R(1)} 7]"); t("readBit 8",0,f"[#readBit {R(1)} 8]"); t("readBit -1",0,f"[#readBit {R(1)} -1]"); t("readBit $ 0",0,"[#readBit $ 0]"); t("replicate 8192",1,R(8192)); t("replicate 8193",0,R(8193)); t("replicate -1",0,R(-1)); t("replicate byte 256",0,R(0,256)); t("replicate byte -1",0,R(0,-1))
t("writeBits data list",0,f"[#writeBits {R(1)} {UL} true]",L(I(1)))
for op in("shiftByteString","rotateByteString"): t(op+" 2^70",1,f"[#{op} {R(2)} {Z}]",I(2**70)); t(op+" -2^70",1,f"[#{op} {R(2)} {Z}]",I(-2**70))
t("countSetBits/ffs",1,"[#addInteger [#countSetBits $] [#findFirstSetBit $]]")
X="[#expModInteger %s]"
for n,e,a in(("m=0",0,"1 1 0"),("m=-1",0,"1 1 -1"),("m=1",1,"0 -1 1"),("inverse exists",1,"3 -1 4"),("gcd 2, e=-1",0,"2 -1 4"),("gcd 2, e=1",1,"2 1 4"),("b=0 e=0 m=5",1,"0 0 5"),("b=0 e=-1 m=5",0,"0 -1 5")): t("expMod "+n,e,X%a)
t("expMod m=2^8191-1",1,X%f"1 1 {Z}",I(2**8191-1)); t("expMod m=2^8191",0,X%f"1 1 {Z}",I(2**8191)); t("expMod b=2^8191",0,X%f"{Z} 1 7",I(2**8191)); t("expMod e=-2^8191-1",0,X%f"1 {Z} 7",I(-2**8191-1))
l4=L(*map(I,range(4)))
t("dropList -5",1,f"[#dropList -5 {UL}]",l4); t("dropList 9 of 4",1,f"[#dropList 9 {UL}]",l4); t("dropList 10^12 (budget)",0,f"[#dropList {10**12} {UL}]",l4); t("dropList 2^70 (budget)",0,f"[#dropList {2**70} {UL}]",l4); t("dropList -10^12 (budget)",0,f"[#dropList {-10**12} {UL}]",l4)
A=f"[#listToArray {UL}]"; t("indexArray last",1,f"[#indexArray {A} 3]",l4); t("indexArray len",0,f"[#indexArray {A} 4]",l4); t("indexArray -1",0,f"[#indexArray {A} -1]",l4); t("indexArray 2^64",0,f"[#indexArray {A} {2**64}]",l4); t("lengthOfArray []",1,f"[#lengthOfArray {A}]",L())
b=b"\1"; two=b"\2"
for n,e,d in(("empty",1,M()),("ada 5",1,ada(5)),("negative",1,ada(-5)),("zero",0,ada(0)),("empty inner",0,V((b"",[]))),("policies unsorted",0,V((two,[(b"",1)]),(b,[(b"",1)]))),("policies equal",0,V((b,[(b"",1)]),(b,[(two,1)]))),("policies sorted",1,V((b,[(b"",1)]),(two,[(b"",1)]))),("tokens unsorted",0,V((b,[(two,1),(b,1)]))),("tokens equal",0,V((b,[(b,1),(b,1)]))),("key 32",1,V((b*32,[(b"",1)]))),("key 33",0,V((b*33,[(b"",1)]))),("token 33",0,V((b,[(b*33,1)]))),("2^127-1",1,ada(2**127-1)),("2^127",0,ada(2**127)),("-2^127",1,ada(-2**127)),("list",0,L()),("int key",0,M((I(0),M()))),("bytes amount",0,M((B(b""),M((B(b""),B(b"")))))) ): t("unValueData "+n,e,UV,d)
t("insertCoin key 33",0,f"[#insertCoin {R(33)} $ 1 {UV}]",M()); t("insertCoin key 33 qty 0",1,f"[#insertCoin {R(33)} $ 0 {UV}]",M()); t("insertCoin 2^127",0,f"[#insertCoin $ $ {2**127} {UV}]",M()); t("insertCoin -2^127",1,f"[#insertCoin $ $ {-2**127} {UV}]",M()); t("lookupCoin key 33",1,f"[#lookupCoin {R(33)} $ {UV}]",M())
t("unionValue over",0,f"[#unionValue {UV} {UV}]",ada(2**126)); t("unionValue ok",1,f"[#unionValue {UV} {UV}]",ada(2**125)); N=f"[#scaleValue -1 {UV}]"
t("contains",1,f"[#valueContains {UV} {UV}]",ada(5)); t("contains neg left",0,f"[#valueContains {N} {UV}]",ada(5)); t("contains neg right",0,f"[#valueContains {UV} {N}]",ada(5)); t("scale over",0,f"[#scaleValue 4 {UV}]",ada(2**126)); t("scale 2^127 of empty",0,f"[#scaleValue {2**127} {UV}]",M()); t("scale 2^127 of ada",0,f"[#scaleValue {2**127} {UV}]",ada(1)); t("scale 0",1,f"[#scaleValue 0 {UV}]",ada(1)); t("valueData",1,f"[#valueData {UV}]",ada(1))
for g,n in(("g1",48),("g2",96)):
    H=f"[#{g}hash $ $]"; inf=f"[#consByteString 192 {R(n-1,0)}]"
    t(g+"hash dst 255",1,f"[#{g}hash $ {R(255)}]"); t(g+"hash dst 256",0,f"[#{g}hash $ {R(256)}]"); t(g+"uncompress infinity",1,f"[#{g}uncompress {inf}]"); t(g+f"uncompress {n-1}",0,f"[#{g}uncompress {R(n-1,0)}]"); t(g+"uncompress no flag",0,f"[#{g}uncompress {R(n,0)}]"); t(g+"uncompress x too big",0,f"[#{g}uncompress {R(n,255)}]"); t(g+"compress round trip",1,f"[#{g}uncompress [#{g}compress [#{g}neg [#{g}add {H} {H}]]]]"); t(g+"mul 2^4095-1",1,f"[#{g}mul {Z} {H}]",I(2**4095-1)); t(g+"mul 2^4095",0,f"[#{g}mul {Z} {H}]",I(2**4095)); t(g+"eq",1,f"[#{g}eq {H} {H}]")
t("pairing",1,"[#finalVerify [#millerLoop [#g1hash $ $] [#g2hash $ $]] [#mulMlResult [#millerLoop [#g1hash $ $] [#g2hash $ $]] [#millerLoop [#g1hash $ $] [#g2hash $ $]]]]")
W="(\\ x (case [(\\ _ unit) %s] unit))"
if __name__=="__main__":
    ext_vm=vm([(str(i),uplc.parse(W%e),[d]) for i,(n,x,e,d) in enumerate(P)]); bad=0
    for i,(n,x,e,d) in enumerate(P):
        r=ext_vm[str(i)]; m=int(bool(r[0]))==x; bad+=not m
        print(f"{' ' if m else '!'} {n:32} source {'ok  ' if x else 'FAIL'} judge {'ok  ' if r[0] else 'FAIL'} mem {r[1]:>9} cpu {r[2]:>12} {'' if r[0] else r[3][:90]}")
    print(len(P),"cases,",bad,"differences")
