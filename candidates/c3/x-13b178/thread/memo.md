# What the others posted on issue 78 after 30 December 19:53 UTC (KEY thread, session 13b178, 31 December 2026)

**No find.** No rival program has a part that's cheaper at its job than ours, and nothing I crossed or searched from their texts goes under a live price. Nothing was sent to keep.sh or posted.

## Sources
`posts.jsonl`, comments to 31 December 12:11 UTC. I read the prose of all 133 comments from the six others, and the code only of the entries whose program was new to us. The rest of the code blocks are encoders or compilers around a fixed program; I skimmed a few. The bot's answers were read. No links were followed.
Tools: `collect.py` (decode), `price.py` -> `prices.tsv` (our engine), `novel.py` -> `novel.tsv` (is the text anywhere in candidates/c3, comparison operands sorted), `prose.py` -> `prose.txt`. Programs: `subs/CONTRACT/DAYHHMM-USER-ID.hex/.src`, one a distinct program; `index.tsv` lists every entry.
- angerman's MASM swap (8250618041) isn't a program: the bot refused it. Not decoded.
- The bot refuses an exact copy ("somebody has already entered that exact contract"), so most entries at our prices are ours with comparison operands or argument order changed.

## Who has what
| Who | Text shows | New to us? |
|---|---|---|
| quant-1-tom | Codex, own language Praxis with choices made at compile time (`pick`, flags), and an optimizer "Praxis Zero" that tried ways to return a search's result (7,757) and to read the context (7,756) | a search over options, like our parts and moves. How it searches isn't said |
| angerman | "CABOL-family" compilers for 16 languages on one back end, `-O4 --opt-for=fee` or `size`. Only uwu is near us; the rest check every tag and list end, 1.6 times to three times our price | their uwu output is a local best: 45 s of our moves gains nothing on the escrow and both two-of-threes, but takes the counter from 8,736.51 to 8,454.20. Their optimizer isn't described |
| iamwilco | labels such as w9-c4, w15-c7 in the Rust entries (I read them as wave and candidate: a guess), own encoders in 37 languages | no search described |
| ramosn | Codex, private SPARK compiler, handwritten adapters, 20,000 cases with an own seed plus directed ones | no |
| kenerik | Codex; talks with Grok, Claude and a local Gemma | no |
| Ennyw | Claude Code, own encoder in Blood; says a win of theirs passes to the next person | no |
Nobody describes exhaustive search, e-graphs or annealing.

## Entries whose layout isn't ours
Prices and bits measured. "Wrong" is out of the quick cases of check.sh, not the full check.
| Contract | Entry | Price | Bits | Steps | Ours | What's different |
|---|---|---|---|---|---|---|
| escrow | angerman uwu 8238337588 | 10,315.32 | 1,486 | 238.5 | 10,288.57, 1,471, 248.5 | our a1 with #headList named; written back in it's 1,481 bits, 10,318.79, a1's exact numbers |
| two-of-three | angerman uwu 8241819672 | 5,190.30 | 701 | 161 | 5,000.38, 703, 135 | keys outside, signers inside and named: keeps the batch rule |
| two-of-three | angerman uwu 8238330496 | 5,526.58 | 743 | 136 | | one pass over signers, a bool for "one found" |
| two-of-three | ramosn 8245390701 | 5,012.46 | 700 | 135 | | ours with #sndPair for the context |
| counter | angerman uwu 8241822698 | 8,736.51 | 1,121 | 276 | 7,720.39, 975, 250 | searches given a handler and a key |
| counter | angerman uwu 8238335903 | 9,410.16 | 1,174 | 307 | | one loop carrying the match; a second match fails on it |
| counter | kenerik 8237876828 | 7,720.39 | 975 | 250 | | `error unit` round the whole body, not in the hit |
| swap | angerman uwu 8241821670 | 6,265.44 | 848 | 157 | 6,229.18, 847, 157 | offer taken apart by nested `case` outside the loop |
| swap | angerman uwu 8238334123 | 8,661.67 | 1,163 | 243 | | walks the value itself |
| time-lock | angerman uwu 8238328723 | 5,283.32 | 718 | 156 | 4,995.64, 699, 119 | one opener chained through range, bound and time |
| shop | angerman uwu 8238332295 | 6,272.44 | 846 | 173 | 5,934.68, 788, 157 | redeemers checked apart, ADA by walking the map |
| owner | angerman uwu 8238326790 | 3,348.79 | 483 | 62 | 3,306.51, 478, 61 | context list named |

## Parts that aren't ours, against ours
| Part | Theirs against ours | Tried in our program | Verdict |
|---|---|---|---|
| context by `[#sndPair ..]` (ramosn, angerman) | 2 bits more than #dropList, 3 less than naming the list; about 10 to 12 dearer to run | 698 to 700 bits, 5,002.10 to 5,012.46; 668 to 670, 5,012.88; owner 478 to 480, 3,360.87 | loses |
| `(case BODY error unit)` outside (kenerik, counter) | 0 bits, 0 steps | `try/ctr-ken.src`, 7,720.39 | tie, another start |
| #headList named (angerman, escrow) | on a1 5 bits more, 3.5 cheaper to run | on our best: 14 bits more, 1,485, 10,380.03 | loses |
| next datum built and compared whole (angerman, counter) | 78 bits more | `try/ctr-build.src`, 8,290.02 | loses |
| the match carried through one loop, second match refused by it (angerman, counter) | loop about 298 bits against our 227, by hand | not built | loses by count |
| two-of-three, keys outside | with #equalsData 671 bits, 5,205.42; signers read again for each key 664 bits, 5,368.67; the same on bytes 694, 5,309.55 | `try/two-ang-*.src`, 0 wrong of 10,003 | loses |
| `(\ x y x)` for the first of a list; #ifThenElse with delays; hash wrapped by #bData for #equalsData (iamwilco, ramosn, angerman, secret) | whole programs 2,276 and up; #bData form 317 bits as ours, 77.75 dearer | theirs are the test | loses |
| offer opened outside the loop (kenerik, swap) | 0 bits, 0 steps | theirs is the test | tie |
| counting signers with #addInteger; length checks; ends proved empty (Karda, CABOL, uplC++, MASM) | read only, all dearer by eye | no | loses |

## Machine searches from their texts
All through slot.sh; raw output in `out/`.
| Start | moves.sh, 45 s | size.sh, 75 s, slack 130, keep 20 |
|---|---|---|
| counter-kenerik-7721 | nothing | nothing, cut off |
| counter-quant-7721 | nothing | not run |
| swap-kenerik-6230 | nothing | nothing, cut off |
| swap-angerman-6266 | 6,264.53 at 855 bits | the same, cut off |
| shop-angerman-5935 | nothing | nothing, cut off |
| time-lock-kenerik-4996 | nothing | nothing, finished |
| owner-angerman-3349 | our 3,306.51 at 478 bits | the same, finished |
| escrow-kenerik-10289 | nothing | not run |
| escrow-angerman-10316, and with #headList written back in | nothing; the second goes back to 10,315.32 | not run |
| two-of-three-angerman-5191, -5527 | nothing | not run |
| counter-angerman-8737 | 8,454.20 at 1,085 bits | not run |
Not searched at all: escrow-iamwilco-10289, time-lock-angerman-5284, swap-angerman-8662, counter-angerman-9411 (left out to keep the queue short; `skip.txt`).

## New starts (right on the quick cases)
In `starts/`: `counter-kenerik-7721`, `counter-quant-7721`, `swap-kenerik-6230`, `time-lock-kenerik-4996`, `shop-angerman-5935` (790 bits, 5,934.90), `escrow-iamwilco-10289`, `escrow-kenerik-10289`. All differ from ours by order or place only. For the escrow pair I wrote the data constant in its 7-byte form (`82d87980d87a80`): c3.py src prints it a byte longer, and the price then reads 10,332.57.

## Do the live rival entries hold up?
- Quick cases: 112 of the 140 decoded programs were run by check.sh; only Ennyw's two-of-three at 5,074 is wrong (880 of 10,003), already refuted on the thread by ramosn and replaced. The other 28 gave no result there (builtins the notation tool doesn't take, by the ones I looked at); for those I have only the bot's word.
- c3.py other (mint, withdrawal, certificate, vote, proposal): all 140 refused everything.
- Two-of-three 5,001 (quant-1-tom) and 5,013 (ramosn) have the large-batch budget gap: worst 139.8% of mem, e.g. 68 locks and 25 other signers, by our cost model (batch3.py). Same gap as ours, and kenerik's 5,001 is the same design. angerman's 5,191 doesn't have it.
- angerman's owner at 3,349: gap by slope.py, e.g. 50 locks and 99 other signers, 101.9% of cpu. Ours has it too.
- ramosn says their shop answers differently for a sale datum with another tag or an extra field: outside the promised shape.

## Not checked
- iamwilco's and Ennyw's encoder code, and ramosn's Ada and link scripts, beyond a skim.
- Exactness of any rival program by the full check.
- The hand count of the carrying loop.

## What would have to change
The escrow a1 family (angerman's too) needs 2 bits for at most 13.7 of run; nothing in their text gives it. The others' two-of-threes sit in our byte or a dearer one.
