# main.py
from fastapi import FastAPI, Request, HTTPException
from agents import Runner
from ag import triage_agent # Import your agent
import os
import requests

app = FastAPI()

# WhatsApp API credentials
WHATSAPP_TOKEN = os.getenv("WHATSAPP_TOKEN")
PHONE_NUMBER_ID = os.getenv("PHONE_NUMBER_ID")

@app.post("/webhook")
async def whatsapp_webhook(request: Request):
    data = await request.json()
    
    # 1. Extract the user's message and phone number
    try:
        entry = data['entry'][0]['changes'][0]['value']
        if 'messages' in entry:
            message_text = entry['messages'][0]['text']['body']
            sender_phone = entry['messages'][0]['from']
            
            # 2. Run the Agent
            # The Agents SDK manages the context automatically if you use a persistent runner
            # For a simple stateless demo:
            result = await Runner.run(triage_agent, input=message_text)
            
            # 3. Send the Agent's response back to WhatsApp
            send_whatsapp_message(sender_phone, result.final_output)
            
    except KeyError:
        pass # Handle non-message events (status updates, etc.)

    return {"status": "ok"}

@app.get("/webhook")
async def verify_webhook(request: Request):
    """Verifies the webhook with Meta (required for setup)"""
    if request.query_params.get("hub.verify_token") == "MY_UNIQUE_VERIFY_TOKEN":
        return int(request.query_params.get("hub.challenge"))
    raise HTTPException(status_code=403, detail="Invalid token")

def send_whatsapp_message(to, text):
    url = f"https://graph.facebook.com/v17.0/{PHONE_NUMBER_ID}/messages"
    headers = {
        "Authorization": f"Bearer {WHATSAPP_TOKEN}",
        "Content-Type": "application/json"
    }
    data = {
        "messaging_product": "whatsapp",
        "to": to,
        "text": {"body": text}
    }
    requests.post(url, headers=headers, json=data)
