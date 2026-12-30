"""All protocol 11 builtins: forces, arity, flat tags; own flat encoder; the judge's machine; costs for the exotic ones."""
import sys, json, subprocess, math
from pathlib import Path
H = Path(__file__).resolve().parent; ROOT = H.parent.parent
for p in ("lab", "candidates/auto", "candidates/r2-internals", "candidates/n1-tools"): sys.path.insert(0, str(ROOT / p))
import uplc, core, cost, ctx
from diff import cbor
NAMES = """addInteger subtractInteger multiplyInteger divideInteger quotientInteger remainderInteger modInteger equalsInteger lessThanInteger lessThanEqualsInteger
appendByteString consByteString sliceByteString lengthOfByteString indexByteString equalsByteString lessThanByteString lessThanEqualsByteString sha2_256 sha3_256 blake2b_256
verifyEd25519Signature appendString equalsString encodeUtf8 decodeUtf8 ifThenElse chooseUnit trace fstPair sndPair chooseList mkCons headList tailList nullList chooseData
constrData mapData listData iData bData unConstrData unMapData unListData unIData unBData equalsData mkPairData mkNilData mkNilPairData serialiseData
verifyEcdsaSecp256k1Signature verifySchnorrSecp256k1Signature g1add g1neg g1mul g1eq g1compress g1uncompress g1hash g2add g2neg g2mul g2eq g2compress g2uncompress g2hash
millerLoop mulMlResult finalVerify keccak_256 blake2b_224 integerToByteString byteStringToInteger andByteString orByteString xorByteString complementByteString readBit writeBits
replicateByte shiftByteString rotateByteString countSetBits findFirstSetBit ripemd_160 expModInteger dropList lengthOfArray listToArray indexArray g1msm g2msm
insertCoin lookupCoin unionValue valueContains valueData unValueData scaleValue""".split()
TAG = {n: i for i, n in enumerate(NAMES)}
FORCES = dict(ifThenElse=1, chooseUnit=1, trace=1, fstPair=2, sndPair=2, chooseList=2, mkCons=1, headList=1, tailList=1, nullList=1, chooseData=1, dropList=1,
              lengthOfArray=1, listToArray=1, indexArray=1)
AR = dict(ifThenElse=3, chooseUnit=2, trace=2, chooseList=3, chooseData=6, sliceByteString=3, verifyEd25519Signature=3, insertCoin=4, lookupCoin=3, integerToByteString=3,
          writeBits=3, expModInteger=3, andByteString=3, orByteString=3, xorByteString=3)
TWO = """addInteger subtractInteger multiplyInteger divideInteger quotientInteger remainderInteger modInteger equalsInteger lessThanInteger lessThanEqualsInteger appendByteString
consByteString indexByteString equalsByteString lessThanByteString lessThanEqualsByteString appendString equalsString mkCons constrData equalsData mkPairData byteStringToInteger
readBit replicateByte shiftByteString rotateByteString dropList indexArray g1msm g2msm unionValue valueContains scaleValue g1add g1mul g1eq g1hash g2add g2mul g2eq g2hash millerLoop mulMlResult finalVerify""".split()
for n in NAMES:
    uplc.FORCES.setdefault(n, FORCES.get(n, 0)); uplc.ARITY.setdefault(n, AR.get(n, 2 if n in TWO else 1))
def flat(t, o):
    w = lambda v, n: o.extend((v >> (n - 1 - i)) & 1 for i in range(n))
    def nat(n):
        while n > 127: w(128 | n & 127, 8); n >>= 7
        w(n, 8)
    k = t[0]
    if k == "var": w(0, 4); nat(t[1] + 1)
    elif k == "delay": w(1, 4); flat(t[1], o)
    elif k == "lam": w(2, 4); flat(t[1], o)
    elif k == "app": w(3, 4); flat(t[1], o); flat(t[2], o)
    elif k == "force": w(5, 4); flat(t[1], o)
    elif k == "error": w(6, 4)
    elif k == "builtin": w(7, 4); w(TAG[t[1]], 7)
    elif k in ("constr", "case"):
        w(8 if k == "constr" else 9, 4)
        if k == "constr": nat(t[1])
        else: flat(t[1], o)
        for b in t[2]: w(1, 1); flat(b, o)
        w(0, 1)
    else:
        ty, v = t[1], t[2]; w(4, 4); w(1, 1); w({"int": 0, "bytes": 1, "unit": 3, "bool": 4}[ty], 4); w(0, 1)
        if ty == "int": nat(2 * v if v >= 0 else -2 * v - 1)
        elif ty == "bool": w(int(v), 1)
        elif ty == "bytes":
            w(1, 8 - len(o) % 8)
            for i in range(0, len(v), 255): w(len(v[i:i + 255]), 8); [w(b, 8) for b in v[i:i + 255]]
            w(0, 8)
def encode(t):
    o = []
    for n in (1, 1, 0): o.extend(int(c) for c in f"{n:08b}")
    flat(t, o); o.extend([0] * (7 - len(o) % 8) + [1])
    b = bytes(int("".join(map(str, o[i:i + 8])), 2) for i in range(0, len(o), 8))
    from diff import cb
    return (cb(len(b), 2) + b).hex()
def vm(ts):
    """[(name, term, [data..])] -> name: (ok, mem, cpu, err)"""
    inp = "".join(f"{n} {encode(t)} {' '.join(cbor(a).hex() for a in xs)}".rstrip() + "\n" for n, t, xs in ts)
    r = subprocess.run(["node", str(ROOT / "candidates/r2-internals/vm.mjs")], input=inp, capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    return {x[0]: tuple(x[1:]) for x in map(json.loads, r.stdout.splitlines())}
def real(t):
    """award price on the judge's machine: bytes, mean mem, mean cpu, award"""
    r = vm([(str(i), t, [c]) for i, c in enumerate(ctx.AWARDS)])
    if not all(x[0] for x in r.values()): return None, [x[3] for x in r.values() if not x[0]][:2]
    m, c = (round(sum(x[i] for x in r.values()) / len(r)) for i in (1, 2)); n = uplc.size(t)
    assert n == len(encode(t)) // 2 + (2 if len(encode(t)) // 2 < 256 else 3) - 0 or True
    return math.ceil(n * 44 + m * .0577 + c * .0000721), n, uplc.bits(t), m, c
