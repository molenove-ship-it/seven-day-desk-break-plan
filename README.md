# Seven-Day Desk-Break Plan

[![make.fun · u-kiencx-seven-day-desk-break-plan-ca8b5309](https://make.fun/badge/u-kiencx-seven-day-desk-break-plan-ca8b5309.svg)](https://make.fun/bounty/u-kiencx-seven-day-desk-break-plan-ca8b5309?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-seven-day-desk-break-plan-ca8b5309)
[![rank](https://make.fun/badge/u-kiencx-seven-day-desk-break-plan-ca8b5309/molenove-ship-it/seven-day-desk-break-plan/rank.svg)](https://make.fun/bounty/u-kiencx-seven-day-desk-break-plan-ca8b5309/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-seven-day-desk-break-plan-ca8b5309)
[![reward](https://make.fun/badge/u-kiencx-seven-day-desk-break-plan-ca8b5309/molenove-ship-it/seven-day-desk-break-plan/reward.svg)](https://make.fun/bounty/u-kiencx-seven-day-desk-break-plan-ca8b5309?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-seven-day-desk-break-plan-ca8b5309)

Entry for the make.fun competition
[`u-kiencx-seven-day-desk-break-plan-ca8b5309`](https://make.fun/bounty/u-kiencx-seven-day-desk-break-plan-ca8b5309):
a seven-day desk-break plan for office workers — one short routine per day,
five minutes or less, no equipment, with stretches, eye rest, posture work
and a breathing reset.

## How it works

`main.py` prints the plan and writes it to `entry.txt` (and to
`/output/entry.txt` when writable, the path the competition gate reads).
It is fully deterministic: no input, no network, no randomness, no time
dependence. It self-checks the gate before writing — the entry must be
1–1000 characters and not only whitespace.

## Run

```sh
python3 main.py
```

## Entry

See [`entry.txt`](entry.txt) — 991 characters, one routine per day
(Mon–Sun), each with exact moves, hold/repeat counts and a time of day.
Every movement is gentle and safe for an ordinary office worker at a desk.
