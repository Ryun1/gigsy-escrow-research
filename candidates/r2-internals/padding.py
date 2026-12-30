"""Does the judge's decoder give any slack that flat's own rules do not? Prints which malformed endings and encodings it runs."""
import json, subprocess, sys
from pathlib import Path
H = Path(__file__).resolve().parent
V = "00000001" "00000001" "00000000"; LAM = "0010"; APP = "0011"; UNIT = "0100" "1" "0011" "0"
body = V + LAM + APP + LAM + UNIT + UNIT      # (\ x [(\ y unit) unit]), 56 bits
assert len(body) % 8 == 0
def hx(b, junk=b""):
    b += "0" * (-len(b) % 8); r = int(b, 2).to_bytes(len(b) // 8, "big") + junk; return (bytes([0x40 + len(r)]) + r).hex()
T = {"canonical": hx(body + "00000001"), "no-filler": hx(body), "zero-filler": hx(body + "00000000"), "filler-early-one": hx(body + "10000000"), "trailing-byte": hx(body + "00000001", b"\0"),
     "long-varint": hx("10000001" "00000000" "00000001" "00000000" + LAM + APP + LAM + UNIT + UNIT + "00000001"),
     "version-1.2.0": hx("00000001" "00000010" "00000000" + LAM + APP + LAM + UNIT + UNIT + "00000001"),
     "open-var": hx(V + LAM + APP + LAM + UNIT + "0000" "00000101" + "1".rjust(6, "0")), "var-0": hx(V + LAM + APP + LAM + UNIT + "0000" "00000000" + "1".rjust(6, "0")),
     "builtin-101": hx(V + LAM + APP + LAM + UNIT + "0111" + format(101, "07b") + "0000001"), "unused-open-in-branch": hx(V + LAM + "1001" + UNIT[:0] + "0100" "1" "0100" "0" "0" + "1" + UNIT + "1" + "0000" "00000101" + "0" + "1")}
out = subprocess.run(["node", str(H / "vm.mjs")], input="".join(f"{k} {v} 00\n" for k, v in T.items()), capture_output=True, text=True).stdout
for l in out.splitlines(): n, ok, m, c, e = json.loads(l); print(f"{n:24}{'runs' if ok else 'refused':10}{e[:150]}")
