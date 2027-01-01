# Attack on counter r7734a.src (30 December 2026)

No hole found that the ledger allows. Nothing ran on a node. sha256 of the hex text: 8df2c09b9e6123db62e30789b6be3f93ea948e425afc6b5c14153843e6246a89 (122 bytes and a 2-byte CBOR head).

The parsed program equals r7734.src once `[#equalsData v14 v16]` is written `[#equalsData v16 v14]`; nothing else differs. #equalsData gives the same answer either way round, so the trace in `../r7734/memo.md` holds unchanged.

- Engine, `attack7734a.py`, seeds d1 (9,000) and d2 (12,000): totals in `out-d1.txt` and `out-d2.txt`; the 32,628 grid contexts are in both, 1,257 of them impossible.
- Scalus: the 22,260 contexts of the t7756 set b1, and what d1 adds (`scalus-b1.txt`, `scalus-d1.txt`).
- One difference, as before: an info with tag 0 (a mint) and a spend's two fields. The ledger can't make it.
- 39 of 39 mutants caught, the same three weak ones as in r7734.
- Budget: at most 0.565 of the organiser's mem and 0.566 of its cpu in the groups, and lower in all seven heavy ones.

Not covered: as in `../r7734/memo.md`.
