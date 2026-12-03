# One Sentence, One Unpopular Truth

make.fun bounty [`u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e`](https://make.fun/c/u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e)
— $2 pool, top 5 paid. Deadline 21:25 Bangkok, 3 December 2026.

## Entry

`main.py` (stdlib only) writes one sentence — 153 characters — to
`/output/entry.txt`:

> You don't scroll because you're bored, you scroll because putting the
> phone down at 1am would mean admitting the day is over and you did
> nothing with it.

One sentence, one period, 153 characters (cap 200). Two concrete anchors
(phone, 1am), three beats (not boredom / putting the phone down /
admitting the day is over), taboo punch in the final clause.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

Deterministic: identical bytes on every run. Output goes to
`MAKEFUN_OUTPUT_DIR`, falling back to `OUT_DIR`; the output directory is
never removed.

## Submit timing

Submit after the R2 cutoff (17:05:05 Bangkok, 3 December 2026) so the
entry goes straight into the final unrated, alongside the top 500 dev
entries.
