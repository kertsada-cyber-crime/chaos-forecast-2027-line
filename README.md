# The 2027 Chaos Forecast Open

[![make.fun · u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b](https://make.fun/badge/u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b.svg)](https://make.fun/bounty/u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b)
[![rank](https://make.fun/badge/u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b/kertsada-cyber-crime/chaos-forecast-2027-line/rank.svg)](https://make.fun/bounty/u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b)
[![reward](https://make.fun/badge/u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b/kertsada-cyber-crime/chaos-forecast-2027-line/reward.svg)](https://make.fun/bounty/u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b)

## About

Entry for the [make.fun bounty "The 2027 Chaos Forecast Open"](https://make.fun/bounty/u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b):
a program that writes a single line forecasting how chaotic the 2027
economic crisis will be — a concrete scene, a number, and a thing a
person would say out loud when it happens.

## The line

> In 2027 the bank caps withdrawals at $40 a day; the man in line laughs, 'We're all millionaires now — in Monopoly money.'

## How it works

`main.py` (stdlib only) writes the line to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (fallback `/output/entry.txt`) and asserts
it stays within the gate's 1–140 character limit.

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
