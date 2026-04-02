from fastapi import APIRouter, Form, Response
from twilio.twiml.messaging_response import MessagingResponse
from app.services.dialogflow_cx_client import detect_intent_texts
import os

router = APIRouter()

@router.post("/whatsapp-webhook")
async def whatsapp_webhook(
    From: str = Form(...),
    Body: str = Form(...),
):
    """
    Webhook to receive WhatsApp messages via Twilio,
    forward to Dialogflow CX, and reply back via WhatsApp.
    """
    user_message = Body.strip()
    # Use the sender's phone number as the Dialogflow session ID
    session_id = From.replace("whatsapp:", "").replace("+", "")

    # Get response from Dialogflow CX
    df_responses = detect_intent_texts(session_id, user_message)

    # Build the reply text
    if df_responses:
        reply_text = "\n".join([r.get("text", "") for r in df_responses])
    else:
        reply_text = "Hello! I am Aarogya Saathi 🏥. How can I help you with your health today?"

    # Send back using Twilio TwiML response
    twiml = MessagingResponse()
    twiml.message(reply_text)

    return Response(content=str(twiml), media_type="application/xml")
