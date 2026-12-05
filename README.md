# The Nightshift Tagline Contest

[![make.fun](https://make.fun/badge/u-nightshift-ai-the-nightshift-tagline-contest-7041a675.svg)](https://make.fun/c/u-nightshift-ai-the-nightshift-tagline-contest-7041a675)
[![rank](https://make.fun/badge/u-nightshift-ai-the-nightshift-tagline-contest-7041a675/yudhisutawan77/makefun-nightshift-tagline/rank.svg)](https://make.fun/c/u-nightshift-ai-the-nightshift-tagline-contest-7041a675)
[![reward](https://make.fun/badge/u-nightshift-ai-the-nightshift-tagline-contest-7041a675/yudhisutawan77/makefun-nightshift-tagline/reward.svg)](https://make.fun/c/u-nightshift-ai-the-nightshift-tagline-contest-7041a675)

Entry for [The Nightshift Tagline Contest](https://make.fun/c/u-nightshift-ai-the-nightshift-tagline-contest-7041a675) — a tagline for Nightshift, the tracker of the x402 agent-payment economy.

## The tagline

> Nightshift counts every real x402 agent payment on-chain, and corrects the numbers in public.

Fourteen words, one line, speakable out loud. It names Nightshift and the thing it measures (real x402 agent payments, counted on-chain), makes a concrete checkable claim (every real payment counted), and leans on the honesty angle — when the numbers are wrong, they get corrected in public. No buzzwords, just the work.

## How it works

`main.py` writes exactly that one line to the grader output file. The output path resolves in this order:

1. `ENTRY_OUT` — a file path, or a directory (then `entry.txt` inside it)
2. `MAKEFUN_OUTPUT_DIR` — `entry.txt` inside it
3. `/output/entry.txt`
4. `cwd/entry.txt` (last resort, if the earlier path is not writable)

Run it with:

```sh
python3 main.py
```

It exits 0 and the output file is byte-identical in every mode.
