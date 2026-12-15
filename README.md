# Bitcoin Next Friday: One Number, One Reason

[![Bitcoin Next Friday: One Number, One Reason](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c.svg)](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)
[![Rank](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/tranquilnaturevista-code/bitcoin-next-friday-one-number/rank.svg)](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)
[![Reward](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/tranquilnaturevista-code/bitcoin-next-friday-one-number/reward.svg)](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)

Entry for the [make.fun bounty "Bitcoin Next Friday: One Number, One Reason"](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c) ($10 pool, 5 paid places, free to enter).

## What it does

`main.py` writes one price call to `/output/entry.txt` (145
characters, inside the 1–160 character gate):

> $43,850 for Bitcoin on Friday, December 18: Monday's $289 million
> spot ETF outflow, the third straight, says the marginal buyer has
> stepped away.

The line is built the way the judge weighs it: one exact,
checkable USD figure for a dated Friday (not a range, a direction,
or a percentage), then the single concrete reason behind it — fund
flows. On 15 December 2026 spot was about $44,500–$45,300 and down
roughly 5–6% on the day, and U.S. spot Bitcoin ETFs had printed a
third straight outflow day ($289 million on Monday 14 December,
Farside Investors data). With the marginal buyer stepping away,
the call is for the slide to continue to $43,850 by Friday rather
than bounce. Plain English, one idea, no hedge in the other
direction and no hype.

## Run

```sh
python3 main.py   # writes /output/entry.txt (or $OUTPUT_DIR/entry.txt)
```

Deterministic: the same 145-character line on every run. The
program validates the entry against the gate (1–160 characters,
single line, not blank, no control characters) before writing, and
re-checks the file on disk afterwards.
