from typing import Dict, Any, Optional
from veritip.config import settings
from veritip.llm import generate_gemini_text
from veritip.translator.i18n.templates import I18N_TEMPLATES

def get_static_verdict(ticker: str, score: float, risk_level: str, contributions: Dict[str, Any], language: str) -> str:
    """Fallback generator to assemble a plain-text verdict from localized templates."""
    lang = language.lower()
    if lang not in I18N_TEMPLATES:
        lang = "en"
        
    tpl = I18N_TEMPLATES[lang]
    
    # Determine general verdict summary based on score
    if score >= 0.75:
        summary = tpl["verdicts"]["high"]
    elif score >= 0.40:
        summary = tpl["verdicts"]["moderate"]
    else:
        summary = tpl["verdicts"]["low"]
        
    # Build list of active risk warning points
    warnings = []
    
    if contributions.get("unregistered_source", False):
        warnings.append(tpl["indicators"]["unregistered"])
    else:
        warnings.append(tpl["indicators"]["registered"])
        
    if contributions.get("volume_anomaly_detected", False):
        warnings.append(tpl["indicators"]["volume_anomaly"])
        
    if contributions.get("filings_risk_score", 0.0) > 0.0:
        warnings.append(tpl["indicators"]["filings_risk"])
        
    if contributions.get("language_signature_score", 0.0) >= 0.40:
        warnings.append(tpl["indicators"]["signature_match"])
        
    bullet_prefix = "• " if lang == "en" else " - "
    warnings_list_str = "\n".join([f"{bullet_prefix}{w}" for w in warnings])
    
    output = (
        f"=== {tpl['title']} ===\n"
        f"{tpl['ticker_label']}: {ticker}\n"
        f"{tpl['score_label']}: {score} / 1.0\n"
        f"{tpl['risk_level_label']}: {risk_level}\n\n"
        f"{summary}\n\n"
        f"{'Key Factors' if lang == 'en' else 'मुख्य कारक'}:\n"
        f"{warnings_list_str}"
    )
    return output

def generate_localized_verdict(
    ticker: str,
    score: float,
    risk_level: str,
    contributions: Dict[str, Any],
    language: str = "en"
) -> str:
    """
    Generates a localized explanation of the manipulation risk.
    Uses Gemini API if a key is present, otherwise falls back to static templates.
    """
    if not settings.GEMINI_API_KEY:
        return get_static_verdict(ticker, score, risk_level, contributions, language)
        
    try:
        # Translate language name to localized terms
        lang_names = {
            "en": "English",
            "hi": "Hindi (हिंदी)",
            "ta": "Tamil (தமிழ்)",
            "te": "Telugu (తెలుగు)"
        }
        target_lang = lang_names.get(language.lower(), "English")
        
        prompt = (
            f"You are Veritip, an AI system that protects retail stock investors from pump-and-dump fraud.\n"
            f"Generate a clear, punchy, plain-language 'Risk Card' verdict warning for the stock '{ticker}' in {target_lang}.\n\n"
            f"Risk Parameters:\n"
            f"- Ticker: {ticker}\n"
            f"- Manipulation Score: {score} / 1.0\n"
            f"- Risk Category: {risk_level}\n"
            f"- Unregistered Sender: {contributions.get('unregistered_source', False)}\n"
            f"- Volume/Price Anomaly Detected: {contributions.get('volume_anomaly_detected', False)}\n"
            f"- Filings Risk (Pledge / Holding): {contributions.get('filings_risk_score', 0.0) > 0.0}\n"
            f"- Manipulative Hype Words Detected: {contributions.get('language_signature_score', 0.0) >= 0.40}\n\n"
            f"Instructions:\n"
            f"1. Keep it brief (under 120 words).\n"
            f"2. Use appropriate local terms (e.g. in Hindi, explain that the sender is not registered with SEBI and shares are pledged/girvi).\n"
            f"3. Start with a clear warning level. Use emojis to make it visual (e.g., 🚨 for High Risk, ⚠️ for Moderate Risk, ✅ for Low Risk).\n"
            f"4. Focus on warning the user why they should be careful. Do not generate code or JSON, only the final text message."
        )
        
        return generate_gemini_text(prompt)
    except Exception as e:
        print(f"Gemini translation failed: {e}. Falling back to static template.")
        return get_static_verdict(ticker, score, risk_level, contributions, language)
