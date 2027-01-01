"""every program on disk as tokens, one line each: 398a15's library and every .src under candidates/c3 that parses"""
import sys, re, os, hashlib; from pathlib import Path
R = Path("/Users/xxxx/auto-research/gigsy-escrow-research"); sys.path[:0] = [str(R / "lab"), str(R / "lab/c3")]
import uplc; uplc.ARITY["sha2_256"] = 1; sys.setrecursionlimit(9999); from cases import tok
D = R / "candidates/c3/x-13b178/letopt"; seen = set(); n = bad = 0
KNOWN = set("headList tailList unConstrData unListData unIData unBData equalsData dropList lookupCoin unValueData lessThanEqualsInteger lessThanInteger equalsInteger listData iData bData constrData mkCons fstPair sndPair nullList equalsByteString chooseUnit ifThenElse chooseList unMapData addInteger subtractInteger lessThanEqualsByteString lessThanByteString mkNilData sha2_256 valueContains multiplyInteger divideInteger".split())
with open(D / "all.tok", "w") as o:
    def put(t):
        global n
        b = set(re.findall(r"\bb (\w+)", t))
        if b <= KNOWN and t not in seen: seen.add(t); o.write(t + "\n"); n += 1
    for l in open(R / "candidates/c3/x-398a15/breed/lib.tsv"): put(l.rstrip("\n").split("\t")[3].strip())
    for root in ["candidates/c3", "candidates"]:
        for f in (R / root).rglob("*.src"):
            if "/dl/" in str(f) or "UNSAFE" in f.name or f.stat().st_size > 6000: continue
            if str(f.relative_to(R)) in seen: continue
            seen.add(str(f.relative_to(R)))
            try: put(tok(uplc.parse("\n".join(l for l in f.read_text().split("\n") if not l.startswith("#")))))
            except (Exception, SystemExit): bad += 1
print(n, "programs,", bad, "files that don't parse")
