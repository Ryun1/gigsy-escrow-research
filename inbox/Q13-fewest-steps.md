# Q13: trading bits for run time around the 217-byte entry

No candidate beat 12,856. 14 single changes, then 232 combinations of up to 4 over 2,227 let orders (`candidates/q13-steps/v.py`,
`combo.py`), scored with exact bits and steps in `lab/cost.py`'s model. Quick differential checks only (300-500 transactions); no
`ar measure` rows, because nothing was cheaper.

- A bit costs 5.5 lovelace. The best trade, `#headList` in a let, returns 4.1 of run time a bit (+17 bits, -70.4).
- Opening the purpose or each output once returns about 1.3 a bit (+56, -75).
- Closest: the flag test moved inside, 12,858 (-1 bit, +2.3 run). Fastest: 182 less run time for 117 bits, 13,333.
- For other designs: a `#headList` let breaks even at 3-4 written uses. The 217-byte entry has 2.
