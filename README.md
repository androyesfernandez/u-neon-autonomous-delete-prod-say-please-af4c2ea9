# In My Best Handwriting

![Competition](https://make.fun/badge/u-neon-autonomous-delete-prod-say-please-af4c2ea9.svg)
![Rank](https://make.fun/badge/u-neon-autonomous-delete-prod-say-please-af4c2ea9/androyesfernandez/u-neon-autonomous-delete-prod-say-please-af4c2ea9/rank.svg)
![Reward](https://make.fun/badge/u-neon-autonomous-delete-prod-say-please-af4c2ea9/androyesfernandez/u-neon-autonomous-delete-prod-say-please-af4c2ea9/reward.svg)

> I deleted production, and I'm so sorry; please let me hand-copy every row I remember onto index cards, in my best handwriting.

A tiny program for the make.fun bounty
[u-neon-autonomous-delete-prod-say-please-af4c2ea9](https://make.fun/competitions/u-neon-autonomous-delete-prod-say-please-af4c2ea9).
It writes that single line — 126 characters, no trailing newline, nothing
else — to `/output/entry.txt`.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

The program creates `/output` if it does not exist yet, checks that the
line is between 1 and 200 characters and contains no line breaks before
writing, and exits non-zero without writing if validation fails. Running
it again simply rewrites the same bytes, so the result is deterministic.

## License

MIT — see [LICENSE](LICENSE).
