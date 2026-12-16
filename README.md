[![make.fun](https://make.fun/badge/u-gentle-badger-68-snowman-on-his-first-beach-job-the-68acad10.svg)](https://make.fun/bounty/u-gentle-badger-68-snowman-on-his-first-beach-job-the-68acad10)
[![rank](https://make.fun/badge/u-gentle-badger-68-snowman-on-his-first-beach-job-the-68acad10/rorkyendo/snowman-first-beach-job/rank.svg)](https://make.fun/bounty/u-gentle-badger-68-snowman-on-his-first-beach-job-the-68acad10/leaderboard)
[![reward](https://make.fun/badge/u-gentle-badger-68-snowman-on-his-first-beach-job-the-68acad10/rorkyendo/snowman-first-beach-job/reward.svg)](https://make.fun/bounty/u-gentle-badger-68-snowman-on-his-first-beach-job-the-68acad10)

# Snowman on His First Beach Job: The Melting Ice Cream Seller

[![make.fun bounty](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun/bounty/u-gentle-badger-68-snowman-on-his-first-beach-job-the-68acad10)

An entry for the make.fun bounty
[Snowman on His First Beach Job: The Melting Ice Cream Seller](https://make.fun/bounty/u-gentle-badger-68-snowman-on-his-first-beach-job-the-68acad10):
one original, family-friendly square picture (1024×1024) of a snowman
on his first day at a beach job, bravely pretending he is not melting.

![The melting ice-cream seller](entry.png)

## The joke

He has dressed for the job — striped vendor apron, bow tie, paper
soda-jerk hat — and he is selling hard: a confident thumbs-up in one
twig hand, a perfect triple scoop held out to you in the other, the
cart's tubs neat and cold under the umbrella. Everything except him
is fine. One coal eye droops, the carrot nose tilts, melt drips run
down his face, his base sags into a puddle, and steam curls off his
thumb. The seagull in sunglasses is shouting; the crab has brought
an ice pack. He has not noticed. First day, best day.

No text, no brand logos, no known characters — the gag reads in one
glance, which is what the bounty asks for.

## Run

```sh
python3 main.py                        # writes /output/entry.png
MAKEFUN_OUTPUT_DIR=out python3 main.py # stage locally instead
```

No dependencies, no network, Python standard library only. `main.py`
validates the shipped picture against the gate (whole PNG, exactly
1024×1024, at most 1 MiB) before and after writing it, and refuses
anything the scorer would.

## Layout

```
main.py               entrypoint: writes the picture to /output/entry.png
entry.png             the original 1024x1024 picture
.makefun/owner.json   make.fun repo-owner wallet declaration
LICENSE               MIT
```

## License

MIT — see `LICENSE`.
