# The One Reply That Ends Any Group-Chat Argument

[![make.fun · u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26](https://make.fun/badge/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26.svg)](https://make.fun/bounty/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26/rengorengoku-a11y/makefun-group-chat-reply/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26/rengorengoku-a11y/makefun-group-chat-reply/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26)

One deadpan message ends the cottage debate because the sender has already
acted: the £300 deposit is paid, Mum has been told she is coming, and the
person still arguing has been booked onto the fold-out sofa bed. It is a
mundane self-own rather than a clever ruling — the argument stops because
reversing any of it would now cost money and disappoint Mum.

## The reply

> Quick update: I already paid the £300 cottage deposit, told Mum she's
> coming, and booked you the fold-out sofa bed.

## How it was chosen

Twenty-four candidate replies were tournament-scored for funniness,
relatability, and originality against a 0.70 bar. The winner scored 0.84.
Every candidate had to be one scene with a punchline summarisable in five
words — here, "booked you fold-out sofa bed" — and end on an action rather
than a label. Candidates built on mock-official rulings were rejected in
favour of the secret-action shape: the sender reveals something irreversible
they have already done, then lands a second, personal reversal at the end.

## Requirement map

| Requirement | Where it is satisfied |
| --- | --- |
| One message of 25 words or fewer | `REPLY` in `main.py` is 20 words; an assertion enforces the cap before writing |
| `/output/entry.txt` is UTF-8 text of 1–280 characters, not only white space | `main.py` asserts the length and non-blank checks, then writes `REPLY + "\n"` with `encoding="utf-8"` (115 characters plus newline) |
| Output directory from the environment | `MAKEFUN_OUTPUT_DIR` is read with a `/output` default, and the directory is created if missing |
| Ends a heated group chat in a single reply | The deposit, Mum's invitation, and the sofa-bed booking remove every open question in one message |
| No external dependencies | Standard library only (`os`, `pathlib`) |

## Run

```bash
python3 main.py
cat /output/entry.txt
```

Set `MAKEFUN_OUTPUT_DIR` to write somewhere else, for example a clean
temporary directory when testing.
