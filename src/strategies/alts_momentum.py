"""Enhanced momentum strategy for major alts (v249)."""

from typing import Any, Dict
from .base import BaseStrategy


class AltsMomentumStrategy(BaseStrategy):
    """Liquidity-aware momentum with relative strength, OBV/ADX, and Ichimoku (v249)."""

    def generate_signal(self, market_snapshot: Dict[str, Any]) -> Dict[str, Any]:
        rsi = market_snapshot.get("rsi", 50)
        volume_ratio = market_snapshot.get("volume_ratio", 1.0)
        obv_trend = market_snapshot.get("obv_trend", 1.0)
        relative = market_snapshot.get("relative_strength_btc", 1.0)
        adx = market_snapshot.get("adx", 20.0)
        ichimoku_bullish = market_snapshot.get("ichimoku_bullish", False)
        anomaly_score = market_snapshot.get("anomaly_score", 0.0)
        liquidity = market_snapshot.get("liquidity_usd", 0)

        if anomaly_score > 0.63 or liquidity < 1_200_000:
            return {"action": "hold", "confidence": 0.93, "size_hint": 0.0, "rationale": "Anomaly or low liquidity", "metadata": {"asset_class": "Alts", "style": "v249"}}

        if rsi > 54 and volume_ratio > 1.08 and obv_trend > 1.01 and relative > 1.04 and adx > 22 and ichimoku_bullish:
            action = "buy"
            confidence = 0.80
            size_hint = 0.011
            rationale = "Alt momentum with volume/OBV, relative strength, ADX and Ichimoku confirmation"
        else:
            action = "hold"
            confidence = 0.23
            size_hint = 0.0
            rationale = "Insufficient alt momentum alignment"

        return {
            "action": action,
            "confidence": confidence,
            "size_hint": size_hint,
            "rationale": rationale,
            "metadata": {"asset_class": "Alts", "style": "momentum-v249", "adx": adx, "obv_trend": obv_trend, "ichimoku_bullish": ichimoku_bullish},
        }
