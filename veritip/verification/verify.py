from typing import Dict, Any
from veritip.verification.sebi_registry import check_sebi_registration
from veritip.verification.filings_client import get_corporate_filings

def verify_tip_sources(sender: str, ticker: str, raw_text: str) -> Dict[str, Any]:
    """
    Coordinates verification steps:
    1. Checks the sender's SEBI registry status.
    2. Pulls exchange filings and shareholding statistics for the stock.
    Returns aggregated verification data.
    """
    sebi_info = check_sebi_registration(sender, raw_text)
    filings_info = get_corporate_filings(ticker)
    
    return {
        "sender": sender,
        "ticker": ticker,
        "is_registered_advisor": sebi_info["is_registered"],
        "sebi_registration_number": sebi_info["registration_number"],
        "sebi_registered_name": sebi_info["registered_name"],
        "corporate_filings": filings_info
    }
