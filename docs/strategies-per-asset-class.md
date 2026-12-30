# Trading Strategies by Asset Class (v249 Enhanced)

Strategies are modular, consume a normalized market snapshot (including multi-horizon indicators, StochRSI, Supertrend proxy, VWAP, MACD histogram, Bollinger Band deviation, ADX trend strength, OBV volume proxy, Ichimoku cloud proxy, anomaly flags, and regime), and emit structured signals with dynamic weighted confluence scores. They are designed for independent backtesting and portfolio-level composition under strict risk controls.

All strategies incorporate:
- Multi-horizon trend alignment (EMA + Supertrend proxy + ADX + Ichimoku proxy) with adaptive thresholds
- Momentum confirmation (RSI + StochRSI + MACD proxy)
- Volatility-aware sizing and thresholds (ATR + BB width)
- Volume / liquidity / VWAP / OBV filters
- Improved regime detection (trending vs ranging) with dynamic scoring and weight adjustment
- Anomaly pre-filter and dynamic weighted confluence scoring (ADX/Ichimoku-aware)
- Asset-class specific parameter tuning

## Bitcoin (BTC)

- **Primary**: Adaptive multi-horizon trend-following (EMA + Supertrend + ADX + Ichimoku alignment) with regime filter and dynamic weighted confluence scoring.
- **Secondary**: Mean-reversion in ranging regimes around VWAP or BB when StochRSI/MACD extreme (with tighter size and higher ADX/Ichimoku requirement).
- **Filters**: Funding extremes, open interest spikes, realized volatility (ATR), volume/OBV confirmation, VWAP/BB deviation, adaptive thresholds based on ATR % and ADX.
- **Risk**: Conservative size hints; wider stops relative to ATR. Lower overall heat. Adaptive size scaling. Prefer high ADX (>23) and Ichimoku confirmation for trend entries.

## Ethereum (ETH)

- Similar adaptive multi-horizon trend framework with added:
  - Perpetual funding rate awareness (stricter extremes)
  - ETH/BTC relative strength
  - Optional on-chain proxies (active addresses, gas trends)
  - MACD histogram + ADX + Ichimoku for momentum confirmation
- Slightly tighter parameters than BTC due to higher beta; adaptive confluence and OBV.

## Major Altcoins (Top ~20 excluding BTC/ETH)

- Relative strength / momentum ranking within basket with liquidity filters and OBV confirmation.
- Breakout on volume confirmation + multi-horizon + StochRSI/MACD/ADX/Ichimoku alignment + BB expansion.
- Correlation filters vs BTC to reduce pure beta.
- Dynamic sizing based on liquidity, ATR, confluence, and ADX.

## Mid- and Small-Cap Altcoins

- High-volatility breakout or mean-reversion with strict liquidity filters (min 24h volume, bid-ask spread).
- Smaller size hints and tighter daily loss limits.
- Avoid low-liquidity periods; Supertrend + BB + ADX + Ichimoku for confirmation; higher anomaly sensitivity.

## Stablecoins

- Peg deviation monitoring and cross-venue arbitrage detection.
- Funding / yield opportunity informational signals.
- Minimal risk allocation; used for capital efficiency.

## DeFi Tokens

- Technical multi-factor signals combined with on-chain / narrative proxies (TVL changes, governance, security events).
- Higher risk parameters; stronger drawdown controls and anomaly vetoes.
- Explicit handling of smart-contract risk in rationale.
- BB, Supertrend, ADX, Ichimoku, and OBV for volatility regime awareness; adaptive confluence.

## Portfolio-Level Rules (Applied After Individual Strategies)

- Maximum concurrent positions
- Maximum exposure per asset class
- Correlation-aware concentration limits
- Global daily / weekly drawdown kill switches
- Volatility targeting
- Anomaly score veto (if anomaly exceeds threshold, hold or flatten)
- Dynamic weighted confluence score minimums for size scaling (adjusted by ADX/Ichimoku/regime)
- Adaptive risk parameters based on overall market regime and trend strength

Every strategy signal must pass the deterministic risk gate before any paper order is considered.
