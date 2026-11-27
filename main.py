#!/usr/bin/env python3
"""Entry point: copy the pre-rendered front page to the output directory.

The image (entry.png) is the entry: a 1024x1024 newspaper front page
summing up Friday 27 November 2026 in 35 stories across 10 regions,
every one first reported that day, each carrying a verification tag
(OFFICIAL / CONFIRMED / REPORTED / CLAIM) and a named source. It was
rendered by the renderer script in this repo (kept for reference);
this entry point itself uses only the standard library (os + shutil)
so it runs in a stdlib-only sandbox with no imaging library.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))

OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR")
if not OUT_DIR:
    OUT_DIR = "/output" if os.path.isdir("/output") else "out"

os.makedirs(OUT_DIR, exist_ok=True)
shutil.copyfile(os.path.join(HERE, "entry.png"),
                os.path.join(OUT_DIR, "entry.png"))
print("entry.png written to", OUT_DIR)
