/cheaper 1 in HolyC

582a010100299357446aae78dd5000c88cdc79b92375c0046eba4dd51aba1937546ae84006af61257425a931

The Secret, assembled bit by bit in HolyC, the language of TempleOS. `Secret.HC` writes the contract's Flat encoding into a buffer and prints it as hex, with no libraries.

Its output was checked by building the same source as C, with HolyC's type names mapped and `()` added to the bare calls. It hasn't been run on TempleOS itself yet.

<details><summary>Secret.HC</summary>

```c
// Secret.HC: The Secret for Cardano (Plutus V3), assembled in HolyC.
// #include it. It prints the contract as hex: no libraries, no other tools.
// The lock opens when sha2_256(redeemer) is the datum, and only for a spend.

U8 code[256];
I64 bits = 0;

U0 Put(I64 val, I64 width)
{ // Append width bits of val, highest first.
  I64 i;
  for (i = width - 1; i >= 0; i--) {
    if ((val >> i) & 1)
      code[bits >> 3] |= 1 << (7 - (bits & 7));
    bits++;
  }
}

// The terms of Untyped Plutus Core, in its Flat encoding.
U0 Var(I64 depth) { Put(0, 4); Put(depth, 8); } // 1 is the nearest binder
U0 Lam()          { Put(2, 4); }
U0 App()          { Put(3, 4); }                // then the function, then its argument
U0 Con()          { Put(1, 1); }                // one more branch
U0 Nil()          { Put(0, 1); }                // no more branches
U0 Err()          { Put(6, 4); }
U0 Case()         { Put(9, 4); }                // then the value, then its branches
U0 Unit()         { Put(4, 4); Put(0x26, 6); }
U0 Fun(I64 id)    { Put(7, 4); Put(id, 7); }
U0 Force()        { Put(5, 4); }
U0 Poly(I64 id)   { Force; Fun(id); }          // for a function that takes any type

#define EQUALS_BYTES  15
#define SHA2_256      18
#define SND_PAIR      30
#define HEAD_LIST     33
#define TAIL_LIST     34
#define UN_CONSTR     42
#define UN_BYTES      46
#define DROP_LIST     88

U0 Secret()
{
  Lam;                                             // \ctx
  Case;                                            // is it the word?
    Case;                                          // [redeemer, info]
      App; Poly(TAIL_LIST);                         //   the context without its transaction
      App; Force; Poly(SND_PAIR);
      App; Fun(UN_CONSTR); Var(1);
    Con; Lam; Lam;                                 // \redeemer \rest
      App; App; Fun(EQUALS_BYTES);
        App; Fun(SHA2_256);                        // sha2_256(redeemer)
        App; Fun(UN_BYTES); Var(2);
        App; Fun(UN_BYTES);                        // the datum
        Case;
          App; Fun(UN_CONSTR);                     //   Some(datum)
          App; Poly(HEAD_LIST);
          Case;                                    //   info's fields, dropped by its own tag:
            App; Fun(UN_CONSTR);                   //   only a spend has the datum there
            App; Poly(HEAD_LIST); Var(1);
          Con; Poly(DROP_LIST);
          Nil;
        Con; Lam; Poly(HEAD_LIST);
        Nil;
    Nil;
  Con; Err;                                        // False: stays shut
  Con; Unit;                                       // True: opens
  Nil;
}

U0 Hex(I64 byte)
{
  U8 *digit = "0123456789abcdef";
  Print("%c%c", digit[(byte >> 4) & 15], digit[byte & 15]);
}

U0 Main()
{
  I64 i, size;
  Put(1, 8); Put(1, 8); Put(0, 8);                 // UPLC 1.1.0
  Secret;
  Put(1, 8 - (bits & 7));                          // fill the last byte: 0..01
  size = bits >> 3;
  Hex(0x58); Hex(size);                            // CBOR: a byte string, 24 to 255 long
  for (i = 0; i < size; i++)
    Hex(code[i]);
  Print("\n");
}

Main;
```

</details>
