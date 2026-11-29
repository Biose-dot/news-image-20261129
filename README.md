# The World in One Day — Sunday, 29 November 2026

[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/Biose-dot/news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/Biose-dot/news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

[Bounty on make.fun](https://make.fun/bounty/news-image-20261129)

make.fun bounty `news-image-20261129` ($100): sum up the world's news of
Sunday 29 November 2026 in one image.

## Entry

- `main.ts` (Node 22, stdlib only) copies the committed `entry.png` to
  `/output/entry.png` (or `$MAKEFUN_OUTPUT_DIR`).
- `entry.png` — 1024×1024 PNG, front-page layout: masthead + date, one
  featured story, and 33 more stories in columns — **34 stories** in
  total, every region and field, each with a short detail line.
- `generate.py` — Python + PIL that drew `entry.png` over DejaVu fonts.
  No network, no external assets.

## The 34 stories (all happened or first reported 29 Nov 2026)

Top story: Taiwan local elections — KMT wins 11 of 22 mayoral/county
races, and the nuclear-referendum passes with about 62%.

Also: Hormuz tensions, Spain votes, a blast beside a school in Kunar,
a Los Angeles earthquake, Black Friday sales, and Netanyahu's trial —
plus world, markets & tech, and sport & science columns.

## Run

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```
