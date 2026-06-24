import re
from typing import Dict, Any, List
from veritip.config import settings

# Key phrases historically flagged in SEBI orders regarding social media pump-and-dumps
MANIPULATIVE_KEYWORDS = {
    "guaranteed_returns": [
        r"100%\s*(?:safe|guaranteed|returns|sure)", 
        r"no\s*risk", 
        r"returns?\s*guaranteed", 
        r"double\s*your\s*money", 
        r"risk\s*free"
    ],
    "urgency": [
        r"buy\s*(?:immediately|now|today|tomorrow)", 
        r"don\'?t\s*miss", 
        r"last\s*chance", 
        r"hurry", 
        r"target\s*in\s*\d+\s*(?:days?|hours?)"
    ],
    "hype": [
        r"multibagger", 
        r"jackpot", 
        r"rocket", 
        r"bomb\s*stock", 
        r"gem", 
        r"exclusive\s*tip"
    ],
    "operator_influence": [
        r"operator", 
        r"bulk\s*deal", 
        r"inside\s*(?:news|information)", 
        r"upper\s*circuit", 
        r"circuit\s*starter"
    ]
}

def analyze_signature(text: str) -> Dict[str, Any]:
    """
    Analyzes the text for manipulation language signatures.
    Returns:
      - signature_score: Float between 0.0 and 1.0
      - matched_categories: List of categories matched
      - matched_keywords: List of raw strings that triggered matching
      - has_signature_match: True if signature_score > 0.4
    """
    text_lower = text.lower()
    matched_categories = []
    matched_keywords = []
    
    total_categories = len(MANIPULATIVE_KEYWORDS)
    matched_count = 0
    
    for category, patterns in MANIPULATIVE_KEYWORDS.items():
        category_matched = False
        for pattern in patterns:
            matches = re.findall(pattern, text_lower)
            if matches:
                category_matched = True
                matched_keywords.extend(matches)
        
        if category_matched:
            matched_count += 1
            matched_categories.append(category)
            
    # Calculate score based on ratio of matched categories
    signature_score = matched_count / total_categories if total_categories > 0 else 0.0
    
    # Boost score slightly if multiple high-intensity keywords are repeated
    if len(matched_keywords) > 4:
        signature_score = min(1.0, signature_score + 0.15)
        
    return {
        "signature_score": float(round(signature_score, 2)),
        "matched_categories": matched_categories,
        "matched_keywords": list(set(matched_keywords)),
        "has_signature_match": signature_score >= 0.4
    }
