from fastapi import FastAPI, HTTPException, Depends, Query
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from typing import Optional, Dict, Any
from sqlalchemy.orm import Session

from veritip.store.db import get_db, init_db
from veritip.store.models import Tip, Verdict
from veritip.ingestion.queue import process_tip_pipeline

from veritip.api.broker_widget import router as widget_router
from veritip.bot.whatsapp_bot import router as bot_router

app = FastAPI(
    title="Veritip API",
    description="Real-time Pump-and-Dump verification API for retail stock investors.",
    version="1.0.0"
)

app.include_router(widget_router)
app.include_router(bot_router)



# Enable CORS for broker widgets and external integrations
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Startup event to initialize database schema
@app.on_event("startup")
def startup_event():
    init_db()

class TipCheckRequest(BaseModel):
    text: str = Field(..., description="The raw stock tip text or YouTube transcript to check.")
    channel: Optional[str] = Field(None, description="The Telegram channel name or YouTube URL.")
    sender: Optional[str] = Field(None, description="The username or handle of the tip sender.")
    language: str = Field("en", description="Target language code: 'en' (English), 'hi' (Hindi), 'ta' (Tamil), or 'te' (Telugu).")

@app.post("/check-tip", summary="Submit a tip for real-time verification and scoring.")
def check_tip(request: TipCheckRequest):
    if not request.text.strip():
        raise HTTPException(status_code=400, detail="Tip text cannot be empty.")
    try:
        # Run pipeline
        result = process_tip_pipeline(
            raw_text=request.text,
            channel=request.channel,
            default_sender=request.sender
        )
        
        # Extract verdict matching the requested language
        lang = request.language.lower()
        verdicts = result["verdicts"]
        selected_verdict = verdicts.get(lang, verdicts.get("en", ""))
        
        return {
            "tip_id": result["tip_id"],
            "ticker": result["ticker"],
            "sender": result["sender"],
            "channel": result["channel"],
            "manipulation_score": result["manipulation_score"],
            "risk_level": result["risk_level"],
            "contributions": result["contributions"],
            "verdict": selected_verdict,
            "all_verdicts": verdicts,  # Include all translations in response
            "timestamp": result["timestamp"]
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Pipeline error: {str(e)}")

@app.get("/verdict/{tip_id}", summary="Retrieve a stored verdict by Tip ID.")
def get_verdict(tip_id: int, db: Session = Depends(get_db)):
    tip = db.query(Tip).filter(Tip.id == tip_id).first()
    if not tip:
        raise HTTPException(status_code=404, detail="Tip not found.")
        
    verdict = db.query(Verdict).filter(Verdict.tip_id == tip_id).first()
    if not verdict:
        raise HTTPException(status_code=404, detail="Verdict not yet generated for this tip.")
        
    return {
        "tip_id": tip.id,
        "ticker": tip.ticker,
        "sender": tip.sender,
        "channel": tip.channel,
        "manipulation_score": verdict.manipulation_score,
        "risk_level": "HIGH RISK" if verdict.manipulation_score >= 0.75 else "MODERATE RISK" if verdict.manipulation_score >= 0.40 else "LOW RISK",
        "is_registered_advisor": verdict.is_registered_advisor,
        "has_volume_anomaly": verdict.has_volume_anomaly,
        "has_signature_match": verdict.has_signature_match,
        "verdicts": {
            "en": verdict.verdict_english,
            "hi": verdict.verdict_hindi,
            "ta": verdict.verdict_tamil,
            "te": verdict.verdict_telugu
        },
        "generated_at": verdict.generated_at.isoformat()
    }

@app.get("/health", summary="API health status.")
def health_check():
    return {"status": "healthy", "service": "veritip-api"}
