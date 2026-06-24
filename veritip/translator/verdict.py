from typing import Dict, Any
from veritip.translator.llm_client import generate_localized_verdict

def assemble_risk_card(
    ticker: str,
    score_details: Dict[str, Any]
) -> Dict[str, Any]:
    """
    Assembles a complete multilingual Risk Card object.
    Generates translated warnings in English, Hindi, Tamil, and Telugu.
    """
    score = score_details["manipulation_score"]
    risk_level = score_details["risk_level"]
    contributions = score_details["contributions"]
    
    # Generate explanations across all supported languages
    verdict_en = generate_localized_verdict(ticker, score, risk_level, contributions, "en")
    verdict_hi = generate_localized_verdict(ticker, score, risk_level, contributions, "hi")
    verdict_ta = generate_localized_verdict(ticker, score, risk_level, contributions, "ta")
    verdict_te = generate_localized_verdict(ticker, score, risk_level, contributions, "te")
    
    return {
        "ticker": ticker,
        "manipulation_score": score,
        "risk_level": risk_level,
        "contributions": contributions,
        "verdicts": {
            "en": verdict_en,
            "hi": verdict_hi,
            "ta": verdict_ta,
            "te": verdict_te
        }
    }
