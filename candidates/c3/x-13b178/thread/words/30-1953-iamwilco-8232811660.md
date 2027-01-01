/cheaper 4 in AWK

5859010100299375400357b09119191924d326eb0d5d0c9baa00491abd84804130010014c00400444465200b3001001111499b8f375c0046eb801720033003003c8024c0180188020dd649baa3574326eaa40064ae8557b092ba11

Compiled directly with 1977 POSIX `awk` (`awk -f two_of_three.awk`, zero external tools). Real recursive-descent S-expression UPLC parser -> lexical De Bruijn resolver -> PV11 Flat bit-packer -> CBOR framer. Eta-reduced two-pass signer tail finder comparing `equalsByteString(unBData(k), unBData(s))`. Official local judge: **5,116 lovelace** (91 B, 14,992 mem, 3,416,020 cpu, 20,003/20,003).

<details>
<summary>Pure AWK Plutus V3 compiler (awk -f two_of_three.awk)</summary>

```awk
# Pure 1977 POSIX AWK -> Plutus V3 (PV11) UPLC/Flat/CBOR compiler
# Run: awk -f two_of_three.awk
# Zero external tools. Parses named-variable S-expression UPLC, resolves lexical De Bruijn
# indices, encodes PV11 Flat bitstreams + 0*1 filler padding, and wraps in CBOR 58<len>.

function init_builtins() {
  BI["EqualsByteString"] = 15
  BI["HeadList"]         = 33
  BI["UnConstrData"]     = 42
  BI["UnListData"]       = 44
  BI["UnBData"]          = 46
  BI["DropList"]         = 88
}

function to_bits(v, w,    s, i) {
  s = ""
  for (i = w - 1; i >= 0; i--) {
    s = s ((int(v / (2 ^ i)) % 2) ? "1" : "0")
  }
  return s
}

function emit_vlq(n,    s, chunk) {
  s = ""
  do {
    chunk = n % 128
    n = int(n / 128)
    s = s (n > 0 ? "1" : "0") to_bits(chunk, 7)
  } while (n > 0)
  return s
}

function emit_int(k) {
  return "0100100000" emit_vlq(k >= 0 ? 2 * k : -2 * k - 1)
}

function tokenize(src,    i, c, tok) {
  ntok = 0
  gsub(/;[^\n]*/, "", src)
  gsub(/\(/, " ( ", src)
  gsub(/\)/, " ) ", src)
  gsub(/^[ \t\r\n]+|[ \t\r\n]+$/, "", src)
  ntok = split(src, TOK, /[ \t\r\n]+/)
  pos = 1
}

function lookup(name, env,    d) {
  for (d = env; d >= 1; d--) {
    if (ENV[d] == name) return env - d + 1
  }
  printf "Unbound variable: %s\n", name > "/dev/stderr"
  exit 1
}

function compile_term(env,    t, head, v, out) {
  t = TOK[pos++]
  if (t != "(") {
    if (t == "unit") return "0100100110"
    if (t == "error") return "0110"
    if (t ~ /^-?[0-9]+$/) return emit_int(t + 0)
    return "0000" emit_vlq(lookup(t, env))
  }
  head = TOK[pos++]
  if (head == "lam") {
    v = TOK[pos++]
    ENV[env + 1] = v
    out = "0010" compile_term(env + 1)
    pos++ # ')'
    return out
  }
  if (head == "app") {
    out = "0011" compile_term(env) compile_term(env)
    pos++ # ')'
    return out
  }
  if (head == "force") {
    out = "0101" compile_term(env)
    pos++ # ')'
    return out
  }
  if (head == "bi") {
    v = TOK[pos++]
    if (!(v in BI)) { printf "Unknown builtin: %s\n", v > "/dev/stderr"; exit 1 }
    pos++ # ')'
    return "0111" to_bits(BI[v], 7)
  }
  if (head == "case") {
    out = "1001" compile_term(env)
    while (TOK[pos] != ")") {
      out = out "1" compile_term(env)
    }
    pos++ # ')'
    return out "0"
  }
  printf "Unknown form: %s\n", head > "/dev/stderr"
  exit 1
}

function flat_to_cbor_hex(bits,    pad, nbytes, i, b, j, hex) {
  # Prepend Plutus V3 version 1.1.0 (0x010100) + append Flat 0*1 filler
  bits = "000000010000000100000000" bits
  pad = (7 - (length(bits) % 8)) % 8
  for (i = 0; i < pad; i++) bits = bits "0"
  bits = bits "1"
  nbytes = length(bits) / 8
  hex = sprintf("58%02x", nbytes)
  for (i = 0; i < nbytes; i++) {
    b = 0
    for (j = 1; j <= 8; j++) {
      b = b * 2 + (substr(bits, i * 8 + j, 1) == "1" ? 1 : 0)
    }
    hex = hex sprintf("%02x", b)
  }
  return hex
}

BEGIN {
  init_builtins()
  # Validator: 4-two-of-three (91 B, 14,992 mem, 3,416,020 cpu -> 5,116 lovelace)
  # Eta-reduced two-pass signer tail finder using equalsByteString(unBData(k), unBData(s)).
  prog = \
    "(lam ctx " \
      "(case (case (app (bi UnConstrData) ctx) (force (bi DropList))) " \
        "(lam tx (lam ct " \
          "(app (lam ks " \
            "(app (lam o " \
              "(app (lam _done unit) " \
                "(case (case (app (bi UnListData) (app (force (bi HeadList)) " \
                  "(case (app (bi UnConstrData) tx) (lam _t (app (force (bi DropList)) 8))))) " \
                  "(app o o)) (app o o)))) " \
              "(lam o (lam s (lam st " \
                "(app (lam i (case ks (app i i))) " \
                  "(lam i (lam k (lam kt " \
                    "(case (app (app (bi EqualsByteString) (app (bi UnBData) k)) (app (bi UnBData) s)) " \
                      "(case kt (app i i) (case st (app o o))) " \
                      "st)))))))))) " \
            "(app (bi UnListData) " \
              "(case (app (bi UnConstrData) " \
                "(app (force (bi HeadList)) " \
                  "(case (app (bi UnConstrData) (case ct (lam _h (force (bi HeadList))))) " \
                    "(force (bi DropList))))) " \
                "(lam _h (force (bi HeadList))))))))))"

  tokenize(prog)
  print flat_to_cbor_hex(compile_term(0))
}
```

</details>
