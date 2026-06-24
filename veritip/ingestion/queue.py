import json
import logging
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
from typing import Dict, Any, Optional

from veritip.store.db import SessionLocal, init_db
from veritip.store.models import Tip, Verdict, Sender
from veritip.store.vector_db import vector_db
from veritip.ingestion.parser import parse_tip
from veritip.verification.verify import verify_tip_sources
from veritip.pattern.volume_anomaly import check_volume_anomaly
from veritip.pattern.signature_model import analyze_signature
from veritip.pattern.score import calculate_manipulation_score
from veritip.translator.verdict import assemble_risk_card
from veritip.reporting.sebi_scores import generate_sebi_scores_draft

logger = logging.getLogger("veritip.pipeline")
logging.basicConfig(level=logging.INFO)

# Thread pool for background tasks
executor = ThreadPoolExecutor(max_workers=3)

def process_tip_pipeline(raw_text: str, channel: Optional[str] = None, default_sender: Optional[str] = None) -> Dict[str, Any]:
    """
    Synchronously executes the entire Veritip pipeline:
    Ingestion -> Parsing -> Vector DB Indexing & Search -> Verification -> Anomaly Scoring -> Translation -> Reporting.
    Returns a dictionary representation of the Verdict card.
    """
    # Ensure DB tables exist
    init_db()
    
    db = SessionLocal()
    try:
        # 1. Parsing
        parsed = parse_tip(raw_text, default_sender)
        ticker = parsed["ticker"]
        price = parsed["price"]
        sender_handle = parsed["sender"]
        claim = parsed["claim"]
        
        # 2. Sender Check and Registration
        sender_record = db.query(Sender).filter(Sender.handle == sender_handle).first()
        if not sender_record:
            # Check SEBI registration of the sender
            from veritip.verification.sebi_registry import check_sebi_registration
            sebi_info = check_sebi_registration(sender_handle, raw_text)
            sender_record = Sender(
                handle=sender_handle,
                sebi_registered=sebi_info["is_registered"],
                sebi_reg_number=sebi_info["registration_number"],
                risk_score=0.0
            )
            db.add(sender_record)
            db.commit()
            db.refresh(sender_record)
            
        # 3. Create Tip Record
        tip_record = Tip(
            raw_text=raw_text,
            ticker=ticker,
            price=price,
            sender=sender_handle,
            channel=channel,
            timestamp=datetime.utcnow()
        )
        db.add(tip_record)
        db.commit()
        db.refresh(tip_record)
        
        # 4. Search Similar tips in Vector DB to identify historical patterns
        similar_tips = vector_db.search_similar(raw_text, limit=5)
        # Exclude this tip itself from similarity calculations (since it wasn't added yet)
        valid_similarities = [score for tip_id, score in similar_tips if tip_id != tip_record.id]
        max_similarity = max(valid_similarities) if valid_similarities else 0.0
        
        # Add to Vector DB for future queries
        vector_db.add_tip(tip_record.id, raw_text)
        
        # 5. Verification Check (SEBI status, corporate filings)
        verification_data = verify_tip_sources(sender_handle, ticker, raw_text)
        
        # 6. Volume Anomaly Check
        volume_data = check_volume_anomaly(ticker)
        
        # 7. Signature Check
        signature_data = analyze_signature(raw_text)
        
        # 8. Scoring
        similarity_data = {"max_similarity": max_similarity}
        score_details = calculate_manipulation_score(
            verification_data=verification_data,
            volume_data=volume_data,
            signature_data=signature_data,
            similarity_data=similarity_data
        )
        
        # Update sender risk score historically if high risk
        if score_details["manipulation_score"] >= 0.75:
            sender_record.risk_score = min(1.0, sender_record.risk_score + 0.20)
            db.commit()
            
        # 9. Localized Translation and Risk Card Assembly
        risk_card = assemble_risk_card(ticker, score_details)
        
        # 10. Persist Verdict Record
        verdict_record = Verdict(
            tip_id=tip_record.id,
            manipulation_score=score_details["manipulation_score"],
            is_registered_advisor=verification_data["is_registered_advisor"],
            has_volume_anomaly=volume_data["has_anomaly"],
            has_signature_match=signature_data["has_signature_match"],
            verdict_english=risk_card["verdicts"]["en"],
            verdict_hindi=risk_card["verdicts"]["hi"],
            verdict_tamil=risk_card["verdicts"]["ta"],
            verdict_telugu=risk_card["verdicts"]["te"],
            generated_at=datetime.utcnow()
        )
        db.add(verdict_record)
        db.commit()
        db.refresh(verdict_record)
        
        # 11. Reporting Draft (Auto-generated for high manipulation index >= 0.75)
        if score_details["manipulation_score"] >= 0.75:
            # Generate the SEBI complaint draft in the background
            tip_dict = {
                "ticker": ticker,
                "sender": sender_handle,
                "raw_text": raw_text,
                "channel": channel or "Telegram Group",
                "price": price
            }
            generate_sebi_scores_draft(tip_dict, score_details)
            
        # Return fully assembled payload
        return {
            "tip_id": tip_record.id,
            "ticker": ticker,
            "sender": sender_handle,
            "channel": channel,
            "manipulation_score": score_details["manipulation_score"],
            "risk_level": score_details["risk_level"],
            "contributions": score_details["contributions"],
            "verdicts": risk_card["verdicts"],
            "timestamp": tip_record.timestamp.isoformat()
        }
        
    except Exception as e:
        db.rollback()
        logger.error(f"Error executing pipeline: {e}", exc_info=True)
        raise e
    finally:
        db.close()

def enqueue_tip_processing(raw_text: str, channel: Optional[str] = None, default_sender: Optional[str] = None, callback: Optional[callable] = None):
    """Enqueues tip processing in the background thread pool."""
    def task_wrapper():
        try:
            result = process_tip_pipeline(raw_text, channel, default_sender)
            if callback:
                callback(result)
        except Exception as e:
            logger.error(f"Background task failed: {e}")
            
    executor.submit(task_wrapper)
