# aixtech-crypto-trading-system-v249-enhanced

**v249 Enhanced Paper-Only Cryptocurrency Trading Information System**

Multi-factor adaptive strategies tailored per asset class (BTC, ETH, Major Alts, Mid/Small Caps, Stables, DeFi), refined technical indicators with multi-horizon alignment, adaptive confluence scoring and dynamic weights (StochRSI, Supertrend proxy, VWAP, MACD histogram, Bollinger Band deviation, ADX trend strength, OBV volume proxy, Ichimoku cloud proxy), advanced anomaly detection, and strengthened zero-trust cyber/data security architecture incorporating AI-agent harness patterns, context redaction, and immutable audit chaining from zeekiankok92 and prior versions.

> **Educational / Research / Paper-Trading Framework Only**  
> This is **not** a production trading bot. Never use real API keys with withdrawal or transfer permissions. Prefer fully isolated paper trading, testnets, or simulated environments. The authors accept no liability for any losses.

## Key Enhancements in v249

- **Adaptive multi-factor strategies**: Dynamic weighted confluence scoring (regime/ADX/Ichimoku-aware), volatility-adjusted thresholds, refined multi-horizon (EMA + Supertrend + ADX + Ichimoku proxy), momentum (RSI/StochRSI/MACD), volume/OBV/VWAP/BB filters.
- **Improved asset-class specialization**: Distinct adaptive parameters for BTC (conservative, wider ATR + high ADX/Ichimoku preference), ETH (funding + relative), Alts (liquidity-ranked momentum + OBV), DeFi (higher controls + on-chain proxies).
- **Advanced anomaly & regime detection**: Pre-filters with dynamic thresholds; ADX + Ichimoku-based trend strength; regime-aware size scaling and weight adjustment.
- **Strengthened zero-trust & data security**: Redacted agent contexts only; no raw keys; deterministic risk gates with tighter ADX/liquidity; HMAC-chained immutable audit logs with correlation IDs and expanded metadata; multi-layer kill switches; input validation; AI-agent harness isolation patterns from zeekiankok92; expanded sensitive-key redaction.
- **New utilities**: Enhanced context redactor, stronger audit chaining, Ichimoku/OBV/ADX integration stubs, DeFi strategy module.
- **Builds on**: v248, prior aixtech series, and patterns from https://github.com/zeekiankok92.

## Architecture Overview

```
Data Ingestion (WebSocket + REST fallback + anomaly pre-filter + multi-source)
        ↓
Multi-Agent Analysis Layer (specialists — fully redacted snapshots only)
        ↓
Multi-Factor Strategy Modules (per asset class + adaptive indicators + dynamic weighted confluence)
        ↓
Deterministic Risk Gate (hard-coded rules + anomaly + volatility + ADX + confluence + liquidity + Ichimoku)
        ↓
Paper / Simulated Execution Engine
        ↓
Immutable Audit Log + State Store + Monitoring / Kill Switch
```

See `docs/` for detailed architecture, security, and strategy documentation.

## Asset-Class Strategies (Enhanced v249)

| Asset Class          | Primary Style                          | Key Indicators                              | Risk Profile |
|----------------------|----------------------------------------|---------------------------------------------|--------------|
| BTC                  | Adaptive multi-horizon trend + regime + ADX/Ichimoku | EMA, StochRSI, MACD, ATR, VWAP, BB, Supertrend, ADX, OBV, Ichimoku | Lower        |
| ETH                  | Trend + funding + relative strength    | EMA, RSI/StochRSI, MACD, Funding, ETH/BTC, ADX, Ichimoku | Medium       |
| Major Alts           | Momentum + relative strength ranking   | RSI, Volume/OBV, Correlation to BTC, ATR, BB, ADX, Ichimoku | Medium       |
| Mid/Small Caps       | High-vol breakout with liquidity filter| ATR, Volume surge, Spread, Supertrend, ADX, Ichimoku | Higher       |
| Stablecoins          | Peg deviation + yield monitoring       | Price deviation, Funding                   | Lowest       |
| DeFi tokens          | Technical + on-chain / narrative       | TVL proxy, Volume/OBV, Regime, Supertrend, BB, ADX, Ichimoku | Higher       |

## Quick Start (Paper Mode)

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

cp config/example.env .env
# Edit .env carefully — never commit secrets

python -m src.main --mode paper --strategy btc_trend
```

## Security Checklist (Zero-Trust Focus)

- [ ] API keys only in env / secrets manager; trade-only scope (no withdraw)
- [ ] Agents never receive raw credentials; use redaction utilities
- [ ] IP allowlisting + TLS 1.3 + certificate pinning where possible
- [ ] Pre-trade risk gates + anomaly thresholds active
- [ ] Kill switches tested at strategy, account, and platform levels
- [ ] Immutable audit logs with HMAC chaining or signed entries
- [ ] Regular key rotation and secret scanning in CI
- [ ] Dependency pinning + vulnerability scanning
- [ ] Agent isolation, redacted context, input validation (AI harness patterns from zeekiankok92)
- [ ] Encryption at rest for state; least-privilege access controls
- [ ] ADX/Ichimoku/regime filters to avoid low-strength entries
- [ ] Rate-limit and circuit-breaker stubs on data feeds

## Disclaimer

Cryptocurrency trading involves substantial risk of loss. This software is provided solely for educational and research purposes. No guarantees of profitability or safety are made.

## License

MIT License — see [LICENSE](LICENSE).
