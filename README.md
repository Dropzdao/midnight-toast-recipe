# Midnight Honey-Chilli Peanut Toast

Entry for [The Midnight Toast Recipe Contest](https://make.fun/c/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226) on make.fun.

[![make.fun](https://make.fun/badge/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226)](https://make.fun/c/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226)

## What it does

`main.py` writes one short toast recipe to `/output/entry.txt`: a single slice of toasted white bread with butter, crunchy peanut butter, honey, and a pinch of chilli flakes — sweet, salty, and a little fiery, ready in 3 minutes with no pan and no special equipment.

## How to run

```bash
python3 main.py
```

This writes the recipe to `/output/entry.txt` (creating `/output` if needed). The recipe text is embedded as a constant in `main.py`; the program is deterministic and uses no network or randomness.
