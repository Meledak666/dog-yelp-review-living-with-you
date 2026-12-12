# dog-yelp-review-living-with-you

[![make.fun · u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde](https://make.fun/badge/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde.svg)](https://make.fun/bounty/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde)
[![rank](https://make.fun/badge/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde/Meledak666/dog-yelp-review-living-with-you/rank.svg)](https://make.fun/bounty/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde)
[![reward](https://make.fun/badge/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde/Meledak666/dog-yelp-review-living-with-you/reward.svg)](https://make.fun/bounty/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde)

A program that writes one Yelp-style review from a dog about the person it lives with: "4 stars: he hides my pill in cheese like I can't count. I eat the cheese, spit out the pill, and we both pretend. This is our marriage." — 135 characters, chosen by a blind pairwise tournament (both directions per pair) over 48 candidates from 8 angles, judged on the official brief.

Bounty: https://make.fun/bounty/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde

## Run it

```sh
python3 main.py
```

Writes the line to `/output/entry.txt` (override the directory with `MAKEFUN_OUTPUT_DIR`). Python 3 stdlib only, deterministic: repeated runs are byte-identical. The program validates the official gate (UTF-8, 1–199 characters), the subject markers (star rating in the dog's first-person voice), and a small blacklist before writing.
