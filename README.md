# Saturday 5 December 2026 — The World in One Day

[![make.fun](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/cervus-snoopy/saturday-frontpage-9x2m/rank.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/cervus-snoopy/saturday-frontpage-9x2m/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

Entry for the [news-image-20261205](https://make.fun/bounty/news-image-20261205) bounty ($100, top 50, 1st $20): the whole world's news of Saturday 5 December 2026 in a single 1024×1024 newspaper front page.

## What it is

29 sourced stories, 7 regions, 13 drawn scenes. One giant hero — militants
seizing hostages at Barrick's Reko Diq copper-gold mine in Balochistan — with
two secondary heroes (a mystery plane dropping leaflets over Havana; the Fort
Hood firing squad, due 1 p.m. today), ten tier-2 cards, a world map with
numbered pins, 16 more briefs, a 7-beat UTC timeline, a 6-number band, and a
DATE CHECK strip naming the yesterday-news stories that were deliberately left
out. Every story happened or was first reported on 5 December 2026 (any time
zone); number conflicts (Reko Diq hostage count, Bitcoin's low, Kyiv's tolls
by day) are shown honestly instead of smoothed over. Scenes are drawn, not
photographs.

## Run it

```sh
python3 main.py            # writes out/entry.png
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

Pure Python 3 stdlib + Pillow, no network, no randomness — deterministic:
two runs produce byte-identical PNGs.

## Files

- `main.py` — the whole page, drawn programmatically (fonts: Noto Serif/Sans)
- `STORIES.md` — all 29 stories with first-reported dates, sources, and the
  number conflicts; plus the DATE CHECK left-outs
- `entry.png` — the built page (1024×1024, 216,996 bytes)

## License

MIT — see LICENSE.
