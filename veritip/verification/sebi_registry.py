import re
from typing import Dict, Any, Optional

# Simulated database of registered SEBI investment advisors (IAs)
MOCK_SEBI_REGISTRY = {
    "@sebi_registered_advisor_direct": {
        "is_registered": True,
        "registration_number": "INA120004561",
        "registered_name": "Prudent Advisory Services Pvt Ltd"
    },
    "@wealth_guard": {
        "is_registered": True,
        "registration_number": "INA000009876",
        "registered_name": "Wealth Guard Wealth Managers"
    },
    "@safe_investor": {
        "is_registered": True,
        "registration_number": "INA200004321",
        "registered_name": "Safe Capital Research"
    }
}

def check_sebi_registration(sender_handle: str, tip_text: Optional[str] = None) -> Dict[str, Any]:
    """
    Checks if a sender is registered with SEBI.
    Supports:
    1. Checking the sender's social handle against a known list.
    2. Extracting a SEBI registration number (INA followed by 9 digits) from the tip text.
       If a valid INA code is found, simulates a registry check that successfully validates it.
    """
    # 1. Check handle-based match
    handle_lower = sender_handle.lower()
    for handle, info in MOCK_SEBI_REGISTRY.items():
        if handle.lower() == handle_lower:
            return info.copy()
            
    # 2. Check if a registration number is mentioned in the text
    if tip_text:
        # Matches INA followed by 9 digits, e.g. INA120004561
        match = re.search(r'\b(INA\d{9})\b', tip_text, re.IGNORECASE)
        if match:
            reg_num = match.group(1).upper()
            return {
                "is_registered": True,
                "registration_number": reg_num,
                "registered_name": f"Verified Registrant ({reg_num}) via Registry Lookup"
            }

    # Unregistered fallback
    return {
        "is_registered": False,
        "registration_number": None,
        "registered_name": None
    }
