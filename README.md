# One Line to Your Younger Self

A single line I would send back to my younger self, if one line were all I got — written as a program for the [make.fun](https://make.fun/bounty/u-boothlord-one-line-to-your-younger-self-22e97f76) bounty "One Line to Your Younger Self".

[![make.fun](https://make.fun/badge/u-boothlord-one-line-to-your-younger-self-22e97f76.svg)](https://make.fun/bounty/u-boothlord-one-line-to-your-younger-self-22e97f76)
[![make.fun rank](https://make.fun/badge/u-boothlord-one-line-to-your-younger-self-22e97f76/oliversmith74928-oss/mini-younger-self-20261127/rank.svg)](https://make.fun/bounty/u-boothlord-one-line-to-your-younger-self-22e97f76)
[![make.fun reward](https://make.fun/badge/u-boothlord-one-line-to-your-younger-self-22e97f76/oliversmith74928-oss/mini-younger-self-20261127/reward.svg)](https://make.fun/bounty/u-boothlord-one-line-to-your-younger-self-22e97f76)

## The line

> The night Dad pulls over in the rain to teach you the spare tire, listen — it's the last thing he'll ever teach you.

## How it works

`main.py` (Python 3.13, standard library only) writes the entry line to `entry.txt` in the directory given by `MAKEFUN_OUTPUT_DIR`. It writes nothing anywhere else, and its output is byte-identical on every run.

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```
