import logging
from fastapi import APIRouter, Request, Query, HTTPException
from fastapi.responses import PlainTextResponse
from typing import Dict, Any

from veritip.config import settings
from veritip.ingestion.queue import process_tip_pipeline

logger = logging.getLogger("veritip.bot")
router = APIRouter(prefix="/bot", tags=["WhatsApp Bot"])

@router.get("/webhook", response_class=PlainTextResponse)
def verify_webhook(
    hub_mode: str = Query(None, alias="hub.mode"),
    hub_challenge: str = Query(None, alias="hub.challenge"),
    hub_verify_token: str = Query(None, alias="hub.verify_token")
):
    """
    Handles Meta's Webhook verification challenge.
    Verifies that the verification token matches the configuration.
    """
    if hub_mode == "subscribe" and hub_verify_token == settings.WHATSAPP_VERIFY_TOKEN:
        logger.info("WhatsApp webhook verified successfully.")
        return hub_challenge
        
    logger.warning("WhatsApp webhook verification failed.")
    raise HTTPException(status_code=403, detail="Verification token mismatch.")

@router.post("/webhook")
async def receive_message(request: Request):
    """
    Receives incoming WhatsApp messages from Meta API.
    Parses the message text, executes the Veritip pipeline, and logs/returns the response card.
    """
    payload = await request.json()
    logger.info(f"Received WhatsApp webhook payload: {payload}")
    
    # Extract message details from standard Meta payload
    try:
        entry = payload.get("entry", [])[0]
        change = entry.get("changes", [])[0]
        value = change.get("value", {})
        message = value.get("messages", [])[0]
        
        from_number = message.get("from")
        msg_type = message.get("type")
        
        if msg_type == "text":
            body = message.get("text", {}).get("body", "")
            
            # Execute tip check pipeline
            # Treat from_number as the sender handle for tracing
            sender_handle = f"wa_{from_number}"
            result = process_tip_pipeline(
                raw_text=body,
                channel="WhatsApp Direct Message",
                default_sender=sender_handle
            )
            
            # Formulate response template. We send English and Hindi together
            verdict_en = result["verdicts"]["en"]
            verdict_hi = result["verdicts"]["hi"]
            
            reply_text = (
                f"{verdict_en}\n"
                f"----------------------\n"
                f"{verdict_hi}"
            )
            
            # Log the simulated reply that would be sent via WhatsApp Cloud API
            simulate_whatsapp_send(from_number, reply_text)
            
        return {"status": "success"}
    except (IndexError, KeyError) as e:
        logger.error(f"Error parsing WhatsApp payload: {e}")
        # Return 200 to prevent Meta from retrying failed messages continuously
        return {"status": "ignored", "reason": "invalid_payload_format"}

def simulate_whatsapp_send(to_number: str, text: str):
    """Logs the POST request payload that would be sent to WhatsApp Cloud API."""
    payload = {
        "messaging_product": "whatsapp",
        "recipient_type": "individual",
        "to": to_number,
        "type": "text",
        "text": {
            "preview_url": False,
            "body": text
        }
    }
    logger.info("----------------------------------------------------------------------")
    logger.info(f"SIMULATED SEND TO WHATSAPP API (Recipient: {to_number}):")
    logger.info(f"Headers: Authorization: Bearer <WHATSAPP_TOKEN>")
    logger.info(f"Payload: {payload}")
    logger.info("----------------------------------------------------------------------")
