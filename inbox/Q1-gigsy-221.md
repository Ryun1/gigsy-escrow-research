# Q1: overloaded list flag in find

Award 13053 (221 bytes) against the record 13295. Judge SAFE on 274; 0 differences in 100,000 random and 97,740 grid
transactions. Posted 2026-12-28, bot confirmed the record: Ennyw/Gigsy#20 comment 8152487884.

Trap: never use `purpose` as the "underpaid" marker in the payout search. A redeemer naming the purpose as winner is then
let through unpaid. `datum` and `red` are safe. lab/grid.py covers this.
Judge gap reported in the entry: no Award with an extra field.
Other directions (unpacking, value, automated rewrites) did not beat 13295; see candidates/{award,skeleton,search,auto}.
