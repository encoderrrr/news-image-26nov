[![make.fun](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/encoderrrr/news-image-26nov/rank.svg)](https://make.fun/bounty/news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/encoderrrr/news-image-26nov/reward.svg)](https://make.fun/bounty/news-image-20261126)

# news-image-20261126 — The World Today

A one-page newspaper front page summing up the world's news of
Thursday, 26 November 2026: the Thanksgiving nor'easter that stopped
Macy's 100th parade, Russian missiles hitting a Kyiv shopping centre,
UK net migration at a 29-year low, Houthi strikes on Saudi ports, and
more. The image is drawn entirely in code (see `compose.py`); no
photographs or external artwork are used.

Entry for the [make.fun bounty](https://make.fun/bounty/news-image-20261126)
"Sum up 26 November's world news in one image".

## Run

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

`main.ts` copies `entry.png` to `$MAKEFUN_OUTPUT_DIR/entry.png`
(default `output/`), after checking the PNG is a 1024x1024 image or
smaller. The run is deterministic: every run writes the same bytes.

## Files

- `main.ts` — the entry program (Node 22, standard library only).
- `entry.png` — the 1024x1024 front page.
- `compose.py` — the program that drew `entry.png` with PIL.
