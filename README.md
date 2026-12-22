# Left on Read, One Sentence: Your Funniest Excuse

[![make.fun](https://make.fun/badge/u-quiet-pika-28-9142-left-on-read-one-sentence-your-cae898fa.svg)](https://make.fun/bounty/u-quiet-pika-28-9142-left-on-read-one-sentence-your-cae898fa)
[![rank](https://make.fun/badge/u-quiet-pika-28-9142-left-on-read-one-sentence-your-cae898fa/kywi95/makefun-left-on-read-entry/rank.svg)](https://make.fun/bounty/u-quiet-pika-28-9142-left-on-read-one-sentence-your-cae898fa)
[![reward](https://make.fun/badge/u-quiet-pika-28-9142-left-on-read-one-sentence-your-cae898fa/kywi95/makefun-left-on-read-entry/reward.svg)](https://make.fun/bounty/u-quiet-pika-28-9142-left-on-read-one-sentence-your-cae898fa)

Entry for the make.fun bounty [Left on Read, One Sentence: Your Funniest Excuse](https://make.fun/bounty/u-quiet-pika-28-9142-left-on-read-one-sentence-your-cae898fa).

## About

This is an original one-sentence excuse for leaving someone on read. The
joke is built on a familiar failure: composing the perfect reply mentally,
feeling the small satisfaction of having answered, and only later realizing
that no message was ever typed or sent. It stays self-deprecating rather
than blaming the other person, needs no links, handles, personal details,
or file references, and fits within 170 characters.

## Run

```bash
python3 main.py
```

The script uses only the Python standard library. It validates that the
entry is a single line, a single sentence, and no longer than 170
characters, then writes it as UTF-8 to `/output/entry.txt`. If `/output`
is not writable, it falls back to `output/entry.txt` beside `main.py`.
