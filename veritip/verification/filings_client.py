import zlib
from typing import Dict, Any

# Pre-defined filings indicators for mock tickers
MOCK_FILINGS_DATABASE = {
    "TATASTEEL": {
        "promoter_holding_pct": 33.9,
        "promoter_pledged_pct": 0.0,
        "has_recent_insider_deals": False,
        "has_abnormal_promoter_selling": False,
        "is_shell_company_risk": False
    },
    "RELIANCE": {
        "promoter_holding_pct": 50.3,
        "promoter_pledged_pct": 0.0,
        "has_recent_insider_deals": True,  # normal insider deals
        "has_abnormal_promoter_selling": False,
        "is_shell_company_risk": False
    },
    "GTLINFRA": {
        "promoter_holding_pct": 3.3,
        "promoter_pledged_pct": 100.0,  # 100% promoter shares pledged
        "has_recent_insider_deals": True,
        "has_abnormal_promoter_selling": True,
        "is_shell_company_risk": True
    },
    "INFY": {
        "promoter_holding_pct": 14.8,
        "promoter_pledged_pct": 0.0,
        "has_recent_insider_deals": False,
        "has_abnormal_promoter_selling": False,
        "is_shell_company_risk": False
    }
}

def get_corporate_filings(ticker: str) -> Dict[str, Any]:
    """
    Simulates pulling corporate filing parameters from NSE/BSE.
    If the ticker is in the mock DB, returns the mock flags.
    Otherwise, generates stable synthetic filing data using the ticker hash.
    """
    ticker_upper = ticker.upper().strip()
    if ticker_upper in MOCK_FILINGS_DATABASE:
        return MOCK_FILINGS_DATABASE[ticker_upper].copy()
        
    # Generate stable synthetic data using CRC32 hash of ticker
    h = zlib.crc32(ticker_upper.encode('utf-8'))
    
    # Deriving metrics
    promoter_holding_pct = float(20.0 + (h % 60))  # 20% to 80%
    promoter_pledged_pct = float((h % 15) if (h % 3 == 0) else 0.0)  # sometimes pledged
    has_recent_insider_deals = (h % 5 == 0)
    has_abnormal_promoter_selling = (h % 7 == 0)
    
    # High risk if holding is low and pledge is high
    is_shell_company_risk = (promoter_holding_pct < 15.0) or (promoter_pledged_pct > 50.0)
    
    return {
        "promoter_holding_pct": promoter_holding_pct,
        "promoter_pledged_pct": promoter_pledged_pct,
        "has_recent_insider_deals": has_recent_insider_deals,
        "has_abnormal_promoter_selling": has_abnormal_promoter_selling,
        "is_shell_company_risk": is_shell_company_risk
    }
