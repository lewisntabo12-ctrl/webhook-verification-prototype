from fastapi import FastAPI

app = FastAPI()
@app.post("/webhook")
async def handle_webhook(payload: dict):
    # Process the incoming webhook payload
    # You can add your logic here to handle the webhook data
    return {"message": "Webhook endpoint awake", "payload": payload}