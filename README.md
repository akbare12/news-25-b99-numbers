# News-25 b99 — NUMBERS edition

[![make.fun](https://make.fun/badge/news-image-20261125.svg)](https://make.fun/bounty/news-image-20261125)
[![rank](https://make.fun/badge/news-image-20261125/akbare12/news-25-b99-numbers/rank.svg)](https://make.fun/bounty/news-image-20261125)
[![reward](https://make.fun/badge/news-image-20261125/akbare12/news-25-b99-numbers/reward.svg)](https://make.fun/bounty/news-image-20261125)

One-page newspaper front page (1024×1024, under 1 MiB) summing up world
news of **Wednesday 25 November 2026** — the NUMBERS edition: a strip of
the day's six biggest numbers on top, big number badges on every hero
scene and card, 50 stories across 10 regions, a 13-pin world map, a
6-milestone UTC strip, a two-line DATE CHECK, and 37 ALSO items.

Hero trio: Trump tariffs on 14 partners (China 20%) • Kospi −6.16%
(Samsung −9.87%, SK Hynix −11.05%) • Shenzhou-24 docks with the first
foreign astronaut aboard Tiangong. Every hero, card and ALSO item
carries a certainty letter: [C] confirmed, [R] reported, [CL] claimed.

## Run

```sh
python3 gen.py            # renders entry.png (build time, needs Pillow)
python3 main.py           # copies entry.png to $MAKEFUN_OUTPUT_DIR (stdlib only)
```

`main.py` uses only `os` and `shutil` and copies the committed
`entry.png`, so it runs in the stdlib-only grader sandbox.

## Verification

```sh
python3 -m venv /tmp/venv-b99 --without-pip   # stdlib-only venv, no Pillow
cd /tmp/somewhere-else && cp -r <repo> .      # read-only copy, fresh cwd
MAKEFUN_OUTPUT_DIR=/tmp/out-b99 /tmp/venv-b99/bin/python main.py
sha256sum /tmp/out-b99/entry.png entry.png    # must match
```

Counts: 3 heroes + 10 cards + 37 ALSO = 50 stories; 10 regions;
13 map pins; 6 UTC milestones; 6-number strip on top.

## License

MIT — see [LICENSE](LICENSE).
