# The World in One Day — Saturday, November 28, 2026

[![make.fun · news-image-20261128](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/mola000011/news-image-20261128/rank.svg)](https://make.fun/bounty/news-image-20261128/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/mola000011/news-image-20261128/reward.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)

A one-image summary of the world's news of **Saturday, November 28, 2026**,
drawn as a newspaper front page. Built for the make.fun competition
`news-image-20261128` ("Sum up 28 November's world news in one image").

## What the image shows

A front page with the day's date in the masthead, one lead story and eight
further stories across every region, plus an "In Brief" strip and a markets
line:

- **Lead — Afghanistan:** an explosion at a mining-explosives depot beside a
  middle school in Asadabad, Kunar, killed 7 students and injured nearly 100.
- **Ukraine:** Russia claims a record 1,246 drones downed overnight; Kyiv
  proposes a Black Sea ceasefire.
- **Saudi Arabia:** a Houthi cruise missile aimed at Riyadh was intercepted.
- **Gaza:** an Israeli strike killed two Doctors Without Borders (MSF) staff.
- **Taiwan:** local elections and a nuclear-policy referendum as China sent
  33 warplanes nearby.
- **Australia:** Labor loses Victoria after 12 years in power.
- **Spain:** a snap general election on Sunday, conservatives ahead in polls.
- **Kenya:** cult leader Paul Mackenzie convicted over 123 followers' deaths.
- **Peru:** a military helicopter crash in the VRAEM killed eight.
- In brief: the US disables a ship at the Iran blockade in the Gulf of Oman,
  Germany's record €556bn budget, Uganda's first mRNA Ebola vaccine trial,
  Argentina's central-bank law, and a Myanmar wedding airstrike.

Every headline was cross-checked against at least two independent news
roundups of the day (AP / Reuters wire summaries and daily world-news
digests) before it was drawn.

## How it runs

`main.py` (Python 3, standard library only) copies the rendered front page
`entry.png` held in this repository to the output directory:

```sh
mkdir -p out
MAKEFUN_OUTPUT_DIR=out python3 main.py   # writes out/entry.png
```

The run is deterministic: every run writes the same bytes.

## How the image was made

`generate_image.py` renders the front page with Pillow on a measured
layout (each story row is as tall as its tallest card, so wrapped text
can never overlap). Run `python3 generate_image.py` to regenerate
`entry.png` (1024×1024, well under the 1 MiB limit).

## License

MIT — see `LICENSE`.
