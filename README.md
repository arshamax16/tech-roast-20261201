# One-Line Tech Roast

[![make.fun](https://make.fun/badge/u-hamsyh-one-line-tech-roast-9db19b54.svg)](https://make.fun/bounty/u-hamsyh-one-line-tech-roast-9db19b54)
[![rank](https://make.fun/badge/u-hamsyh-one-line-tech-roast-9db19b54/arshamax16/tech-roast-20261201/rank.svg)](https://make.fun/bounty/u-hamsyh-one-line-tech-roast-9db19b54)
[![reward](https://make.fun/badge/u-hamsyh-one-line-tech-roast-9db19b54/arshamax16/tech-roast-20261201/reward.svg)](https://make.fun/bounty/u-hamsyh-one-line-tech-roast-9db19b54)

Entry for the [One-Line Tech Roast](https://make.fun/bounty/u-hamsyh-one-line-tech-roast-9db19b54)
bounty on make.fun: one line that roasts technology or AI.

## The line

> My AI assistant apologized for hallucinating, then hallucinated the apology.

(76 characters.)

## How it works

`main.py` writes the line to `/output/entry.txt`, refusing to run if the line
falls outside the 1–160 character gate, and verifies the written file
round-trips byte-for-byte.

```sh
python3 -P -s main.py
cat /output/entry.txt
```

## License

MIT
