/cheaper 4 in Brainfuck
5859010100299375400357b09119191924d326eb0d5d0c9baa00491abd84804130010014c00400444465200b3001001111499b8f375c00a6eb800b20033003003c8024c0180188020dd649baa3574326eaa40064ae8557b092ba11

Credit to iamwilco for the two-pass signer scan. This version unpacks both key hashes and compares every byte directly. The second pass starts on the remaining signers, so it needs two distinct signatures. The ledger purpose selects the datum option and a missing datum fails. Prototyped in a small Forth dialect and ported to standalone Brainfuck with Codex. The Brainfuck build passed all 20,003 checks locally at 5,116 lovelace.

<details><summary>Brainfuck source and build</summary>

Run with a standard Brainfuck interpreter using binary stdout, no input and an initially zero tape. Hex encode the output with `xxd -p -c 256`. The annotated sections construct the Plutus V3 term in prefix order. Each v number is a De Bruijn index. The final loop packs the fields into bytes by doubling the accumulator and adding the next bit.

```brainfuck
Two of Three   Brainfuck Flat assembler   binary stdout
Tape marks zero with one and one with two
Reserve space for the accumulator  >>>
CBOR bytes     +>++>+>++>++>+>+>+>+>++>+>++>++>+>+>++>
Plutus version +>+>+>+>+>+>+>++>+>+>+>+>+>+>+>++>+>+>+>+>+>+>+>+>

Read the ledger transaction and the remaining context
fn             +>+>++>+>
case           ++>+>+>++>
case           ++>+>+>++>
app            +>+>++>++>
unConstr       +>++>++>++>+>++>+>++>+>++>+>
v1             +>+>+>+>+>+>+>+>+>+>+>++>
arm            ++>
force          +>++>+>++>
drop           +>++>++>++>++>+>++>++>+>+>+>
end            +>
arm            ++>
fn             +>+>++>+>
fn             +>+>++>+>

Bind the three keys and the signer loop then require two hits
app            +>+>++>++>
fn             +>+>++>+>
app            +>+>++>++>
fn             +>+>++>+>
app            +>+>++>++>
fn             +>+>++>+>
unit           +>++>+>+>++>+>+>++>++>+>
case           ++>+>+>++>
case           ++>+>+>++>
app            +>+>++>++>
unList         +>++>++>++>+>++>+>++>++>+>+>
app            +>+>++>++>
force          +>++>+>++>
head           +>++>++>++>+>++>+>+>+>+>++>
case           ++>+>+>++>
app            +>+>++>++>
unConstr       +>++>++>++>+>++>+>++>+>++>+>
v4             +>+>+>+>+>+>+>+>+>++>+>+>
arm            ++>
fn             +>+>++>+>
app            +>+>++>++>
force          +>++>+>++>
drop           +>++>++>++>++>+>++>++>+>+>+>
eight          +>++>+>+>++>+>+>+>+>+>+>+>+>++>+>+>+>+>
end            +>
arm            ++>
app            +>+>++>++>
v1             +>+>+>+>+>+>+>+>+>+>+>++>
v1             +>+>+>+>+>+>+>+>+>+>+>++>
end            +>
arm            ++>
app            +>+>++>++>
v1             +>+>+>+>+>+>+>+>+>+>+>++>
v1             +>+>+>+>+>+>+>+>+>+>+>++>
end            +>

Outer loop consumes one distinct ledger signer and scans the keys
fn             +>+>++>+>
fn             +>+>++>+>
fn             +>+>++>+>
app            +>+>++>++>
fn             +>+>++>+>
case           ++>+>+>++>
v5             +>+>+>+>+>+>+>+>+>++>+>++>
arm            ++>
app            +>+>++>++>
v1             +>+>+>+>+>+>+>+>+>+>+>++>
v1             +>+>+>+>+>+>+>+>+>+>+>++>
end            +>

Compare entire key hashes directly as bytes
fn             +>+>++>+>
fn             +>+>++>+>
fn             +>+>++>+>
case           ++>+>+>++>
app            +>+>++>++>
app            +>+>++>++>
eqBytes        +>++>++>++>+>+>+>++>++>++>++>
app            +>+>++>++>
unBytes        +>++>++>++>+>++>+>++>++>++>+>
v5             +>+>+>+>+>+>+>+>+>++>+>++>
app            +>+>++>++>
unBytes        +>++>++>++>+>++>+>++>++>++>+>
v2             +>+>+>+>+>+>+>+>+>+>++>+>

Try another key or signer on mismatch and return unused signers on success
arm            ++>
case           ++>+>+>++>
v1             +>+>+>+>+>+>+>+>+>+>+>++>
arm            ++>
app            +>+>++>++>
v3             +>+>+>+>+>+>+>+>+>+>++>++>
v3             +>+>+>+>+>+>+>+>+>+>++>++>
arm            ++>
case           ++>+>+>++>
v4             +>+>+>+>+>+>+>+>+>++>+>+>
arm            ++>
app            +>+>++>++>
v6             +>+>+>+>+>+>+>+>+>++>++>+>
v6             +>+>+>+>+>+>+>+>+>++>++>+>
end            +>
end            +>
arm            ++>
v4             +>+>+>+>+>+>+>+>+>++>+>+>
end            +>

Require a spending datum and unpack all keys
app            +>+>++>++>
unList         +>++>++>++>+>++>+>++>++>+>+>
case           ++>+>+>++>
app            +>+>++>++>
unConstr       +>++>++>++>+>++>+>++>+>++>+>
app            +>+>++>++>
force          +>++>+>++>
head           +>++>++>++>+>++>+>+>+>+>++>
case           ++>+>+>++>
app            +>+>++>++>
unConstr       +>++>++>++>+>++>+>++>+>++>+>
case           ++>+>+>++>
v1             +>+>+>+>+>+>+>+>+>+>+>++>
arm            ++>
fn             +>+>++>+>
force          +>++>+>++>
head           +>++>++>++>+>++>+>+>+>+>++>
end            +>
arm            ++>
force          +>++>+>++>
drop           +>++>++>++>++>+>++>++>+>+>+>
end            +>
arm            ++>
fn             +>+>++>+>
force          +>++>+>++>
head           +>++>++>++>+>++>+>+>+>+>++>
end            +>
end            +>
Flat padding   +>++>

Rewind to first mark   <[<]>
Pack eight marks per pass using Horner arithmetic
[
  -[<+>-]<[->++<]>>
  -[<+>-]<[->++<]>>
  -[<+>-]<[->++<]>>
  -[<+>-]<[->++<]>>
  -[<+>-]<[->++<]>>
  -[<+>-]<[->++<]>>
  -[<+>-]<[->++<]>>
  -[<+>-]<.[-]>>
]

```
</details>
