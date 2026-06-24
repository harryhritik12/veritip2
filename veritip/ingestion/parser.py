import re
import json
from typing import Dict, Any, Optional
from veritip.config import settings
from veritip.llm import generate_gemini_text

# A list of common Indian stock tickers and names for heuristic matching
KNOWN_TICKERS = {
    "TATASTEEL": ["tata steel", "tatasteel", "tata-steel"],
    "RELIANCE": ["reliance", "reliance industries", "ril"],
    "INFY": ["infosys", "infy", "infosys ltd"],
    "ZOMATO": ["zomato", "zomato ltd"],
    "GTLINFRA": ["gtl infra", "gtlinfra", "gtl infrastructure"],
    "TCS": ["tcs", "tata consultancy services"],
    "HDFCBANK": ["hdfc", "hdfc bank", "hdfcbank"],
    "ICICIBANK": ["icici", "icici bank", "icicibank"],
    "ITC": ["itc", "itc ltd"],
    "SBI": ["sbi", "state bank of india", "sbin"]
}

def regex_parse_tip(text: str, default_sender: Optional[str] = None) -> Dict[str, Any]:
    """Helper method to parse tip text using regex rules and matching dictionaries."""
    text_lower = text.lower()
    
    # 1. Identify Ticker
    detected_ticker = "Nifty / Options"  # Default if general advisory
    for ticker, aliases in KNOWN_TICKERS.items():
        if any(alias in text_lower for alias in aliases) or ticker.lower() in text_lower:
            detected_ticker = ticker
            break
            
    if detected_ticker == "Nifty / Options":
        # Fallback: scan for capital word symbols of 3-10 chars (e.g. INFY, TATAMOTORS)
        matches = re.findall(r'\b[A-Z]{3,10}\b', text)
        if matches:
            # Pick first match that isn't a common English word or buzzword
            stop_words = {"BUY", "CMP", "SELL", "TARGET", "NSE", "BSE", "SEBI", "CALL", "PUT"}
            for match in matches:
                if match not in stop_words:
                    detected_ticker = match
                    break

    # 2. Extract Price / Target
    price = None
    # Look for targets first (high priority)
    target_match = re.search(r'(?:target|tg|tgt|target price)\s*(?:of|is|:)?\s*(\d+(?:\.\d+)?)', text_lower)
    if target_match:
        price = float(target_match.group(1))
    else:
        # Fallback to CMP or general price
        cmp_match = re.search(r'(?:cmp|current price|buy at)\s*(?:of|is|:)?\s*(\d+(?:\.\d+)?)', text_lower)
        if cmp_match:
            price = float(cmp_match.group(1))
        else:
            # Fallback: any floating point or integer number above 1.0 (excluding standard numbers)
            numbers = re.findall(r'\b\d+(?:\.\d+)?\b', text)
            if numbers:
                # Check numbers that aren't dates or percentages
                for num in numbers:
                    val = float(num)
                    if 1.0 < val < 100000.0:  # Sensible stock price range
                        price = val
                        break

    # 3. Extract Sender Handle
    sender = default_sender
    sender_match = re.search(r'(@\w+)', text)
    if sender_match:
        sender = sender_match.group(1)
    elif not sender:
        sender = "@anonymous_tipster"

    # 4. Synthesize Claim
    claim = text.strip()

    return {
        "ticker": detected_ticker,
        "price": price,
        "sender": sender,
        "claim": claim
    }

def parse_tip(text: str, default_sender: Optional[str] = None) -> Dict[str, Any]:
    """
    Parses a raw text tip to extract structured attributes:
    {ticker: str, price: Optional[float], sender: str, claim: str}
    Uses Gemini API if key is present, otherwise falls back to rule-based parser.
    """
    if not settings.GEMINI_API_KEY:
        return regex_parse_tip(text, default_sender)
        
    # Use Gemini API to structure
    try:
        prompt = (
            "You are an expert NLP parser. Parse the following stock tip and extract:\n"
            "- ticker (The stock symbol traded on NSE/BSE, e.g. TATASTEEL, RELIANCE, or 'Nifty / Options' if indices)\n"
            "- price (The target price mentioned, or current price, as a float, or null if none)\n"
            "- sender (The handle, username, or speaker name, e.g. @multibagger_calls, or '@anonymous_tipster' if not found)\n"
            "- claim (A concise summary of the claim being made about the stock)\n\n"
            "Return ONLY a raw JSON object with these keys: 'ticker', 'price', 'sender', 'claim'. "
            "Do not wrap in markdown or any other text.\n\n"
            f"Tip text:\n\"\"\"\n{text}\n\"\"\""
        )
        
        # Clean response text in case it wraps in ```json ... ```
        response_text = generate_gemini_text(prompt)
        if response_text.startswith("```"):
            # strip markdown fence
            response_text = re.sub(r'^```(?:json)?\n|```$', '', response_text, flags=re.MULTILINE).strip()
            
        data = json.loads(response_text)
        
        # Ensure fallback sender if none extracted
        if not data.get("sender"):
            data["sender"] = default_sender or "@anonymous_tipster"
            
        return data
    except Exception as e:
        print(f"Gemini parsing failed with error: {e}. Falling back to Regex parser.")
        return regex_parse_tip(text, default_sender)
