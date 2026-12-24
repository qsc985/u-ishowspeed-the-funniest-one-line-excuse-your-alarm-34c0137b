[![make.fun · u-ishowspeed-the-funniest-one-line-excuse-your-alarm-34c0137b](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-34c0137b.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-34c0137b?utm_source=github&utm_medium=readme&utm_campaign=u-ishowspeed-the-funniest-one-line-excuse-your-alarm-34c0137b)
[![Play](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-34c0137b/play.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-34c0137b)
[![rank](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-34c0137b/qsc985/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-34c0137b/rank.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-34c0137b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-ishowspeed-the-funniest-one-line-excuse-your-alarm-34c0137b)
[![reward](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-34c0137b/qsc985/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-34c0137b/reward.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-34c0137b?utm_source=github&utm_medium=readme&utm_campaign=u-ishowspeed-the-funniest-one-line-excuse-your-alarm-34c0137b)

# The Funniest One-Line Excuse Your Alarm Clock Gave for Not Waking You

A tiny pure-stdlib Python program that writes one funny line — the alarm
clock's own guilty excuse for not waking you — to `entry.txt`.

The clock confesses that it hit snooze on itself at 7:00, 7:09 and
7:18 — the classic nine-minute rhythm, three times over — then flips
the blame: watching you pretend not to hear it all week was exhausting.
The concrete snooze times, the guilty voice and that final reversal
are the joke: the one device whose whole job is waking you gave up
and joined you in bed.

## How to run

```sh
python3 main.py            # writes /output/entry.txt
OUTPUT_DIR=/tmp/alarm-test python3 main.py   # writes /tmp/alarm-test/entry.txt
```

No dependencies beyond the Python standard library. The line is a
single line of English, well under the 160-character limit.
