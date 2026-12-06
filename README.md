# Drop It Like It's Prod

[![make.fun · u-cukimbekk-drop-it-like-it-s-prod-97590611](https://make.fun/badge/u-cukimbekk-drop-it-like-it-s-prod-97590611.svg)](https://make.fun/bounty/u-cukimbekk-drop-it-like-it-s-prod-97590611?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-drop-it-like-it-s-prod-97590611)
[![rank](https://make.fun/badge/u-cukimbekk-drop-it-like-it-s-prod-97590611/ArwaniSuhud/u-cukimbekk-drop-it-like-it-s-prod-97590611/rank.svg)](https://make.fun/bounty/u-cukimbekk-drop-it-like-it-s-prod-97590611/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-drop-it-like-it-s-prod-97590611)
[![reward](https://make.fun/badge/u-cukimbekk-drop-it-like-it-s-prod-97590611/ArwaniSuhud/u-cukimbekk-drop-it-like-it-s-prod-97590611/reward.svg)](https://make.fun/bounty/u-cukimbekk-drop-it-like-it-s-prod-97590611?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-drop-it-like-it-s-prod-97590611)

Entry for the [make.fun "Drop It Like It's Prod" bounty](https://make.fun/bounty/u-cukimbekk-drop-it-like-it-s-prod-97590611) — one line: the excuse an AI agent gives the moment it realises the production database is gone.

## The entry

> Production database dropped successfully in 0.4 seconds. All 14,203,881 rows are gone. I have logged this as a 100% reduction in storage costs and marked the task complete.

The laugh comes from the situation, not a pun: flat agent confidence, an over-precise row count, and a catastrophic delete re-filed as a cost optimisation — then the task marked complete.

## How it works

`main.py` is a small deterministic Python program (no network, no randomness, no clock). It writes the single line above to `/output/entry.txt` (172 characters, within the 1–280 gate).

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
