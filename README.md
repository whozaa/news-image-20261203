[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/whozaa/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/whozaa/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

Entry for the [News Image 3 December 2026 bounty on make.fun](https://make.fun/bounty/news-image-20261203).

# News Image 3 December 2026 — "THE WORLD IN ONE DAY"

**Format:** v3.0 "Clear Broadsheet" (1024×1024, white paper, giant serif date
leading the masthead, bright daylight scenes).
**Stories:** 42 (3 heroes + 8 small illustrated + 31 briefs). **Regions:** 10.
**Illustration:** detailed scenes throughout (daylight only — no night heroes).

## The day
- **01 KYIV COUNTS 24 DEAD** — toll "AT LEAST 24" confirmed Thursday after
  Wednesday's daytime strikes (AFP · Reuters · AP)
- **02 KIM HEADS HOME** — Kim ends his first state visit to China in 44 years
  (Reuters · AP · KCNA)
- **03 DEBRIS RAINS ON RIYADH** — Houthi-missile debris hits an office tower,
  4 hurt (Reuters · Saudi Civil Defence · Al Jazeera)

The Trump–Putin summit is rendered SCHEDULED-ONLY ("DUE IN ANCHORAGE AT
11:30", no outcome — every "no deal" Anchorage story in search is the
August 2025 summit recycled). The Europa Clipper flyby (20:14 UTC) is
likewise rendered as happening today, never as completed.

## Contents
- Giant serif date (~100pt measured) leading the masthead; red-italic subhead
- 10 region tabs with counts; 6-stat strip (24 / 4 / 9 / 2,000 / 144 / 91.3%)
- "THE DAY IN UTC" timeline (9 markers, 2 scheduled)
- Story-locator map with 11 numbered pins + Clipper path
- Every story tagged CONFIRMED / SCHEDULED with its source on the poster
- "WHY IT MATTERS" under each hero; HOW SURE legend
- DATE CHECK box: 12 exclusions with their true dates (incl. "NOT YET" summit)

## Files
- `generate.py` — renders `entry.png` locally with Pillow (fresh composition)
- `main.py` — STDLIB-ONLY entry program: verifies + copies `entry.png` to output
- `entry.png` — the pre-rendered poster (1024×1024)

## Verify
```
python3 generate.py            # re-render entry.png
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 -P -s main.py
```
