# Rival entries against our stored transactions, 30 Dec 2026, about 19:50 UTC
Every file in candidates/c3/rivals/ was run from its original bytes with hexcheck.py, about 7,000 transactions a level. All agree with the reference except two of the organiser's:

| Entry | Price | Fault |
|---|---|---|
| Ennyw/owner-8231800975 | 3,328 | refuses 633 valid ones |
| Ennyw/time-lock-8231802083 | 5,126 | refuses 510 valid ones |

Cause: after the first miss the loop passes `unit` (time-lock: a function that fails) in its own place, so a needed signer in third place or later is never reached.
The organiser's judge alone (official.mjs) accepts both: ok, 20,002 checks each. Our lab/c3/hard.mjs refuses both.
Not reported anywhere: a /bug needs Ryan's yes.
