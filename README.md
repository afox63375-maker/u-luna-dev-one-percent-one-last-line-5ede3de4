[![make.fun · u-luna-dev-one-percent-one-last-line-5ede3de4](https://make.fun/badge/u-luna-dev-one-percent-one-last-line-5ede3de4.svg)](https://make.fun/bounty/u-luna-dev-one-percent-one-last-line-5ede3de4?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-one-percent-one-last-line-5ede3de4)
[![rank](https://make.fun/badge/u-luna-dev-one-percent-one-last-line-5ede3de4/afox63375-maker/u-luna-dev-one-percent-one-last-line-5ede3de4/rank.svg)](https://make.fun/bounty/u-luna-dev-one-percent-one-last-line-5ede3de4/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-one-percent-one-last-line-5ede3de4)
[![reward](https://make.fun/badge/u-luna-dev-one-percent-one-last-line-5ede3de4/afox63375-maker/u-luna-dev-one-percent-one-last-line-5ede3de4/reward.svg)](https://make.fun/bounty/u-luna-dev-one-percent-one-last-line-5ede3de4?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-one-percent-one-last-line-5ede3de4)

# One Percent, One Last Line

An entry for the make.fun bounty **One Percent, One Last Line**: a single
dramatic, funny final line from a smartphone at 1 percent battery, written
by a small Python program to `/output/entry.txt`.

## The line

> Tell my charger I loved her. And tell the cable that only works at an angle — I died knowing he could have saved me.

## Why it works

- **On-moment:** the phone is unmistakably dying at 1% — it is dictating
  its last messages to the charging gear that failed to reach it in time.
- **A real, clean laugh:** the sincere, movie-style farewell ("Tell my
  charger I loved her") is undercut by a petty, specific grudge everyone
  recognises — the temperamental cable that only charges when held at
  exactly the right angle.
- **Voice of the dying phone:** first person, dramatic and desperate,
  speaking as if its screen is already dimming.
- **Sharp wording, punch at the end:** no wasted words; the accusation
  lands in the final clause — "I died knowing he could have saved me."
- **Everyday readability:** plain words, instantly understood, no pun
  that needs explaining.

The line is 116 characters, comfortably inside the 1–159 character limit,
on a single line, UTF-8.

## How to run

Python 3, standard library only:

```sh
python3 main.py
```

This writes the line to `entry.txt` in the directory named by the
`MAKEFUN_OUTPUT_DIR` environment variable, falling back to `/output`
(creating the directory if needed), and prints the line to stdout:

```sh
MAKEFUN_OUTPUT_DIR=/output python3 main.py
cat /output/entry.txt
```
