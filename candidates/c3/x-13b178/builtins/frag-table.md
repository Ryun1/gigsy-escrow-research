
**a >= b (ints in hand)**

| Net | Bits | Run | Way |
|---|---|---|---|
| 314 | 49 | 45 | ours: one branch |
| 759 | 103 | 193 | integerToByteString refuses a negative (Midgard's size check) |
| 1499 | 226 | 256 | insertCoin + valueContains on an empty Value |
| 584 | 88 | 100 | replicateByte refuses a negative (WRONG over 8192) |

**bytes equal**

| Net | Bits | Run | Way |
|---|---|---|---|
| 341 | 54 | 44 | ours: equalsByteString |
| 520 | 79 | 86 | xor, count the bits (CIP-123 Hamming distance) |
| 758 | 116 | 120 | xor, first set bit is -1 (Plutus NQueens benchmark) |
| 1036 | 160 | 156 | lookupCoin in a one-key Value |

**Data keys: a is one of b, c**

| Net | Bits | Run | Way |
|---|---|---|---|
| 810 | 114 | 183 | ours: one after the other |
| 1881 | 288 | 297 | a Value of the two, looked up |

**two amounts at once: v holds >= n of token p and >= m ADA**

| Net | Bits | Run | Way |
|---|---|---|---|
| 1676 | 242 | 345 | one valueContains (stdlib, Plinth, Scalus) |
| 1818 | 274 | 311 | ours: lookupCoin twice |

**ADA in v at least n**

| Net | Bits | Run | Way |
|---|---|---|---|
| 902 | 133 | 171 | ours: lookupCoin |
| 960 | 146 | 157 | two strings from a pair constant |
| 960 | 144 | 168 | first of the map, twice (catalyst's fast one) |
| 1086 | 154 | 239 | valueContains, empty Value constant |

**two values the same**

| Net | Bits | Run | Way |
|---|---|---|---|
| 492 | 54 | 195 | ours: equalsData |
| 1196 | 151 | 365 | difference is empty (wsc-poc seize) |

**l has exactly one element**

| Net | Bits | Run | Way |
|---|---|---|---|
| 273 | 42 | 42 | ours: tail is empty |
| 411 | 61 | 75 | array length is 1 |

**all of l different (catalyst pisUniqueSet, moved from numbers to keys)**

| Net | Bits | Run | Way |
|---|---|---|---|
| 2639 | 380 | 549 | insertCoin into a Value, length |

**at most one key of m (a map in hand) is left**

| Net | Bits | Run | Way |
|---|---|---|---|
| 358 | 60 | 28 | opened |
| 409 | 64 | 57 | dropList 1 |
