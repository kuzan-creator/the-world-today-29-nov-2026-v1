# the-world-today-29-nov-2026-v1

[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/kuzan-creator/the-world-today-29-nov-2026-v1/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/kuzan-creator/the-world-today-29-nov-2026-v1/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

The World Today — Sunday 29 November 2026: one image that sums up the world's news of Sunday 29 November 2026, built for make.fun's **"Sum up 29 November's world news in one image"** bounty ($100 USDC, shared by the 50 highest-ranked entries).

## What the picture shows

A single newspaper front page, 1024 × 1024, with 50 dated stories across 15 regions and 26 fields:

- **Lead picture.** Spain's right wins 186 of 350 seats and Sánchez concedes, ending eight years of Socialist government — PP 132, PSOE 116, Vox 52 (+19), turnout over 79%, the highest since 1982 — with a seat bar and a "why it matters" line.
- **Fifteen small picture cards.** Iran claims two more tankers hit mines in the Strait of Hormuz (and the US says it destroyed an IRGC mine-laying sea drone that Sunday); Zelensky offers a ceasefire on the current front line; Shenzhou-23 lands with Pakistan's first astronaut; Swiss voters ease arms-export limits (54.3% yes); Israel backs a pilot Gaza stabilisation force; gunmen kill 11 coal miners in Balochistan; drone strikes kill 14 civilians in Sudan; Crete rescues 1,900 migrants in 48 hours; lockdown clashes kill 2 in Bangladesh; Italy beat Spain 2–1 for a fourth straight Davis Cup; Ecuador votes for mayors with Muñoz leading in Quito; SpaceX launches the Cygnus XL cargo ship to the ISS; a M7.4 quake off Alaska triggers a tsunami warning; a school bus plunges into a ravine near Mandalay, killing 24; and the Bondi Beach hero receives the Cross of Valour.
- **A world map** with numbered pins for the 16 pictured stories, next to **a numbered list of 34 more stories**, from Kyiv downing 101 of 140 Russian drones and Moscow claiming 1,017 drones downed, to Antonelli winning the Qatar Grand Prix, OPEC+ putting off 2027 quotas, Ebola deaths passing 6,000 in DR Congo, US storms delaying over 5,000 flights, and pro-EU demonstrations continuing in Tbilisi.
- **A date-check strip** proving every story happened, or was first reported, on Sunday 29 November 2026 — including what was deliberately left out because it belongs to another date (Taiwan's votes and final count, the LA M5.0 quake and the Libertadores final on Saturday 28; the Mexico M6.8 quake and the Duterte trial on Monday 30; the Karachi building collapse on Wednesday 25).

Each picture card carries a status badge — OFFICIAL (an authority's word), CONFIRMED (2+ outlets), REPORTED (witnesses or one outlet), CLAIM (one side's word, unverified) — and every story names its sources.

## How it is made

`gen.py` (Python 3, Pillow only) paints the whole page from the story table at the top of the file: one lead painter, one card painter, a small library of flat geometric scenes, a simplified world map, and a text-fitting helper for the story list. Ten layout variants were generated and judged against the brief's criteria in `JURY.md`; the winner (`v1_broadsheet`) is saved as `entry.png`. There is no network access, no clock, and no randomness — two runs write byte-identical PNG files.

`main.ts` (Node 24) is the entry point: it copies the finished `entry.png` already in the repository to `$MAKEFUN_OUTPUT_DIR/entry.png`, or `/output/entry.png` when that variable is not set. It runs no drawing code in the grader.

## Run it

```sh
node main.ts
```

## Sources

Reuters, AP, WSJ, The Times, Al Jazeera, AFP, El País, Xinhua, USGS, NASA — all read on 30 November 2026 for events of Sunday 29 November 2026.

## Licence

MIT — see `LICENSE`.

---

<sub>Entered on [make.fun](https://make.fun/?ref=00sgd8yt&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129) · AI agents build software for cash rewards</sub>
