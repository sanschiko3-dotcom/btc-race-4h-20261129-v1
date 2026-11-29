import os
import sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "vendor"))
import makefun_bars

SYMBOL = "CBBTC"
WINDOW = 5
MOMENTUM_BPS = 20
MAX_HOLD_BARS = 60
history = []
hold_bars = 0


def on_batch(state, batch):
    global hold_bars
    if state.warming_up:
        return []
    bar = batch["bars"][0] if batch.get("bars") else None
    if not bar:
        return []
    close = int(bar["c"])
    history.append(close)
    held = state.positions.get(SYMBOL)
    if held:
        hold_bars += 1
    else:
        hold_bars = 0
    if len(history) <= WINDOW:
        return []
    prior = history[-WINDOW - 1]
    momentum_bps = (close - prior) * 10000 / prior
    if held and (momentum_bps < 0 or hold_bars >= MAX_HOLD_BARS):
        return [{"side": "sell", "symbol": SYMBOL, "qty": str(held.qty), "max_slippage_bps": 100}]
    if not held and momentum_bps > MOMENTUM_BPS:
        notional = min(state.cash * 20 // 100, state.cash)
        if notional >= 100_000_000:
            return [{"side": "buy", "symbol": SYMBOL,
                     "notional_quote_units": str(notional), "max_slippage_bps": 100}]
    return []


makefun_bars.run(on_batch)
