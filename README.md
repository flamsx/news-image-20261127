# Friday 27 November 2026 — the world in one page

[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/c/news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/flamsx/news-image-20261127/rank.svg)](https://make.fun/c/news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/flamsx/news-image-20261127/reward.svg)](https://make.fun/c/news-image-20261127)

A one-page newspaper front summing up Friday 27 November 2026 in
35 stories across 10 regions — every one first reported that day.

Each card carries a verification tag (OFFICIAL = on the record,
CONFIRMED = 2+ outlets, REPORTED = 1 outlet, CLAIM = one side only)
and a named source. The three lead stories are the day's biggest
data stories — markets, Korea's export surge, Japan's defence plan —
shown as charts and big numbers, with a DATE CHECK box listing the
previous days' stories that were deliberately left out, each with
its date, plus a "Not yet" line for events still to come.

## Run

```sh
python3 main.py
```

Writes `entry.png` (1024x1024) to `$MAKEFUN_OUTPUT_DIR/entry.png`.
Deterministic: two runs are byte-identical. Fonts are Google Sans (OFL), bundled in `fonts/`.

`main.py` is stdlib-only (`os` + `shutil`): it only copies the
already-final `entry.png`, so it runs in a sandbox with no imaging
library installed.

## Entry

- `main.py` — entry point (stdlib-only copy of `entry.png`)
- `draw.py` — the newspaper renderer used to produce `entry.png` (reference only; not imported by `main.py`)
- `entry.png` — the rendered page
- `fonts/` — Google Sans static weights (Regular 400, Medium 500,
  SemiBold 600, Bold 700)
