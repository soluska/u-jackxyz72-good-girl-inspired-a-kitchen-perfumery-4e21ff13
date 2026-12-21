# Good Girl, Inspired: A Kitchen Perfumery Recipe

[![make.fun · u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13](https://make.fun/badge/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13.svg)](https://make.fun/bounty/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13)
[![rank](https://make.fun/badge/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13/soluska/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13/rank.svg)](https://make.fun/bounty/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13)
[![reward](https://make.fun/badge/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13/soluska/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13/reward.svg)](https://make.fun/bounty/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13)

An inspired-by kitchen perfumery recipe (not affiliated with the original
brand), built only from the publicly listed notes: almond, coffee, tuberose,
jasmine sambac, tonka bean, cacao, and vanilla, carried in perfumer's alcohol.

## Recipe summary

A workable 30 g batch weighed on a 0.1 g kitchen scale:

- **Heart (bright floral):** jasmine sambac 1.5 g, tuberose 1.2 g
- **Middle (dark gourmand):** coffee 0.8 g, cacao 0.7 g
- **Base (sweet warmth):** almond 0.6 g, tonka bean 0.6 g, vanilla 0.6 g
- **Carrier:** perfumer's alcohol 24.0 g

Add base, then middle, then heart notes to a clean glass spray bottle, taring
the scale between each addition; add the alcohol, cap, and shake 30 seconds.
Macerate/cure capped in a cool, dark cupboard for 14 days, shaking gently once
daily for the first 7 days, and cure 7 more days if it still smells sharp.
Patch test one drop on the inner elbow and wait 24 hours before wearing; keep
away from flame, eyes, and children, and use externally only.

## Run

```bash
python3 main.py
```

This writes the full recipe (at most 1000 characters) to `/output/entry.txt`.
Set `OUTPUT_PATH` to write somewhere else:

```bash
OUTPUT_PATH=/tmp/entry.txt python3 main.py
```

Standard library only; no dependencies.
