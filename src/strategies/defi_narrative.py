"""DeFi narrative + technical strategy stub (v249)."""

from typing import Any, Dict
from .base import BaseStrategy


class DeFiNarrativeStrategy(BaseStrategy):
    """Higher-risk DeFi with on-chain/TVL proxies + technical filters (v249)."""

    def generate_signal(self, market_snapshot: Dict[str, Any]) -> Dict[str, Any]:
        tvl_change = market_snapshot.get("tvl_change", 0.0)
        adx = market_snapshot.get("adx", 20.0)
        ichimoku_bullish = market_snapshot.get("ichimoku_bullish", False)
        anomaly_score = market_snapshot.get("anomaly_score", 0.0)
        volume_ratio = market_snapshot.get("volume_ratio", 1.0)
        liquidity = market_snapshot.get("liquidity_usd", 0)

        if anomaly_score > 0.55 or liquidity < 800_000:
            return {"action": "hold", "confidence": 0.94, "size_hint": 0.0, "rationale": "Anomaly or insufficient DeFi liquidity", "metadata": {"asset_class": "DeFi", "style": "v249"}}

        if tvl_change > 0.02 and adx > 20 and ichimoku_bullish and volume_ratio > 0.95:
            action = "buy"
            confidence = 0.70
            size_hint = 0.008
            rationale = "DeFi TVL expansion + ADX/Ichimoku technical confirmation (higher risk controls apply)"
        else:
            action = "hold"
            confidence = 0.30
            size_hint = 0.0
            rationale = "No clear DeFi narrative + technical alignment"

        return {
            "action": action,
            "confidence": confidence,
            "size_hint": size_hint,
            "rationale": rationale,
            "metadata": {"asset_class": "DeFi", "style": "narrative-technical-v249", "tvl_change": tvl_change, "adx": adx},
        }
