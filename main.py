from dataclasses import dataclass
from typing import List, Optional

@dataclass
class Signal:
    symbol: str
    side: str
    entry: float
    take_profit: float
    stop_loss: float

def sma(values: List[float], window: int) -> Optional[float]:
    if len(values) < window:
        return None
    return sum(values[-window:]) / window

def latest_crossover_signal(symbol: str, prices: List[float], fast: int = 3, slow: int = 5) -> Optional[Signal]:
    if len(prices) < slow + 1:
        return None
    prev_fast = sma(prices[:-1], fast)
    prev_slow = sma(prices[:-1], slow)
    curr_fast = sma(prices, fast)
    curr_slow = sma(prices, slow)
    if None in (prev_fast, prev_slow, curr_fast, curr_slow):
        return None
    if prev_fast <= prev_slow and curr_fast > curr_slow:
        entry = prices[-1]
        return Signal(symbol, 'BUY', round(entry, 2), round(entry * 1.02, 2), round(entry * 0.99, 2))
    if prev_fast >= prev_slow and curr_fast < curr_slow:
        entry = prices[-1]
        return Signal(symbol, 'SELL', round(entry, 2), round(entry * 0.98, 2), round(entry * 1.01, 2))
    return None

def main() -> None:
    market = {
        'BTC': [100, 101, 102, 101, 103, 105, 106, 104, 107, 109, 108, 110],
        'ETH': [50, 49, 48, 49, 51, 52, 51, 53, 55, 54, 56, 57],
    }
    for symbol, prices in market.items():
        sig = latest_crossover_signal(symbol, prices)
        if sig:
            print(f'[{sig.side}] {sig.symbol} entry={sig.entry} TP={sig.take_profit} SL={sig.stop_loss}')
        else:
            print(f'[HOLD] {symbol} no crossover')

if __name__ == '__main__':
    main()
