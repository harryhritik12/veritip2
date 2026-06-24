import unittest
import os
import sys

# Add root folder to path to import modules correctly
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from veritip.ingestion.parser import regex_parse_tip
from veritip.verification.sebi_registry import check_sebi_registration
from veritip.verification.filings_client import get_corporate_filings
from veritip.pattern.volume_anomaly import check_volume_anomaly
from veritip.pattern.signature_model import analyze_signature
from veritip.pattern.score import calculate_manipulation_score
from veritip.ingestion.queue import process_tip_pipeline

class TestVeritipCore(unittest.TestCase):
    
    def test_regex_parser(self):
        """Test extraction of sender, price, and ticker from raw tip text."""
        text = "⚡️ URGENT: BUY GTLINFRA at CMP 1.8. Target price is 5.0!! Sent by @wealth_guard."
        parsed = regex_parse_tip(text)
        
        self.assertEqual(parsed["ticker"], "GTLINFRA")
        self.assertEqual(parsed["price"], 5.0)
        self.assertEqual(parsed["sender"], "@wealth_guard")
        self.assertIn("CMP 1.8", parsed["claim"])

    def test_sebi_registry_lookup(self):
        """Test SEBI registry verification logic."""
        # 1. Registered handle
        info1 = check_sebi_registration("@wealth_guard")
        self.assertTrue(info1["is_registered"])
        self.assertEqual(info1["registration_number"], "INA000009876")
        
        # 2. Extracting registration number from text
        text = "Check out Reliance RIL. I am registered with SEBI: INA120004561."
        info2 = check_sebi_registration("@any_sender", text)
        self.assertTrue(info2["is_registered"])
        self.assertEqual(info2["registration_number"], "INA120004561")
        
        # 3. Unregistered
        info3 = check_sebi_registration("@anonymous_pnd")
        self.assertFalse(info3["is_registered"])

    def test_filings_client(self):
        """Test filings metric lookup."""
        # Verify specific shell/pledge metrics for GTLINFRA
        filings = get_corporate_filings("GTLINFRA")
        self.assertTrue(filings["is_shell_company_risk"])
        self.assertEqual(filings["promoter_pledged_pct"], 100.0)
        
        # Verify stable hash-based metrics for unknown ticker
        filings_unknown = get_corporate_filings("MYSTOCK")
        self.assertIn("promoter_holding_pct", filings_unknown)

    def test_volume_anomaly_detector(self):
        """Test volume anomaly flagging logic."""
        # Verify GTLINFRA triggers anomaly
        anomaly = check_volume_anomaly("GTLINFRA")
        self.assertTrue(anomaly["has_anomaly"])
        self.assertGreater(anomaly["volume_spike_ratio"], 3.0)
        
        # Verify TATASTEEL is clean
        clean = check_volume_anomaly("TATASTEEL")
        self.assertFalse(clean["has_anomaly"])

    def test_signature_model(self):
        """Test manipulative language matching."""
        manipulative_text = "BUY IMMEDIATELY!!! 100% guaranteed returns. Operator action is massive. Next multibagger!!"
        sig = analyze_signature(manipulative_text)
        self.assertTrue(sig["has_signature_match"])
        self.assertGreaterEqual(sig["signature_score"], 0.75)
        
        clean_text = "Analysis of Reliance Industries indicates strong support at 2400. Accumulate for long-term."
        sig_clean = analyze_signature(clean_text)
        self.assertFalse(sig_clean["has_signature_match"])

    def test_manipulation_scoring(self):
        """Test scoring engine with weights and mitigation factors."""
        # Unregistered high-risk pump-and-dump
        verification = {"is_registered_advisor": False, "corporate_filings": {"is_shell_company_risk": True, "promoter_pledged_pct": 100.0, "promoter_holding_pct": 5.0}}
        volume = {"has_anomaly": True, "volume_spike_ratio": 9.4}
        signature = {"signature_score": 0.8}
        
        score_details = calculate_manipulation_score(verification, volume, signature)
        self.assertGreaterEqual(score_details["manipulation_score"], 0.75)
        self.assertEqual(score_details["risk_level"], "HIGH RISK (Potential Pump-and-Dump)")
        
        # Registered advisor mitigation
        verification_registered = {"is_registered_advisor": True, "corporate_filings": {"is_shell_company_risk": False, "promoter_pledged_pct": 0.0, "promoter_holding_pct": 50.0}}
        score_mitigated = calculate_manipulation_score(verification_registered, volume, signature)
        self.assertLessEqual(score_mitigated["manipulation_score"], 0.3)

    def test_full_pipeline(self):
        """Test integration of entire pipeline from raw text input."""
        tip_text = "🚀🚀 GEM ALERT: BUY GTLINFRA target 5.0!! 100% guaranteed profit. Operator active. 🚀🚀"
        result = process_tip_pipeline(
            raw_text=tip_text,
            channel="Test Channel",
            default_sender="@scam_promoter"
        )
        
        self.assertEqual(result["ticker"], "GTLINFRA")
        self.assertGreaterEqual(result["manipulation_score"], 0.75)
        self.assertIn("verdicts", result)
        self.assertIn("en", result["verdicts"])
        self.assertIn("hi", result["verdicts"])

if __name__ == "__main__":
    unittest.main()
