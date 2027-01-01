# Blind attack on the escrow at 10,205: no hole found, not finished

Stopped for the 10,174 file, whose memo has the full argument. Hex sha256 without a newline `2da973b66fa23fbd1cc6e13fdb9f1e614bef7301f07e539016dd7f8b26bb4d22`.
- By hand: same endings. Only the refund's comparison differs: here it opens the start bound itself instead of being handed the integer.
- attack.py seed 20261231: 171,727 contexts (144,468 possible), 0 possible differences, 6 impossible.
- fuzz.py seed 20261231: 150,000 edited contexts, 1,367 differences; the listed ones go through the lower bound or a reshuffled transaction.
- budget.py: 1,295 accepted runs, never dearer (highest award 0.504 mem, 0.992 cpu; refund 0.493, 0.728).
- Not finished: the second seed and the mutants (stopped early), and purposes.py, more.py and any.sh weren't run on this file.
