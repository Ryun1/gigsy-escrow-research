"""CBOR of Data, enough for amounts and addresses (64-byte strings and big integers not split)."""
def h(n, m):
    if n < 24: return bytes([m << 5 | n])
    for i, s in enumerate((1, 2, 4, 8)):
        if n < 1 << 8 * s: return bytes([m << 5 | 24 + i]) + n.to_bytes(s, "big")
    raise NotImplementedError("big integer")
def enc(d):
    k, v = d
    if k == "I": return h(v, 0) if v >= 0 else h(-1 - v, 1)
    if k == "B": return h(len(v), 2) + v
    if k == "M": return h(len(v), 5) + b"".join(enc(a) + enc(b) for a, b in v)
    if k == "L": return b"\x9f" + b"".join(map(enc, v)) + b"\xff" if v else b"\x80"
    return b"\xd8" + bytes([121 + v[0]]) + enc(("L", v[1]))
