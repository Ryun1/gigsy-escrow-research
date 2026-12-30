"""mkref.py: write every variant's reference as a small edit of Round 1's escrow.ak, compile it with the pinned aiken, save ref-*.hex."""
import json, os, shutil, subprocess
from pathlib import Path
R = Path(__file__).resolve().parents[2]; SRC = (R / "third_party/Gigsy/bounty/bounty/validators/escrow.ak").read_text()
SRC = SRC[:SRC.index("// ===========================================================================\n// Tests")]
def ed(s, *pairs):
    for a, b in pairs:
        assert s.count(a) == 1, a; s = s.replace(a, b)
    return s
COUNT = """    let script_inputs = list.count(
      tx.inputs,
      fn(input) { input.output.address.payment_credential == own_credential },
    )

"""
ONE = ("    and {\n      script_inputs == 1,", "    and {\n      list.length(tx.redeemers) == 1,\n      script_inputs == 1,")
ANY = ("fn(input) { input.output.address.payment_credential == own_credential }", """fn(input) {
        when input.output.address.payment_credential is {
          Script(_) -> True
          VerificationKey(_) -> False
        }
      }""")
NOCRED = ("    let own_credential = own_input.output.address.payment_credential\n", "")
PAY = "output.address == winner && assets.lovelace_of(output.value) >= locked"
TAG = (PAY, PAY + " && output.datum == InlineDatum(tag)")
TAGLET = ("    let own_credential", "    let tag: Data = own_ref\n    let own_credential")
IMP = ("  Input, NoDatum, Output,", "  InlineDatum, Input, Output,"); IMP0 = ("  Input, NoDatum, Output,", "  Input, Output,")
IMP1 = ("  placeholder,\n", ""); 
LOCKED = ("    let locked = assets.lovelace_of(own_input.output.value)", "    let locked = assets.flatten(own_input.output.value)")
FULL = (PAY, """output.address == winner && list.all(
                  locked,
                  fn(asset) {
                    let (policy, name, amount) = asset
                    assets.quantity_of(output.value, policy, name) >= amount
                  },
                )""")
LOCKEDV = ("    let locked = assets.lovelace_of(own_input.output.value)", "    let locked = own_input.output.value")
EQV = (PAY, "output.address == winner && output.value == locked"); NOASSETS = ("use cardano/assets\n", "")
NOTSELF = "            winner.payment_credential != VerificationKey(creator),"
HASH = (NOTSELF, """            when winner.payment_credential is {
              VerificationKey(hash) -> hash != creator
              Script(hash) -> hash != creator
            },""")
KEY = ("        Award { winner } -> and {\n" + NOTSELF, """        Award { winner } -> {
          expect VerificationKey(hash) = winner.payment_credential
          and {
            hash != creator,""")
KEYEND = ("              },\n            ),\n          }\n        Refund", "              },\n            ),\n          }\n        }\n        Refund")
SC = ("Address, Script, VerificationKey", "Address, VerificationKey")
V = {
 "e/ref-E": ed(SRC, HASH, IMP0, IMP1),
 "f/ref-F": ed(SRC, KEY, KEYEND, SC, IMP0, IMP1),
 "e/ref-EA": ed(SRC, ONE, HASH, IMP0, IMP1),
 "f/ref-FA": ed(SRC, ONE, KEY, KEYEND, SC, IMP0, IMP1),
 "e/ref-EB": ed(SRC, ANY, NOCRED, HASH, IMP0, IMP1),
 "f/ref-FB": ed(SRC, ANY, NOCRED, KEY, KEYEND, IMP0, IMP1),
 "e/ref-EC": ed(SRC, TAGLET, TAG, HASH, IMP, IMP1),
 "f/ref-FC": ed(SRC, TAGLET, TAG, KEY, KEYEND, SC, IMP, IMP1),
 "a/ref-A": ed(SRC, ONE, IMP0, IMP1),
 "b/ref-B": ed(SRC, ANY, NOCRED, IMP0, IMP1),
 "e/ref-ED": ed(SRC, ONE, HASH, LOCKED, FULL, IMP0, IMP1),
 "f/ref-FD": ed(SRC, ONE, KEY, KEYEND, SC, LOCKED, FULL, IMP0, IMP1),
 "e/ref-EV": ed(SRC, HASH, LOCKED, FULL, IMP0, IMP1),
 "f/ref-FV": ed(SRC, KEY, KEYEND, SC, LOCKED, FULL, IMP0, IMP1),
 "e/ref-EG": ed(SRC, (NOTSELF, HASH[1] + "\n            winner.payment_credential != own_credential,"), IMP0, IMP1),
 "d/ref-DQ": ed(SRC, ONE, LOCKEDV, EQV, IMP0, IMP1, NOASSETS),
 "e/ref-EQ": ed(SRC, HASH, LOCKEDV, EQV, IMP0, IMP1, NOASSETS),
 "f/ref-FQ": ed(SRC, KEY, KEYEND, SC, LOCKEDV, EQV, IMP0, IMP1, NOASSETS),
 "c/ref-C": ed(SRC, TAGLET, TAG, IMP, IMP1),
 "c/ref-C-nocount": ed(SRC, ("    let own_credential = own_input.output.address.payment_credential\n", "    let tag: Data = own_ref\n"), (COUNT, ""), ("      script_inputs == 1,\n", ""), TAG, IMP, IMP1),
 "d/ref-D": ed(SRC, ONE, LOCKED, FULL, IMP0, IMP1),
}
for k, s in V.items():
    v, name = k.split("/"); d = R / f"candidates/r2fix-{v}/ref"; dst = d.parent / f"{name}.ak"
    for f in (d / "validators").glob("*.ak"): f.unlink()
    (d / "validators/escrow.ak").write_text(s)
    pk = d / "build/packages"
    if not pk.exists(): shutil.copytree(R / "third_party/Gigsy/my-escrow/build/packages", pk)
    r = subprocess.run([R / "third_party/aiken-1.1.24/aiken", "build", str(d)], capture_output=True, text=True)
    if r.returncode: print(name, r.stderr[-3000:]); continue
    c = json.load(open(d / "plutus.json"))["validators"][0]["compiledCode"]
    dst.write_text(s); (d.parent / f"{name}.hex").write_text(c + "\n"); print(name, len(c) // 2, "bytes")
