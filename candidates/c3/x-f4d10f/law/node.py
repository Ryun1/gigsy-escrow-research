#!/usr/bin/env python3
"""node.py NAME FILE.(src|hex)..   runs contracts on real, ledger-built transactions through cardano-cli 11's own Haskell Plutus machine (protocol version 11,
V3, the judge's 350 cost numbers), completely offline: `transaction calculate-plutus-script-cost offline`. Prints mem and cpu, or the machine's refusal.
The transactions copy the scored ones in candidates/c3/NAME/rules.js. As a library: run(hex, tx) for any other transaction."""
import hashlib, json, os, re, subprocess, sys, tempfile
from pathlib import Path
R = Path(__file__).resolve().parents[4]; sys.path[:0] = [str(R / "lab/r2"), str(R / "lab")]
import tohex
CLI = os.environ.get("CLI", "cardano-cli"); SHARE = Path(os.path.realpath(subprocess.run(["which", CLI], capture_output=True, text=True).stdout.strip())).parent.parent / "share/preprod"
T = Path(tempfile.mkdtemp(dir=os.environ.get("TMPDIR"))); ZERO = 1655769600   # preprod's slot 86400 is this second, but one flat era from here is enough
key = lambda name: hashlib.sha256(f"gigsy {name}".encode()).hexdigest()[:56]
CH = "qpzry9x8gf2tvdw0s3jn54khce6mua7l"
def bech(hrp, b):
    def poly(v):
        c = 1
        for x in v:
            t = c >> 25; c = (c & 0x1ffffff) << 5 ^ x
            for i, g in enumerate((0x3b6a57b2, 0x26508e6d, 0x1ea119fa, 0x3d4233dd, 0x2a1462b3)): c ^= g if t >> i & 1 else 0
        return c
    n = "".join(f"{x:08b}" for x in b); n += "0" * (-len(n) % 5); d = [int(n[i:i + 5], 2) for i in range(0, len(n), 5)]
    e = [ord(x) >> 5 for x in hrp] + [0] + [ord(x) & 31 for x in hrp]; p = poly(e + d + [0] * 6) ^ 1
    return hrp + "1" + "".join(CH[x] for x in d + [p >> 5 * (5 - i) & 31 for i in range(6)])
def addr(name): return bech("addr_test", bytes([0x00]) + bytes.fromhex(key(name)) + bytes.fromhex(key(f"{name}'s stake")))
def params():
    w = json.loads((R / "third_party/Gigsy-round3/scripts/round2/v3-costs.json").read_text()); c = json.loads((SHARE / "conway-genesis.json").read_text())
    p = dict(collateralPercentage=150, costModels={"PlutusV3": w}, executionUnitPrices=dict(priceMemory=0.0577, priceSteps=0.0000721), maxBlockBodySize=90112, maxBlockExecutionUnits=dict(memory=72000000, steps=20000000000), maxBlockHeaderSize=1100, maxCollateralInputs=3,
        maxTxExecutionUnits=dict(memory=16500000, steps=10000000000), maxTxSize=16384, maxValueSize=5000, minPoolCost=170000000, monetaryExpansion=0.003, poolPledgeInfluence=0.3, poolRetireMaxEpoch=18, protocolVersion=dict(major=11, minor=0), stakeAddressDeposit=2000000, stakePoolDeposit=500000000,
        stakePoolTargetNum=500, treasuryCut=0.2, txFeeFixed=155381, txFeePerByte=44, utxoCostPerByte=4310)
    for k in ("poolVotingThresholds", "dRepVotingThresholds", "committeeMinSize", "committeeMaxTermLength", "govActionLifetime", "govActionDeposit", "dRepDeposit", "dRepActivity", "minFeeRefScriptCostPerByte"): p[k] = c[k]
    (T / "pp.json").write_text(json.dumps(p))
    # one era, from the start, with no end: [[start, end, [epoch size, slot length, safe zone, genesis window]]]
    (T / "era.json").write_text(json.dumps(dict(type="EraHistory", description="", cborHex="9f" "83" "83000000" "f6" "84" "1a00069780" "1903e8" "8101" "1a0001fa40" "ff")))
def cli(*a):
    r = subprocess.run([CLI, "latest", *map(str, a)], capture_output=True, text=True); return r.returncode, r.stdout + r.stderr
def value(v): return v["ada"], {f"{key('token ' + t)}.{'746f6b656e'}": n for t, n in v.get("tokens", {}).items()}
def show(v): a, t = value(v); return "+".join([str(a), *(f"{n} {k}" for k, n in t.items())])
def run(hx, tx, kind="PlutusScriptV3"):
    """tx: lock (a value), datum, do (detailed JSON data), pay [(address or name or 'lock', value, datum or None)], signed, frm, until"""
    if not (T / "pp.json").exists(): params()
    b = bytes.fromhex(hx); wrap = (bytes([0x58, len(b)]) if 23 < len(b) < 256 else bytes([0x40 + len(b)]) if len(b) < 24 else b"\x59" + len(b).to_bytes(2, "big")) + b
    (T / "s.plutus").write_text(json.dumps(dict(type=kind, description="", cborHex=wrap.hex())))
    e, own = cli("address", "build", "--payment-script-file", T / "s.plutus", "--testnet-magic", 1); own = own.strip()
    if e: return "won't read: " + own
    ids = ["01" + "aa" * 31 + "#0", "02" + "bb" * 31 + "#1"]
    def ut(v): a, t = value(v); o = {"lovelace": a}; [o.setdefault(k.split(".")[0], {}).__setitem__(k.split(".")[1], n) for k, n in t.items()]; return o
    back = tx.get("back", dict(ada=250_000_000)); given = tx.get("given", back)
    dh = hashlib.blake2b(bytes.fromhex(cborhex(tx["datum"])), digest_size=32).hexdigest()
    u = {ids[0]: dict(address=own, value=ut(tx["lock"]), datum=None, datumhash=None, inlineDatum=tx["datum"], inlineDatumRaw=cborhex(tx["datum"]), inlineDatumhash=dh, referenceScript=None),
         ids[1]: dict(address=addr("dave"), value=ut(given), datum=None, datumhash=None, inlineDatum=None, inlineDatumRaw=None, referenceScript=None)}
    (T / "utxo.json").write_text(json.dumps(u)); a = ["transaction", "build-raw", "--tx-in", ids[0], "--tx-in-script-file", T / "s.plutus", "--tx-in-inline-datum-present", "--tx-in-redeemer-file", put("do", tx.get("do", {"int": 0})), "--tx-in-execution-units", "(1000000,1000000000)", "--tx-in", ids[1], "--tx-in-collateral", ids[1]]
    for to, v, d in tx.get("pay", []): a += ["--tx-out", f"{own if to == 'lock' else addr(to)}+{show(v)}"] + (["--tx-out-inline-datum-file", put(f"d{len(a)}", d)] if d else [])
    a += ["--tx-out", f"{addr('dave')}+{show(back)}"]
    for s in tx.get("signed", ["dave"]): a += ["--required-signer-hash", key(s)]
    if "frm" in tx: a += ["--invalid-before", tx["frm"]]
    if "until" in tx: a += ["--invalid-hereafter", tx["until"]]
    a += ["--fee", 300000, "--protocol-params-file", T / "pp.json", "--out-file", T / "tx.raw"]
    e, o = cli(*a)
    if e: return "build: " + o
    e, o = cli("transaction", "sign", "--tx-body-file", T / "tx.raw", "--signing-key-file", signer(), "--testnet-magic", 1, "--out-file", T / "tx.signed")
    if e: return "sign: " + o
    e, o = cli("transaction", "calculate-plutus-script-cost", "offline", "--start-time-posix", ZERO, "--unsafe-extend-safe-zone", "--era-history-file", T / "era.json", "--utxo-file", T / "utxo.json", "--protocol-params-file", T / "pp.json", "--tx-file", T / "tx.signed")
    if e: return "refused: " + (re.search(r"Script evaluation error:.{0,300}", o, re.S) or re.search(r"(?s).{0,500}", o)).group(0)
    r = json.loads(o[o.index("["):]); x = r[0]["executionUnits"]; return x["memory"], x["steps"], len(bytes.fromhex(json.loads((T / "tx.signed").read_text())["cborHex"]))
def put(n, d): f = T / f"{n}.json"; f.write_text(json.dumps(d)); return f
def signer():
    k = T / "k.skey"
    if not k.exists(): cli("address", "key-gen", "--signing-key-file", k, "--verification-key-file", T / "k.vkey")   # a throwaway key, made and forgotten here
    return k
def cborhex(d):
    head = lambda m, n: bytes([m << 5 | n]) if n < 24 else bytes([m << 5 | 24, n]) if n < 256 else bytes([m << 5 | 25]) + n.to_bytes(2, "big") if n < 65536 else bytes([m << 5 | 26]) + n.to_bytes(4, "big") if n < 2**32 else bytes([m << 5 | 27]) + n.to_bytes(8, "big")
    def go(x):
        if "int" in x: return head(0, x["int"]) if x["int"] >= 0 else head(1, -1 - x["int"])
        if "bytes" in x: return head(2, len(x["bytes"]) // 2) + bytes.fromhex(x["bytes"])
        ls = lambda v: b"\x9f" + b"".join(map(go, v)) + b"\xff" if v else b"\x80"
        if "list" in x: return ls(x["list"])
        return head(6, 121 + x["constructor"]) + ls(x["fields"])
    return go(d).hex()
I = lambda n: {"int": n}; B = lambda h: {"bytes": h}; L = lambda *x: {"list": list(x)}; C = lambda t, *f: {"constructor": t, "fields": list(f)}; K = lambda n: B(key(n)); A = lambda n: C(0, C(0, K(n)), C(0, C(0, C(0, K(f"{n}'s stake")))))
word = lambda w: w.encode().hex(); M = 10**6; coin = key("token coin")
TX = {
    "secret": [dict(lock=dict(ada=n * M), datum=B(hashlib.sha256(w.encode()).hexdigest()), do=B(word(w))) for w, n in (("open sesame", 100), ("ada", 7000))],
    "owner": [dict(lock=dict(ada=100 * M), datum=K("alice"), signed=s) for s in (["alice"], ["alice", "dave"])],
    "time-lock": [dict(lock=dict(ada=100 * M), datum=C(0, K("alice"), I((ZERO + 1000) * 1000)), signed=["alice"], **x) for x in (dict(frm=1060), dict(frm=4600, until=8200))],
    "two-of-three": [dict(lock=dict(ada=100 * M), datum=L(K("alice"), K("bob"), K("carol")), signed=s) for s in (["alice", "bob"], ["bob", "carol"], ["alice", "carol"])],
    "shop": [dict(lock=dict(ada=2 * M, tokens=dict(coin=1)), datum=C(0, A("alice"), I(50 * M)), pay=[(a, dict(ada=n * M), None) for a, n in p]) for p in ([("alice", 50)], [("carol", 5), ("alice", 50)])],
    "swap": [dict(lock=dict(ada=100 * M), datum=C(0, A("alice"), B(coin), B(word("token")), I(5)), pay=[("alice", dict(ada=2 * M, tokens=t), None)]) for t in (dict(coin=5), dict(coin=5, gold=1))],
    "counter": [dict(lock=dict(ada=10 * M), datum=I(n), pay=[("lock", dict(ada=10 * M), I(n + 1))]) for n in (0, 41)],
}
if __name__ == "__main__":
    n = sys.argv[1]
    for f in sys.argv[2:]:
        hx = tohex.tohex(Path(f).read_text()) if f.endswith(".src") else Path(f).read_text().strip(); rs = [run(hx, t) for t in TX[n]]
        if all(isinstance(r, tuple) for r in rs): m = round(sum(r[0] for r in rs) / len(rs)); c = round(sum(r[1] for r in rs) / len(rs)); print(f"{n} {Path(f).name}: node {m} mem {c} cpu, {len(hx) // 2} bytes, price {-(-(len(hx) // 2 * 44 + m * .0577 + c * .0000721) // 1):.0f}  {rs}")
        else: print(f"{n} {Path(f).name}: {rs}")
