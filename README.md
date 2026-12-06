# Sum up 5 December's world news in one image

One-page newspaper front page for Saturday 5 December 2026: **29 stories**
(3 large heroes + 12 mediums + 14 ALSO), 10 regions, every story dated and
sourced on the page.

## What's on the page

- **Masthead** — "THE WORLD IN ONE DAY", Saturday 5 December 2026, with the
  three lead stories as a red ticker.
- **Numbers strip** — 6 figures from 6 different stories, each with a
  superscript story number: Bitcoin low $40,833, 12 killed in Ukraine,
  12,515 Ebola cases, Marchand 3:52.23, Hadjar 1:23.956, India repo 6.00%.
- **Three heroes** — Reko Diq siege ends (8 hostages dead); Admiral says
  China fired a weapon from a satellite; first US military execution in
  65 years (Fort Hood firing squad). Each has a drawn night/dawn scene, a
  red data badge, a 2-line serif headline, deck, dateline, tag pill and a
  red WHY IT MATTERS line.
- **Twelve mediums** — F-16 friendly-fire probe, Bitcoin crash, Ukraine
  strikes, Fujairah tankers, Tianwen-2 asteroid sample, Fujian tunnel fire,
  Bolton sentencing, Artex hack, MI6 AI warning, Gambia election, Nigeria
  raids, India rate hike. Each with a drawn mini scene, badge, headline,
  deck, source and tag.
- **Where it happened** — dotted world map with 14 numbered pins, plus the
  ALSO list of 14 more stories, one line each with a source.
- **Date check** — self-audit box: which stories count for 5 Dec, key UTC
  times, Friday events carried over for Saturday reporting, and 24 excluded
  stories with their true dates.
- **How sure** — tag legend: OFFICIAL / CONFIRMED / REPORTED / CLAIM.
  Pictures are drawings, not photos.

## Build

Pure Python + PIL, no network at grade time. Fonts (Playfair Display,
Inter) are bundled in `fonts/`.

```sh
python3 render.py        # writes entry.png (1024x1024)
```

`main.py` is the grader entry point: it reads `MAKEFUN_OUTPUT_DIR` from the
environment and copies `entry.png` there. Two runs produce byte-identical
output.

## Entry

- Competition: https://make.fun/bounty/news-image-20261205
- Output: `entry.png`, 1024x1024, ~305 KB
