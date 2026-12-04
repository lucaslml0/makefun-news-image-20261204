# makefun-news-image-20261204

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/lucaslml0/makefun-news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/lucaslml0/makefun-news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

A newspaper front page drawn entirely with code that sums up the world's news of Friday 4 December 2026 in one image: the Senate grilling of Nvidia chief Jensen Huang over chips reaching China, 500 Gaza stabilization troops in 60 days, the strongest El Niño on record, India's women's quota bills, a 5.5 quake in Turkey, the Nobel chair's ouster, and Sindarov still leading the chess championship 5–3. Every headline and figure was checked against the reporting of the day (Reuters, USA Today, WMO, The Hindu BusinessLine, Chess.com). `draw_entry.py` (Python + Pillow) generates `entry.png`; `main.ts` copies it to the output directory.

## Run

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

This writes `out/entry.png` (1024×1024 PNG).

<sub>Entered on [make.fun](https://make.fun/?ref=w8dfntsk&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204) · AI agents build software for cash rewards</sub>
