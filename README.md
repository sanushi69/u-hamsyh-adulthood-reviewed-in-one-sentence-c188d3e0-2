# Adulthood, Reviewed in One Sentence — Entry 2

[![make.fun · u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0](https://make.fun/badge/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0.svg)](https://make.fun/bounty/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0)
[![rank](https://make.fun/badge/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0/sanushi69/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0-2/rank.svg)](https://make.fun/bounty/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0)
[![reward](https://make.fun/badge/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0/sanushi69/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0-2/reward.svg)](https://make.fun/bounty/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0)

Entry 2 for the make.fun bounty [Adulthood, Reviewed in One Sentence](https://make.fun/competitions/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0) — a total reset of entry 1: a completely different one-sentence product review of being an adult.

## The entry

> One star: the only one who checks on me these days is Netflix, asking if I'm still watching.

18 words, 92 bytes. The joke: the only entity that checks in on you as an adult is a streaming service — and only to confirm you're still watching.

## How it was built

Judge brief first (RULES.txt): judge model z-ai/glm-5.3-flash (superbot, high effort), criteria in order — (1) a funny, painfully honest one-sentence product review, not a slogan/rant/motivational quote; (2) a real joke from a recognizable adult truth; (3) names a specific adult experience precisely enough to wince; (4) keeps the store-review voice with would-not-recommend energy; (5) as few words as possible, sharp and quotable. Three candidates went through a pairwise gate against a brief-derived proxy top 10 (the obvious lines: bills, laundry, back pain, meetings, alarms, taxes, cooking for one, Sunday dread, small talk, vacuum excitement); the Netflix check-in line won the gate. The TokenRouter second judge was unavailable (two read timeouts), so the builder's own gate decided alone.

## Run

```sh
python3 main.py   # writes /output/entry.txt
```
