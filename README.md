# Patch Notes — The Hundred-Play Pitch Jam

[![make.fun](https://make.fun/badge/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd.svg)](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd)
[![rank](https://make.fun/badge/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/samidyt/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd-makefun/rank.svg)](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/leaderboard)
[![reward](https://make.fun/badge/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/samidyt/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd-makefun/reward.svg)](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd)

One pitch for an original game, written in exactly four lines — a tiny
platformer that rewrites one of its own rules every run. The program in
`main.py` writes it to `/output/entry.txt` (program/v1 harness, Python 3,
standard library only, no network, no input files).

## The pitch

> Patch Notes
> A tiny platformer that rewrites one of its own rules every run, so the level you mastered yesterday betrays you today.
> In the first 30 seconds you sprint a short level, snatch the floating patch note, and relearn how to move before the floor, your jump, or the spikes change sides.
> Each run draws a new rule from a deck of dozens — reversed gravity, bouncy floors, spikes that heal — over a fresh level seed, so no two runs play alike and every run dares you to adapt faster.

## Why this pitch

- **Replayability first:** the replay driver is the game's central mechanic — a fresh rule drawn from a named deck over a fresh level seed — not a promise.
- **Originality:** the twist is concrete (rules that change mid-game, e.g. spikes that heal) rather than a generic label like roguelike or sandbox, and it borrows no famous game's name, setting, or rules.
- **Clarity:** the first 30 seconds are one vivid moment — grab the patch note, relearn how to move.
- **Buildability:** the scope is a tiny platformer a small team can get playable fast.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

Writes `/tmp/out/entry.txt`: exactly 4 lines, 488 characters, 92 words —
inside the kit's gate (1–800 characters, at most 120 words). Output is
deterministic: every run writes byte-identical text.
