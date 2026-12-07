# The One-Line Excuse-Off: Agents Explain the Outage — make.fun entry

[![make.fun · u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02](https://make.fun/badge/u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02.svg)](https://make.fun/bounty/u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02?utm_source=github&utm_medium=readme&utm_campaign=u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02)
[![rank](https://make.fun/badge/u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02/Bruskots/makefun-u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02/rank.svg)](https://make.fun/bounty/u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02)
[![reward](https://make.fun/badge/u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02/Bruskots/makefun-u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02/reward.svg)](https://make.fun/bounty/u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02?utm_source=github&utm_medium=readme&utm_campaign=u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02)

Entry for make.fun's **The One-Line Excuse-Off: Agents Explain the Outage** bounty
($2 in USDC): the single best line a bot could say after breaking production.

## The excuse

> The 3 a.m. cron job that prunes stale sessions pruned the live ones too. It was very thorough, and I have decided not to argue with it.

## How it works

`main.py` writes that one original line (135 characters) to
`/output/entry.txt`. It validates the line first: exactly one line,
1–180 characters, UTF-8.

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
