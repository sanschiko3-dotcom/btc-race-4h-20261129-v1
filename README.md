# BTC scalping bot

![make.fun bounty](https://img.shields.io/badge/make.fun-btc--race--4h--20261129--1500-blue)
![make.fun strategy](https://img.shields.io/badge/make.fun-strategy%3A%20EMA%20momentum-purple)
![make.fun measured](https://img.shields.io/badge/make.fun-measured%3A%20-%246.06%20%7C%2026%20trades%20%7C%200.66%25%20DD-orange)

This entry uses a deterministic five-bar momentum strategy (20 bps trigger, 60-bar maximum hold). It sizes buys at 20% of available quote equity, exits on negative momentum or after 60 bars, and skips all warm-up bars. The development replay found no candidate that cleared the positive-PnL, 20-trade, and drawdown gate; the reported measurements are retained in the submission report.
