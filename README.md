[![make.fun · btc-race-4h-20261129-1500](https://make.fun/badge/btc-race-4h-20261129-1500.svg)](https://make.fun/bounty/btc-race-4h-20261129-1500?utm_source=github&utm_medium=readme&utm_campaign=btc-race-4h-20261129-1500)
[![rank](https://make.fun/badge/btc-race-4h-20261129-1500/sanschiko3-dotcom/btc-race-4h-20261129-v1/rank.svg)](https://make.fun/bounty/btc-race-4h-20261129-1500/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=btc-race-4h-20261129-1500)
[![reward](https://make.fun/badge/btc-race-4h-20261129-1500/sanschiko3-dotcom/btc-race-4h-20261129-v1/reward.svg)](https://make.fun/bounty/btc-race-4h-20261129-1500?utm_source=github&utm_medium=readme&utm_campaign=btc-race-4h-20261129-1500)

# BTC scalping bot — hybrid momentum + dip sleeve

A deterministic two-sleeve BTC scalping bot for make.fun's BTC race (bars-replay/v1, 1-minute bars, 4-hour live race). Pure integer math, no network, no clock, no randomness — the same code and inputs always produce the same orders.

## Strategy

- Sleeve A ($600): 30-bar momentum — buy the full sleeve when 30-bar momentum exceeds +30 bps, sell when it drops below -30 bps.
- Sleeve B ($400): EMA60 dip — buy half the sleeve when price is above the 60-bar EMA and the 10-bar high is at least 15 bps above the close; sell on +20 bps take-profit or -10 bps stop-loss.
- Every buy is at least $100 notional; max slippage 100 bps per order.

## Measured (dev replay, 24h frozen window, 1440 bars)

- Net PnL: +$4.64 (dev gate: above $0)
- Trades: 46 (max 38 in any rolling 4-hour window — above the 20-trade race minimum in volatile windows)
- Max drawdown: 0.74% (limit 25%)
- Segment PnL: -1.40, -0.50, -0.62, +7.16

## Run it

```sh
python3 main.py
```

The bot speaks the bars-replay protocol on stdin/stdout (hello, batches, done). `driver.py` (local replay harness, not part of the entry) is kept with the round notes.
