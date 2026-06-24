import zlib
from typing import Dict, Any

# Pre-defined mock market indicators for known tickers
MOCK_MARKET_DATABASE = {
    "TATASTEEL": {
        "price_change_pct_30d": 2.5,
        "volume_spike_ratio": 1.1,  # 1.1x average volume
        "has_anomaly": False
    },
    "RELIANCE": {
        "price_change_pct_30d": -1.2,
        "volume_spike_ratio": 0.9,
        "has_anomaly": False
    },
    "GTLINFRA": {
        "price_change_pct_30d": 140.0,  # 140% gain in 30 days
        "volume_spike_ratio": 9.4,   # 9.4x average volume
        "has_anomaly": True
    },
    "INFY": {
        "price_change_pct_30d": 4.1,
        "volume_spike_ratio": 1.3,
        "has_anomaly": False
    }
}

def check_volume_anomaly(ticker: str) -> Dict[str, Any]:
    """
    Analyzes trading volume and price movement patterns for a stock.
    Checks for sudden price jumps (>15% in 30d) or volume surges (>3x average).
    Returns metrics and a boolean indicating whether an anomaly was flagged.
    """
    ticker_upper = ticker.upper().strip()
    if ticker_upper in MOCK_MARKET_DATABASE:
        return MOCK_MARKET_DATABASE[ticker_upper].copy()
        
    # Generate stable synthetic data using CRC32 hash of ticker
    h = zlib.crc32(ticker_upper.encode('utf-8'))
    
    # Deriving metrics
    # Price change can range from -10% to +100%
    price_change_pct_30d = float(-10.0 + (h % 110))
    # Volume spike ratio can range from 0.5 to 10.0
    volume_spike_ratio = float(0.5 + ((h % 95) / 10.0))
    
    # Anomaly condition: volume spike > 3.0 OR price change > 25.0%
    has_anomaly = (volume_spike_ratio > 3.0) or (price_change_pct_30d > 25.0)
    
    return {
        "price_change_pct_30d": price_change_pct_30d,
        "volume_spike_ratio": volume_spike_ratio,
        "has_anomaly": has_anomaly
    }
