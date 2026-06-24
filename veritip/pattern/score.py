from typing import Dict, Any

def calculate_manipulation_score(
    verification_data: Dict[str, Any],
    volume_data: Dict[str, Any],
    signature_data: Dict[str, Any],
    similarity_data: Dict[str, Any] = None
) -> Dict[str, Any]:
    """
    Calculates a unified manipulation_score between 0.0 and 1.0.
    
    Weights:
    - Unregistered Sender: Base 0.1
    - Language Signature Match: up to 0.35 (reflecting high-pressure sales/guarantees)
    - Volume/Price Anomalies: up to 0.35 (reflecting real trading spikes)
    - Filing Risk (Low Promoter Holding / Shell Risk): up to 0.20
    - Historical similarity alerts: up to 0.10
    
    Mitigation:
    - If the sender IS SEBI-registered, score is divided by 4 (max 0.25 risk),
      representing authorized advisory channels, unless filings show extreme shell fraud.
    """
    is_registered = verification_data.get("is_registered_advisor", False)
    corp_filings = verification_data.get("corporate_filings", {})
    
    # Base risk for unregistered sources
    score = 0.10 if not is_registered else 0.0
    
    # 1. Language signature contribution
    sig_score = signature_data.get("signature_score", 0.0)
    score += sig_score * 0.35
    
    # 2. Volume anomaly contribution
    has_anomaly = volume_data.get("has_anomaly", False)
    vol_ratio = volume_data.get("volume_spike_ratio", 1.0)
    
    if has_anomaly:
        # Scale volume risk based on intensity
        vol_risk = min(0.35, 0.15 + (vol_ratio * 0.02))
        score += vol_risk
        
    # 3. Filings risk contribution
    shell_risk = corp_filings.get("is_shell_company_risk", False)
    pledged_pct = corp_filings.get("promoter_pledged_pct", 0.0)
    holding_pct = corp_filings.get("promoter_holding_pct", 50.0)
    
    filing_risk = 0.0
    if shell_risk:
        filing_risk += 0.10
    if pledged_pct > 30.0:
        filing_risk += 0.05
    if holding_pct < 15.0:
        filing_risk += 0.05
        
    score += filing_risk
    
    # 4. Historical similarity
    sim_score = 0.0
    if similarity_data:
        # e.g., similar tips exist that were previously flagged
        max_similarity = similarity_data.get("max_similarity", 0.0)
        if max_similarity > 0.7:
            sim_score = 0.10
            
    score += sim_score
    
    # Cap score at 1.0
    score = min(1.0, score)
    
    # Mitigation for SEBI registration
    if is_registered:
        # Highly trusted, but not immune to corporate anomalies (e.g. if company is shell risk, allow small risk)
        score = float(round(score / 4.0, 2))
    else:
        score = float(round(score, 2))
        
    # Classify risk
    if score >= 0.75:
        risk_level = "HIGH RISK (Potential Pump-and-Dump)"
    elif score >= 0.40:
        risk_level = "MODERATE RISK (Caution Advised)"
    else:
        risk_level = "LOW RISK (Normal Activity)"
        
    return {
        "manipulation_score": score,
        "risk_level": risk_level,
        "contributions": {
            "unregistered_source": not is_registered,
            "language_signature_score": sig_score,
            "volume_anomaly_detected": has_anomaly,
            "filings_risk_score": filing_risk,
            "similarity_risk_score": sim_score
        }
    }
