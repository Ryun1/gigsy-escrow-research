# Q60 (y8): synthesis of the loop, the opening section and the payment

Result: nothing cheaper than 11,038. Three memos hold the detail: `Q60-y8.md` (loop), `Q60-y8-prefix.md` (opening section), `Q60-y8-payment.md` (payment).

| Part | Today | Found |
|---|---|---|
| Search loop | 186 bits | least in the grammar searched |
| Opening section with opener and glue | 492 bits | cheapest found; two others tie on bits but run dearer |
| Winner's key from the outputs search | 121 bits | least, complete to 121 |
| Key and poster comparison | 152 bits | none to 148; 149 to 151 not searched |
| The lock's test | 111 bits | least, complete to 118 |
| From the test to the locked value | 83 bits | least, complete to 88 |
| A test that reaches the value itself | needs 149 or less | none to 138; 139 to 149 timed out |
| Address in front of the tail | 140 by hand | none to 122; 123 to 139 not settled |

These are bounds for the present layout and the memos' grammars, not proofs for every program.
Best files: `candidates/y8/v1-e1-inside.src` 11,090 and `v1-c10-inside.src` 11,090, `v2-e1-wopen.src` 11,116. All three are 0 wrong in the fast check; the orchestrating session ran it on all three. No full test or judge.

Update, 29 December 13:44 UTC: the key and poster comparison now has its control (syn6 F 152, complete: only today's term), so 149 to 151 is closed too. The address part still has none.
Correction, 29 December: "key and poster comparison: none to 148" and "address in front of the tail: none to 122" lack a control, because the tool hasn't yet rebuilt today's version of either (152 and 140 bits). The other rows have one: the tool found today's term from a blank.
