# Counter with picks instead of checks (not public)

Two tricks, from f4d10f and its author:
- CL = `(case MAP (\ _ #chooseList))` takes two things: the first if there is one redeemer, else the second. 29 bits and the map;
  the plain check `(case [#tailList MAP] error X)` is 30 and the map, so CL gains wherever it also saves something.
- `(case L [#ifThenElse TEST])`: L's head if TEST is true, else its tail. 5 bits less than a check and then a `#headList`.

Best: `U1.src`, **7,858.21** before rounding, 982 bits (1 usable spare), 125 bytes, 265 steps. It was 7,936.97 at 995.

1. A record's opener J hands over exactly two things, first field and rest, so `[J CL x]` is x's first field, or a list if there is
   a second redeemer. The new datum was opened by `(case D [J (\ m _ _ ..m..)])`, 58 bits; now `[J CL [#headList D]]`, 51 bits
   and CL. That is 8 bits off, not 1 (Y1).
2. The value test came right before that `[#headList D]`, so it now picks the datum: `(case D [#ifThenElse [#equalsData v val]])`.
   5 bits more off, no step more (U1).

Why it's safe: a wrong value picks D's tail, a list, and J opens it with unConstrData, which fails. A second redeemer picks the
datum's other fields, a list, and unIData fails. Both must succeed before unit can be reached.

| File | Before rounding | Bits | Steps | |
|---|---|---|---|---|
| U1 | 7,858.2 | 982 | 265 | both |
| Y1 | 7,904.5 | 987 | 265 | the map picks the new datum's number |
| U1o | 7,932 (rounded) | 978 | 275 | U1 with `[W o]` written twice |
| Y1o | 7,933.4 | 983 | 275 | Y1 with `[W o]` written twice |
| Z_I, Z_O | 7,947.5 | 994 | 266 | map picks info, or the outputs |
| Z_n | 7,947.6 | 994 | 266 | map picks the old number out of the option |
| Z_kfirst | 7,974.9 | 983 | 281 | Y1, the search takes its continuation before the record |
| Y3, Y2 | 7,995; 8,007 | 1,014; 1,011 | 259 | Y1, the datum opened without J |
| Z_snd | 8,013.3 | 984 | 265 | Y1, J with sndPair |

Where they don't fit: own input and address (a miss must go on to the next element, not fail); new = old + 1 (a number that picks a
case branch, and no field is read after it); the unique output (nothing is read after it). Counted, not built: our own value picked
inside the search, about 3 bits worse than Y1.

Exactness: otherwise as W01 (../w-0d26ba/memo.md). `attack.py` 117 transactions and `attack2.py` 72 more with 2, 3, 4 and 20
redeemers: no difference. 200 outputs: 0.55M mem, 0.38G cpu. The next byte needs 975 bits, 7 fewer. Not found.
