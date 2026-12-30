"""Failure behaviour and price (builtin alone, lovelace) on the judge's machine. OK/FAIL plus value when it is a bool or small int."""
from ext import *
I, B, C, L, M = ctx.I, ctx.B, ctx.C, ctx.L, ctx.M
def V(*e): return M(*[(B(p), M(*[(B(n), I(q)) for n, q in ts])) for p, ts in e])
ada = lambda q, *e: V((b"", [(b"", q)]), *e)
tok = (b"\xab" * 28, [(b"t", 5)]); lst = L(*[I(i) for i in range(16)]); lst4 = L(*[I(i) for i in range(4)])
P = [("listToArray16", "[#listToArray [#unListData x]]", lst), ("listToArray4", "[#listToArray [#unListData x]]", lst4),
 ("index0", "[#indexArray [#listToArray [#unListData x]] 3]", lst4), ("indexLen", "[#indexArray [#listToArray [#unListData x]] 4]", lst4), ("indexNeg", "[#indexArray [#listToArray [#unListData x]] -1]", lst4),
 ("caseArray", "(case [#listToArray [#unListData x]] (\\ h t unit) unit)", lst4), ("len", "[#lengthOfArray [#listToArray [#unListData x]]]", lst4),
 ("unV-ada", "[#unValueData x]", ada(5)), ("unV-tok", "[#unValueData x]", ada(5, tok)), ("unV-zero", "[#unValueData x]", ada(0)), ("unV-emptyinner", "[#unValueData x]", V((b"", []))),
 ("unV-unsorted", "[#unValueData x]", V(tok, (b"", [(b"", 5)]))), ("unV-dup", "[#unValueData x]", V(tok, tok)), ("unV-longkey", "[#unValueData x]", V((b"a" * 33, [(b"", 5)]))),
 ("unV-list", "[#unValueData x]", L()), ("unV-empty", "[#unValueData x]", M()), ("unV-2^127", "[#unValueData x]", ada(2**63)),
 ("lookup-absent", "[#lookupCoin $ $ [#unValueData x]]", M()), ("lookup-ada", "[#lookupCoin $ $ [#unValueData x]]", ada(5)),
 ("insert", "[#insertCoin $ $ 7 [#unValueData x]]", ada(5)), ("insert0", "[#insertCoin $ $ 0 [#unValueData x]]", ada(5)),
 ("union", "[#unionValue [#unValueData x] [#unValueData x]]", ada(5)), ("union-tok", "[#unionValue [#unValueData x] [#unValueData x]]", ada(5, tok)),
 ("scale-1", "[#scaleValue -1 [#unValueData x]]", ada(5)), ("scale0", "[#scaleValue 0 [#unValueData x]]", ada(5)), ("valueData", "[#valueData [#unValueData x]]", ada(5)),
 ("contains", "[#valueContains [#unValueData x] [#unValueData x]]", ada(5)), ("contains-neg", "[#valueContains [#unValueData x] [#unValueData x]]", ada(-5)),
 ("contains-negscale", "[#valueContains [#unValueData x] [#scaleValue -1 [#unValueData x]]]", ada(5)),
 ("i2b-neg", "[#integerToByteString true 0 -1]", I(0)), ("i2b", "[#integerToByteString true 0 1800000000000]", I(0)), ("i2b-narrow", "[#integerToByteString true 2 1800000000000]", I(0)),
 ("b2i", "[#byteStringToInteger true [#unBData x]]", ctx.h28(1)), ("replNeg", "[#replicateByte -1 0]", I(0)), ("repl8193", "[#replicateByte 8193 0]", I(0)),
 ("ffs", "[#findFirstSetBit [#unBData x]]", ctx.h28(1)), ("ffs0", "[#findFirstSetBit $]", I(0)), ("csb", "[#countSetBits [#unBData x]]", ctx.h28(1)),
 ("readBitOut", "[#readBit $ 0]", I(0)), ("readBit", "[#readBit [#unBData x] 3]", ctx.h28(1)), ("expmod0", "[#expModInteger 2 1 0]", I(0)), ("expmodinv", "[#expModInteger 2 -1 4]", I(0)), ("expmod", "[#expModInteger 3 5 7]", I(0)),
 ("serAddr", "[#serialiseData x]", ctx.addr("contract")), ("serSigners", "[#serialiseData x]", L(ctx.h28(1))), ("serInput", "[#serialiseData x]", ctx.AWARDS[0][1][1][0][1][1][0]),
 ("indexBSout", "[#indexByteString $ 0]", I(0)), ("slice", "[#sliceByteString 0 9 [#unBData x]]", ctx.h28(1)), ("sha2", "[#sha2_256 [#unBData x]]", ctx.h28(1)), ("blake224", "[#blake2b_224 [#unBData x]]", ctx.h28(1)), ("blake256", "[#blake2b_256 [#unBData x]]", ctx.h28(1)), ("ripemd", "[#ripemd_160 [#unBData x]]", ctx.h28(1)), ("keccak", "[#keccak_256 [#unBData x]]", ctx.h28(1)),
 ("mkPairData", "[#mkPairData x x]", I(0)), ("constrNeg", "[#constrData -1 [#unListData x]]", lst4), ("constrData", "[#constrData 0 [#unListData x]]", lst4), ("chooseData", "[#chooseData x 0 1 2 3 4]", I(0)),
 ("dropNeg", "[#dropList -5 [#unListData x]]", lst4), ("dropMs", "[#dropList 3600000 [#unListData x]]", lst4), ("trace", "[#trace x x]", I(0)),
 ("lookup-longkey", "[#lookupCoin [#unBData x] $ [#unValueData (con)]]", None), ("ed", "[#verifyEd25519Signature $ $ $]", I(0)), ("schnorr", "[#verifySchnorrSecp256k1Signature $ $ $]", I(0)),
 ("g1hash", "[#g1hash $ $]", I(0)), ("g1unc", "[#g1uncompress $]", I(0)), ("xor", "[#xorByteString true [#unBData x] [#unBData x]]", ctx.h28(1)), ("shift", "[#shiftByteString [#unBData x] 3]", ctx.h28(1)),
 ("lengthBS", "[#lengthOfByteString [#unBData x]]", ctx.h28(1)), ("cons256", "[#consByteString 256 $]", I(0)), ("eqBS", "[#equalsByteString [#unBData x] [#unBData x]]", ctx.h28(1)), ("equalsData28", "[#equalsData x x]", ctx.h28(1)), ("divide0", "[#divideInteger 1 0]", I(0)),
]
P = [p for p in P if p[2]]
W = "(\\ x (case [(\\ _ unit) %s] unit))"; S = lambda e: uplc.parse(W % e)
r = vm([(n, S(e), [d]) for n, e, d in P])
base = vm([("b", S("x"), [I(0)])])["b"]
print("one step", core.STEP)
for n, e, d in P:
    ok, m, c, err = r[n]; print(f"{n:18}{'ok  ' if ok else 'FAIL'} {(m-base[1])*.0577+(c-base[2])*.0000721 if ok else 0:8.1f}  {e[:70]:70} {'' if ok else err[:90]}")
