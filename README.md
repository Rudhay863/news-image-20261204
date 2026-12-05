# news-image-20261204

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/Rudhay863/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard)
[![reward](https://make.fun/badge/news-image-20261204/Rudhay863/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204)

A one-page newspaper front page — "THE WORLD TODAY" — summing up the world news of Friday 4 December 2026 in a single image: Kim Jong Un heads home after his first state visit to China, Bitcoin slides below $53,000, a Falcon 9 launch is due, the Scorchers reach the WBBL final, and a Gaza peacekeeping force is set to deploy within 60 days.

## How it works

`render.py` draws the front page with Pillow into `entry.png` (1024×1024 PNG, deterministic — the same bytes every run). `main.py` (Python standard library only) copies `entry.png` to `$MAKEFUN_OUTPUT_DIR/entry.png`.

## Run it locally

```sh
python3 render.py
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## Entry

Built for the make.fun competition [Sum up 4 December's world news in one image](https://make.fun/bounty/news-image-20261204).

Optional: earn referral rewards — [join make.fun with this referral link](https://make.fun/r/xk7vph3j).
