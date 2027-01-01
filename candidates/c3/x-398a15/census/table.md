# Every builtin that can stand as a branch of `case` or as a hit handler

Made by `census.py`: 101 builtins, 0 to n-1 arguments given first (g1, g2, ..), against what can wait: a list's cell (h, t), a record's (tag, fields), a map's cell (entry, rest), an entry's (key, value), or one Data, list or function; then up to two more (l2, l3, d2, k). A builtin that isn't here is refused by type whatever waits. 'picks' means the value chosen is then applied to what still waits, so it has to be a function there. Bits leave out the arguments given (each costs 4 and itself; 12 more if it's a name, already counted here). Rows that would only apply a constant to something are left out: they always fail.

| Builtin | Given | Bits | What waits | Computes | Fails on |
|---|---|---|---|---|---|
| ifThenElse | 1 | 31 | DL | h if g1, else t |  |
| ifThenElse | 1 | 31 | IL | tag if g1, else fields |  |
| ifThenElse | 1 | 31 | EM | entry if g1, else rest |  |
| ifThenElse | 1 | 31 | DD | key if g1, else value |  |
| ifThenElse | 1 | 31 | D | d if g1, else ? |  |
| ifThenElse | 1 | 31 | DF | d if g1, else k |  |
| ifThenElse | 1 | 31 | L | l if g1, else ? |  |
| ifThenElse | 1 | 31 | LL | l if g1, else l2 |  |
| ifThenElse | 1 | 31 | LF | l if g1, else k |  |
| ifThenElse | 1 | 31 | LD | l if g1, else d2 |  |
| ifThenElse | 1 | 31 | F | k if g1, else ? |  |
| ifThenElse | 1 | 31 | FL | k if g1, else l2 |  |
| ifThenElse | 1 | 31 | FF | k if g1, else k |  |
| ifThenElse | 1 | 31 | FD | k if g1, else d2 |  |
| ifThenElse | 2 | 47 | DL | (g2 if g1, else h) applied to t |  |
| ifThenElse | 2 | 47 | DLL | (g2 if g1, else h) applied to t, l2 |  |
| ifThenElse | 2 | 47 | DLF | (g2 if g1, else h) applied to t, k |  |
| ifThenElse | 2 | 47 | DLD | (g2 if g1, else h) applied to t, d2 |  |
| ifThenElse | 2 | 47 | DLLL | (g2 if g1, else h) applied to t, l2, l3 |  |
| ifThenElse | 2 | 47 | IL | (g2 if g1, else tag) applied to fields |  |
| ifThenElse | 2 | 47 | ILL | (g2 if g1, else tag) applied to fields, l2 |  |
| ifThenElse | 2 | 47 | ILF | (g2 if g1, else tag) applied to fields, k |  |
| ifThenElse | 2 | 47 | ILD | (g2 if g1, else tag) applied to fields, d2 |  |
| ifThenElse | 2 | 47 | ILLL | (g2 if g1, else tag) applied to fields, l2, l3 |  |
| ifThenElse | 2 | 47 | EM | (g2 if g1, else entry) applied to rest |  |
| ifThenElse | 2 | 47 | EML | (g2 if g1, else entry) applied to rest, l2 |  |
| ifThenElse | 2 | 47 | EMF | (g2 if g1, else entry) applied to rest, k |  |
| ifThenElse | 2 | 47 | EMD | (g2 if g1, else entry) applied to rest, d2 |  |
| ifThenElse | 2 | 47 | EMLL | (g2 if g1, else entry) applied to rest, l2, l3 |  |
| ifThenElse | 2 | 47 | DD | (g2 if g1, else key) applied to value |  |
| ifThenElse | 2 | 47 | DDL | (g2 if g1, else key) applied to value, l2 |  |
| ifThenElse | 2 | 47 | DDF | (g2 if g1, else key) applied to value, k |  |
| ifThenElse | 2 | 47 | DDD | (g2 if g1, else key) applied to value, d2 |  |
| ifThenElse | 2 | 47 | DDLL | (g2 if g1, else key) applied to value, l2, l3 |  |
| ifThenElse | 2 | 47 | D | g2 if g1, else d |  |
| ifThenElse | 2 | 47 | DF | (g2 if g1, else d) applied to k |  |
| ifThenElse | 2 | 47 | L | g2 if g1, else l |  |
| ifThenElse | 2 | 47 | LL | (g2 if g1, else l) applied to l2 |  |
| ifThenElse | 2 | 47 | LF | (g2 if g1, else l) applied to k |  |
| ifThenElse | 2 | 47 | LD | (g2 if g1, else l) applied to d2 |  |
| ifThenElse | 2 | 47 | F | g2 if g1, else k |  |
| ifThenElse | 2 | 47 | FL | (g2 if g1, else k) applied to l2 |  |
| ifThenElse | 2 | 47 | FF | (g2 if g1, else k) applied to k |  |
| ifThenElse | 2 | 47 | FD | (g2 if g1, else k) applied to d2 |  |
| chooseUnit | 1 | 31 | D | d |  |
| chooseUnit | 1 | 31 | L | l |  |
| chooseUnit | 1 | 31 | F | k |  |
| chooseUnit | 1 | 31 | FL | (k) applied to l2 |  |
| chooseUnit | 1 | 31 | FF | (k) applied to k |  |
| chooseUnit | 1 | 31 | FD | (k) applied to d2 |  |
| trace | 1 | 31 | D | d |  |
| trace | 1 | 31 | L | l |  |
| trace | 1 | 31 | F | k |  |
| trace | 1 | 31 | FL | (k) applied to l2 |  |
| trace | 1 | 31 | FF | (k) applied to k |  |
| trace | 1 | 31 | FD | (k) applied to d2 |  |
| chooseList | 0 | 19 | L | ? if l is [], else ? |  |
| chooseList | 0 | 19 | LL | l2 if l is [], else ? |  |
| chooseList | 0 | 19 | LF | k if l is [], else ? |  |
| chooseList | 0 | 19 | LD | d2 if l is [], else ? |  |
| chooseList | 1 | 35 | DL | h if g1 is [], else t |  |
| chooseList | 1 | 35 | IL | tag if g1 is [], else fields |  |
| chooseList | 1 | 35 | EM | entry if g1 is [], else rest |  |
| chooseList | 1 | 35 | DD | key if g1 is [], else value |  |
| chooseList | 1 | 35 | D | d if g1 is [], else ? |  |
| chooseList | 1 | 35 | DF | d if g1 is [], else k |  |
| chooseList | 1 | 35 | L | l if g1 is [], else ? |  |
| chooseList | 1 | 35 | LL | l if g1 is [], else l2 |  |
| chooseList | 1 | 35 | LF | l if g1 is [], else k |  |
| chooseList | 1 | 35 | LD | l if g1 is [], else d2 |  |
| chooseList | 1 | 35 | F | k if g1 is [], else ? |  |
| chooseList | 1 | 35 | FL | k if g1 is [], else l2 |  |
| chooseList | 1 | 35 | FF | k if g1 is [], else k |  |
| chooseList | 1 | 35 | FD | k if g1 is [], else d2 |  |
| chooseList | 2 | 51 | DL | (g2 if g1 is [], else h) applied to t |  |
| chooseList | 2 | 51 | DLL | (g2 if g1 is [], else h) applied to t, l2 |  |
| chooseList | 2 | 51 | DLF | (g2 if g1 is [], else h) applied to t, k |  |
| chooseList | 2 | 51 | DLD | (g2 if g1 is [], else h) applied to t, d2 |  |
| chooseList | 2 | 51 | DLLL | (g2 if g1 is [], else h) applied to t, l2, l3 |  |
| chooseList | 2 | 51 | IL | (g2 if g1 is [], else tag) applied to fields |  |
| chooseList | 2 | 51 | ILL | (g2 if g1 is [], else tag) applied to fields, l2 |  |
| chooseList | 2 | 51 | ILF | (g2 if g1 is [], else tag) applied to fields, k |  |
| chooseList | 2 | 51 | ILD | (g2 if g1 is [], else tag) applied to fields, d2 |  |
| chooseList | 2 | 51 | ILLL | (g2 if g1 is [], else tag) applied to fields, l2, l3 |  |
| chooseList | 2 | 51 | EM | (g2 if g1 is [], else entry) applied to rest |  |
| chooseList | 2 | 51 | EML | (g2 if g1 is [], else entry) applied to rest, l2 |  |
| chooseList | 2 | 51 | EMF | (g2 if g1 is [], else entry) applied to rest, k |  |
| chooseList | 2 | 51 | EMD | (g2 if g1 is [], else entry) applied to rest, d2 |  |
| chooseList | 2 | 51 | EMLL | (g2 if g1 is [], else entry) applied to rest, l2, l3 |  |
| chooseList | 2 | 51 | DD | (g2 if g1 is [], else key) applied to value |  |
| chooseList | 2 | 51 | DDL | (g2 if g1 is [], else key) applied to value, l2 |  |
| chooseList | 2 | 51 | DDF | (g2 if g1 is [], else key) applied to value, k |  |
| chooseList | 2 | 51 | DDD | (g2 if g1 is [], else key) applied to value, d2 |  |
| chooseList | 2 | 51 | DDLL | (g2 if g1 is [], else key) applied to value, l2, l3 |  |
| chooseList | 2 | 51 | D | g2 if g1 is [], else d |  |
| chooseList | 2 | 51 | DF | (g2 if g1 is [], else d) applied to k |  |
| chooseList | 2 | 51 | L | g2 if g1 is [], else l |  |
| chooseList | 2 | 51 | LL | (g2 if g1 is [], else l) applied to l2 |  |
| chooseList | 2 | 51 | LF | (g2 if g1 is [], else l) applied to k |  |
| chooseList | 2 | 51 | LD | (g2 if g1 is [], else l) applied to d2 |  |
| chooseList | 2 | 51 | F | g2 if g1 is [], else k |  |
| chooseList | 2 | 51 | FL | (g2 if g1 is [], else k) applied to l2 |  |
| chooseList | 2 | 51 | FF | (g2 if g1 is [], else k) applied to k |  |
| chooseList | 2 | 51 | FD | (g2 if g1 is [], else k) applied to d2 |  |
| mkCons | 0 | 15 | DL | h put before t |  |
| mkCons | 0 | 15 | EM | entry put before rest |  |
| mkCons | 0 | 15 | D | d put before ? |  |
| mkCons | 1 | 31 | L | g1 put before l |  |
| headList | 0 | 15 | L | head of l | l = [] |
| tailList | 0 | 15 | L | tail of l | l = [] |
| nullList | 0 | 15 | L | is l [] |  |
| chooseData | 0 | 15 | D, DD, DDD, DDF, DDL, DDLL, DF, DL, DLD, DLF, DLL, DLLL | picks by the kind of its first argument: record, map, list, number, bytes | |
| chooseData | 1 | 31 | D, DD, DDD, DDF, DDL, DDLL, DF, DL, DLD, DLF, DLL, DLLL, EM, EMD, EMF, EML, EMLL, F, FD, FF, FL, IL, ILD, ILF, ILL, ILLL, L, LD, LF, LL | picks by the kind of its first argument: record, map, list, number, bytes | |
| chooseData | 2 | 47 | D, DD, DDD, DDF, DDL, DDLL, DF, DL, DLD, DLF, DLL, DLLL, EM, EMD, EMF, EML, EMLL, F, FD, FF, FL, IL, ILD, ILF, ILL, ILLL, L, LD, LF, LL | picks by the kind of its first argument: record, map, list, number, bytes | |
| chooseData | 3 | 63 | D, DD, DDD, DDF, DDL, DDLL, DF, DL, DLD, DLF, DLL, DLLL, EM, EMD, EMF, EML, EMLL, F, FD, FF, FL, IL, ILD, ILF, ILL, ILLL, L, LD, LF, LL | picks by the kind of its first argument: record, map, list, number, bytes | |
| chooseData | 4 | 79 | D, DD, DDD, DDF, DDL, DDLL, DF, DL, DLD, DLF, DLL, DLLL, EM, EMD, EMF, EML, EMLL, F, FD, FF, FL, IL, ILD, ILF, ILL, ILLL, L, LD, LF, LL | picks by the kind of its first argument: record, map, list, number, bytes | |
| chooseData | 5 | 95 | D, DD, DDD, DDF, DDL, DDLL, DF, DL, DLD, DLF, DLL, DLLL, EM, EMD, EMF, EML, EMLL, F, FD, FF, FL, IL, ILD, ILF, ILL, ILLL, L, LD, LF, LL | picks by the kind of its first argument: record, map, list, number, bytes | |
| constrData | 0 | 11 | IL | record with tag tag, fields fields |  |
| constrData | 1 | 27 | L | record with tag g1, fields l |  |
| listData | 0 | 11 | L | listData(l) |  |
| unConstrData | 0 | 11 | D | unConstrData(d) | d not a record |
| unMapData | 0 | 11 | D | unMapData(d) | d not a map |
| unListData | 0 | 11 | D | unListData(d) | d not a list |
| unIData | 0 | 11 | D | unIData(d) | d not a number |
| unBData | 0 | 11 | D | unBData(d) | d not bytes |
| equalsData | 0 | 11 | DD | key = value |  |
| equalsData | 0 | 11 | D | d = ? |  |
| equalsData | 1 | 27 | D | g1 = d |  |
| mkPairData | 0 | 11 | DD | pair (key, value) |  |
| mkPairData | 0 | 11 | D | pair (d, ?) |  |
| mkPairData | 1 | 27 | D | pair (g1, d) |  |
| serialiseData | 0 | 11 | D | serialiseData(d) |  |
| writeBits | 1 | 27 | L | writeBits(g1, l, ?) |  |
| dropList | 0 | 15 | IL | fields without its first tag |  |
| dropList | 1 | 31 | L | l without its first g1 |  |
| listToArray | 0 | 15 | L | l as an array |  |
| bls12_381_G1_multiScalarMul | 0 | 11 | L | bls12_381_G1_multiScalarMul(l, ?) |  |
| bls12_381_G1_multiScalarMul | 0 | 11 | LL | bls12_381_G1_multiScalarMul(l, l2) |  |
| bls12_381_G1_multiScalarMul | 1 | 27 | L | bls12_381_G1_multiScalarMul(g1, l) |  |
| g2_multiScalarMul | 0 | 11 | L | g2_multiScalarMul(l, ?) |  |
| g2_multiScalarMul | 0 | 11 | LL | g2_multiScalarMul(l, l2) |  |
| g2_multiScalarMul | 1 | 27 | L | g2_multiScalarMul(g1, l) |  |
| unValueData | 0 | 11 | D | unValueData(d) | d not a Value in ledger form |
