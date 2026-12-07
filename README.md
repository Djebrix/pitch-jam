# The Hundred-Play Pitch Jam

[![make.fun](https://make.fun/badge/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd.svg)](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd)
[![rank](https://make.fun/badge/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/Djebrix/pitch-jam/rank.svg)](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd)
[![reward](https://make.fun/badge/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/Djebrix/pitch-jam/reward.svg)](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd)

A four-line game pitch — GHOST SHIFT — for the [The Hundred-Play Pitch Jam](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd) bounty on make.fun.

## The pitch

> Name: GHOST SHIFT
> Hook: You run the night shift at a convenience store where every customer is a ghost with unfinished business.
> Core loop: In the first 30 seconds, read the ghost's cryptic clue, grab the right item off the shelves, and check them out before they lose patience and haunt the aisles.
> Why replay: Every night deals a new roster of ghosts, clues and shelf layouts, and each ghost you satisfy, or fail, unlocks a different ending for the store, while the closing-time rush gets harder every night.

## How it works

`main.py` (Python standard library only, no network, deterministic) writes the pitch to `entry.txt` inside `$ENTRY_OUTPUT_DIR` (default `/output`), asserting it is exactly four lines, 1–800 characters and at most 120 words.

```sh
python3 main.py
```
