# Trading Strategies (v125)

## Multi-Factor Adaptive Framework
Each asset class receives a weighted combination of:
- RSI (relative strength)
- Bollinger %B (mean-reversion / breakout)
- Keltner Channel %B proxy
- MACD histogram (momentum)
- Stochastic Oscillator
- Williams %R
- CCI (Commodity Channel Index)
- ADX proxy (trend strength)
- Multi-horizon EMA (9/21/50/200) trend filter
- Volume delta proxy + volume confirmation
- Liquidity proxy (especially for DeFi)
- Adaptive threshold scaled by recent realized volatility, regime, ADX, and volume

### Asset-Class Weights (illustrative)
| Asset Class | RSI | BB | MACD | Stoch | CCI | Will%R | ADX | Threshold Multiplier |
|-------------|-----|----|------|-------|-----|--------|-----|----------------------|
| major       | 0.22|0.18| 0.20 | 0.13  | 0.09| 0.10   | 0.08| 1.0                  |
| mid_alt     | 0.22|0.18| 0.20 | 0.13  | 0.09| 0.10   | 0.08| 1.0                  |
| small_alt / high_vol | 0.22 | 0.16 | 0.10 | 0.22 | 0.10 | 0.12 | 0.08 | 1.3         |
| stable      | 0.16|0.42| 0.10 | 0.10  | 0.07| 0.10   | 0.05| 0.6                  |
| perp        | 0.22|0.16| 0.26 | 0.10  | 0.08| 0.10   | 0.08| 1.05                 |
| defi        | 0.20|0.18| 0.20 | 0.13  | 0.11| 0.10   | 0.08| 1.1                  |

Strong multi-horizon trend + ADX > 22 + volume confirmation reduces threshold. Weak ADX raises it. Signals are generated only when the composite score exceeds an adaptive threshold. All outputs are paper signals only.

## Risk Gates
- Volatility-scaled position sizing stubs
- Anomaly veto (residual, autocorrelation, entropy, spectral, Keltner-normalized)
- Rate limiter + circuit breaker on generation
- Differential privacy noise stubs on scores
- Audit of every demo run
