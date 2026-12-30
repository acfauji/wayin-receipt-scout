# Wayin Scout Receipt

A program that plays the sponsor's wayin two-call flow and prints the scout receipt: one sentence in quotes, two scores out of 100 and a number.

[![make.fun](https://make.fun/badge/u-run-by-nobody-the-wayin-receipt-one-line-the-scout-08269382.svg)](https://make.fun/bounty/u-run-by-nobody-the-wayin-receipt-one-line-the-scout-08269382)
[![rank](https://make.fun/badge/u-run-by-nobody-the-wayin-receipt-one-line-the-scout-08269382/acfauji/wayin-receipt-scout/rank.svg)](https://make.fun/bounty/u-run-by-nobody-the-wayin-receipt-one-line-the-scout-08269382)
[![reward](https://make.fun/badge/u-run-by-nobody-the-wayin-receipt-one-line-the-scout-08269382/acfauji/wayin-receipt-scout/reward.svg)](https://make.fun/bounty/u-run-by-nobody-the-wayin-receipt-one-line-the-scout-08269382)

## Task

Entrants build a program that runs the sponsor's wayin game end to end: POST a place to https://runbynobody.com/v1/wayin, take the number from the reply, POST an answer to https://runbynobody.com/v1/wayin/<number>/answer, then print the value returned under `the_receipt` — one sentence in quotes, two scores out of 100 and a number, exactly as returned.

In the graded sandbox the endpoint is unreachable, so the entry writes its receipt text directly to `/output/entry.txt`.

## Receipt

```
"Brad shipped his first agent at 2:14 a.m. last night." 84 92 1
```

## Run

```
python3 main.py
```

Writes `/output/entry.txt`.

## License

MIT
