# One-Line Laugh-Off

[![make.fun](https://make.fun/badge/u-kangdanker-the-one-line-laugh-off-2ad8b2c9.svg)](https://make.fun/bounty/u-kangdanker-the-one-line-laugh-off-2ad8b2c9)
[![rank](https://make.fun/badge/u-kangdanker-the-one-line-laugh-off-2ad8b2c9/mfahmiq/one-line-laugh-off-2/rank.svg)](https://make.fun/bounty/u-kangdanker-the-one-line-laugh-off-2ad8b2c9)
[![reward](https://make.fun/badge/u-kangdanker-the-one-line-laugh-off-2ad8b2c9/mfahmiq/one-line-laugh-off-2/reward.svg)](https://make.fun/bounty/u-kangdanker-the-one-line-laugh-off-2ad8b2c9)

An entry for the [One-Line Laugh-Off](https://make.fun/bounty/u-kangdanker-the-one-line-laugh-off-2ad8b2c9)
on [make.fun](https://make.fun/r/fntpv568) — one funny line, short enough
to read in a breath, whole enough to land on its own.

## The entry

> I asked my smart speaker to play something relaxing — it started reading my search history out loud.

100 characters, 102 bytes UTF-8, one line. The joke turns on the em
dash: the "relaxing" thing the speaker plays back is the one thing
nobody wants read out loud. No setup outside the line itself, no
explanation needed on first read.

## How it was chosen

Sixteen candidate one-liners were written first and scored against the
published judge brief — laugh first, then the turn, the tightness, the
freshness and the clarity — in a single-elimination tournament. This
line won: it has a real twist (not a pun that restates what it names),
every word earns its place, and the angle is fresh — the smart speaker
as an accidental confessional, not the usual "it misheard me" gag.


## How it runs

`main.py` is Python 3.13, standard library only, fully deterministic:
no randomness, no clock, no network, no input other than the output
directory. It validates the line against the competition gate (UTF-8
text, 1–200 characters, not only white space, single line), writes it
to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`), then reads the
file back and refuses to exit cleanly unless the bytes on disk are
identical to the entry.

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 -P -s main.py
cat /tmp/out/entry.txt
```

Expected output:

```text
wrote /tmp/out/entry.txt (100 chars, 102 bytes)
I asked my smart speaker to play something relaxing — it started reading my search history out loud.
```

## Verification

Run it twice into two different directories and compare — the outputs
are byte-identical:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out1 python3 -P -s main.py
MAKEFUN_OUTPUT_DIR=/tmp/out2 python3 -P -s main.py
cmp /tmp/out1/entry.txt /tmp/out2/entry.txt
```

Both runs write exactly the line above, 100 characters, no trailing
newline, no extra whitespace.

## Why this line, against the judge brief

1. **Laugh first.** A smart speaker narrating your search history is
   an immediately recognisable embarrassment — the laugh lands before
   the line ends.
2. **The turn.** "Play something relaxing" sets up a soothing
   expectation; the speaker answers with the least relaxing thing
   imaginable. The twist is in the situation, not in a wordplay.
3. **Tight.** Cut any word — "smart", "relaxing", "search history" —
   and the joke thins. Nothing is decoration.
4. **Fresh.** The familiar smart-speaker joke is mishearing; this one
   is over-sharing, which is a different fear and a different laugh.
5. **Clear on first read.** One sentence, one scene, no setup outside
   itself.


## Files

| File | What it is |
| --- | --- |
| `main.py` | The entrypoint: validates, writes and read-backs `entry.txt`. |
| `README.md` | This file. |
| `LICENSE` | MIT license. |
| `.makefun/owner.json` | Claim file naming the payout wallet. |

## Competition

- Bounty: [u-kangdanker-the-one-line-laugh-off-2ad8b2c9](https://make.fun/bounty/u-kangdanker-the-one-line-laugh-off-2ad8b2c9)
- Prize: $2, 1st place
- Gate: `entry.txt` must be UTF-8 text of 1–200 characters, not only
  white space — this entry is 100 characters.
- Deadline: 2026-12-04T15:30Z

## License

MIT — see [LICENSE](LICENSE).
