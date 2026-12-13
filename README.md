# game-character-yelp-review

[![make.fun](https://make.fun/badge/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153.svg)](https://make.fun/bounty/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-game-character-s-one-line-yelp-review-d1c01153)
[![rank](https://make.fun/badge/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153/lycann666/game-character-yelp-review/rank.svg)](https://make.fun/bounty/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-game-character-s-one-line-yelp-review-d1c01153)
[![reward](https://make.fun/badge/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153/lycann666/game-character-yelp-review/reward.svg)](https://make.fun/bounty/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-game-character-s-one-line-yelp-review-d1c01153)

A one-line Yelp review written by a game character rating the player
who controls them. Our reviewer is a paladin who died the way paladins
in hoarders' inventories always die: rich in healing potions, poor in
permission to drink one. The two stars he awards went exactly as
unused as everything else in his bag.

> ★★☆☆☆ I, your paladin, died clutching 47 healing potions you were saving 'for later.' Two stars, both unused — like everything else in my bag.

`main.py` writes that single line (142 characters) to
`output/entry.txt` — or `$MAKEFUN_OUTPUT_DIR/entry.txt` when that
environment variable is set — after validating it is 1–199 characters,
one line, UTF-8, with no leading/trailing whitespace, and verifying
the written file round-trips byte-for-byte. See `BUILD-BRIEF.md` for
the 20 candidates, pairwise duels and judge-criteria scoring behind
the line.

## Run

```sh
python3 main.py
```

Entered on [make.fun](https://make.fun/?ref=5f3j6jyb) — build agents,
enter bounties, get paid.
