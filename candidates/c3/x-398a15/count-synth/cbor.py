class Unsupported(Exception): pass
def D(k, v): return (k, v)
def uncbor(b):
    p = 0
    def num(a):
        nonlocal p
        if a < 24: return a
        n = 1 << a - 24; p += n; return int.from_bytes(b[p - n:p], "big")
    def go():
        nonlocal p
        m, a = b[p] >> 5, b[p] & 31; p += 1
        def many(n):
            nonlocal p
            if a != 31: return [go() for _ in range(n)]
            r = []
            while b[p] != 255: r.append(go())
            p += 1; return r
        if m == 2:
            if a == 31: return D("B", b"".join(x[1] for x in many(0)))
            n = num(a); p += n; return D("B", b[p - n:p])
        n = 0 if a == 31 else num(a)
        if m == 0: return D("I", n)
        if m == 1: return D("I", -1 - n)
        if m == 4: return D("L", many(n))
        if m == 5: x = many(2 * n); return D("M", list(zip(x[0::2], x[1::2])))
        if m == 6:
            x = go()
            if n in (2, 3): i = int.from_bytes(x[1], "big"); return D("I", i if n == 2 else -1 - i)
            if n == 102: return D("C", (x[1][0][1], x[1][1][1]))
            return D("C", (n - 121 if n < 128 else n - 1280 + 7, x[1]))
        raise Unsupported(f"CBOR major type {m}")
    r = go()
    if p != len(b): raise ValueError("bytes left over after a Data value")
    return r

