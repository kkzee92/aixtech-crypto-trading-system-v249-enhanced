"""Enhanced adaptive multi-factor BTC trend strategy (v249)."""

from typing import Any, Dict
from .base import BaseStrategy


class BTCTrendStrategy(BaseStrategy):
    """Adaptive multi-horizon trend + momentum + regime + ADX/Ichimoku strategy for Bitcoin with dynamic weighted confluence."""

    def generate_signal(self, market_snapshot: Dict[str, Any]) -> Dict[str, Any]:
        close = market_snapshot.get("close", 0)
        ema20 = market_snapshot.get("ema20", close)
        ema50 = market_snapshot.get("ema50", close)
        ema200 = market_snapshot.get("ema200", close)
        rsi = market_snapshot.get("rsi", 50)
        stoch_rsi = market_snapshot.get("stoch_rsi", 0.5)
        macd_hist = market_snapshot.get("macd_hist", 0)
        atr = market_snapshot.get("atr", close * 0.02)
        bb_deviation = market_snapshot.get("bb_deviation", 0.0)
        volume_ratio = market_snapshot.get("volume_ratio", 1.0)
        obv_trend = market_snapshot.get("obv_trend", 1.0)
        vwap = market_snapshot.get("vwap", close)
        supertrend_bullish = market_snapshot.get("supertrend_bullish", False)
        adx = market_snapshot.get("adx", 20.0)
        ichimoku_bullish = market_snapshot.get("ichimoku_bullish", False)
        anomaly_score = market_snapshot.get("anomaly_score", 0.0)
        regime = market_snapshot.get("regime", "unknown")

        atr_pct = atr / close if close else 0.02
        # Adaptive anomaly threshold slightly looser in high vol
        anomaly_threshold = 0.60 + min(0.12, atr_pct * 2.2)

        # Anomaly veto
        if anomaly_score > anomaly_threshold:
            return {
                "action": "hold",
                "confidence": 0.95,
                "size_hint": 0.0,
                "rationale": "High anomaly score detected — standing aside (adaptive threshold)",
                "metadata": {"asset_class": "BTC", "style": "multi-factor-v249", "anomaly": True, "confluence_score": 0.0, "adx": adx, "ichimoku": ichimoku_bullish},
            }

        # Multi-horizon trend alignment + Supertrend + ADX + Ichimoku strength
        bullish_align = close > ema20 > ema50 > ema200 and supertrend_bullish and adx > 21 and ichimoku_bullish
        bearish_align = close < ema20 < ema50 < ema200 and not supertrend_bullish and adx > 21 and not ichimoku_bullish

        # Momentum (RSI + StochRSI + MACD) and volume/OBV/VWAP/BB confirmation
        momentum_ok = (42 < rsi < 76 and stoch_rsi > 0.32 and macd_hist > 0) if bullish_align else (24 < rsi < 58 and stoch_rsi < 0.68 and macd_hist < 0)
        volume_ok = volume_ratio > 0.82 and obv_trend > 0.93
        vwap_ok = (close > vwap) if bullish_align else (close < vwap)
        bb_ok = (bb_deviation > -0.85) if bullish_align else (bb_deviation < 0.85)

        # Dynamic weighted confluence score (v249) — boost align/momentum/ichimoku in high ADX
        base_weights = {"align": 0.20, "momentum": 0.17, "volume": 0.13, "vwap": 0.13, "bb": 0.09, "regime": 0.11, "adx": 0.09, "ichimoku": 0.08}
        adx_boost = min(0.06, (adx - 18) / 90) if adx > 18 else 0
        weights = {k: v + (adx_boost if k in ("align", "momentum", "adx", "ichimoku") else 0) for k, v in base_weights.items()}
        # Normalize
        total_w = sum(weights.values())
        weights = {k: v / total_w for k, v in weights.items()}

        confirmations = {
            "align": 1.0 if (bullish_align or bearish_align) else 0.0,
            "momentum": 1.0 if momentum_ok else 0.0,
            "volume": min(1.0, max(0.0, (volume_ratio - 0.65) / 0.65) * (obv_trend / 1.08)),
            "vwap": 1.0 if vwap_ok else 0.0,
            "bb": 1.0 if bb_ok else 0.0,
            "regime": 1.0 if regime == "trending" else 0.22,
            "adx": min(1.0, adx / 38),
            "ichimoku": 1.0 if ichimoku_bullish == bullish_align or (not ichimoku_bullish and bearish_align) else 0.0,
        }
        confluence_score = sum(weights[k] * confirmations[k] for k in weights)

        min_confluence = 0.58 if atr_pct < 0.032 else 0.64  # adaptive

        if regime == "trending" and bullish_align and momentum_ok and volume_ok and vwap_ok and confluence_score > min_confluence:
            action = "buy"
            confidence = min(0.94, 0.46 + confluence_score * 0.45 + (volume_ratio - 1) * 0.025)
            size_hint = min(0.022, 0.008 + (atr / close) * 0.26 * confluence_score * (adx / 28))
            rationale = "Adaptive multi-horizon EMA + Supertrend + ADX + Ichimoku + dynamic weighted MACD/StochRSI/RSI momentum + volume/OBV/VWAP/BB in trending regime"
        elif regime == "trending" and bearish_align and momentum_ok and volume_ok and vwap_ok and confluence_score > min_confluence:
            action = "sell"
            confidence = min(0.89, 0.44 + confluence_score * 0.38)
            size_hint = min(0.022, 0.008 + (atr / close) * 0.26 * confluence_score * (adx / 28))
            rationale = "Adaptive multi-horizon EMA + Supertrend + ADX + Ichimoku + dynamic weighted momentum + volume/OBV/VWAP/BB in trending regime"
        else:
            action = "hold"
            confidence = 0.16
            size_hint = 0.0
            rationale = f"No clear adaptive multi-factor alignment (regime={regime}, RSI={rsi:.1f}, ADX={adx:.1f}, confluence={confluence_score:.2f}, Ichimoku={ichimoku_bullish})"

        return {
            "action": action,
            "confidence": round(confidence, 3),
            "size_hint": round(size_hint, 4),
            "rationale": rationale,
            "metadata": {
                "asset_class": "BTC",
                "style": "adaptive-multi-factor-trend-v249",
                "regime": regime,
                "anomaly_score": anomaly_score,
                "confluence_score": round(confluence_score, 3),
                "atr_pct": round(atr_pct, 4),
                "adx": round(adx, 1),
                "ichimoku_bullish": ichimoku_bullish,
                "indicators": {
                    "ema_align": bullish_align or bearish_align,
                    "supertrend": supertrend_bullish,
                    "rsi": rsi,
                    "stoch_rsi": stoch_rsi,
                    "macd_hist": macd_hist,
                    "volume_ratio": volume_ratio,
                    "obv_trend": obv_trend,
                    "vwap_dev": (close - vwap) / close if close else 0,
                    "bb_deviation": bb_deviation,
                },
            },
        }
