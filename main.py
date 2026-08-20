from fastapi import FastAPI

attendees = {
     "user_1": "not_checked_in",
     "user_2": "not_checked_in",
     "user_3": "not_checked_in"
}

app = FastAPI()
@app.post("/scan/{user_id}")
async def scan_badge(user_id: str):
    if user_id not in attendees:
        return {"error": "User not found"}
    if attendees[user_id] == "checked_in":
        return {"message": "Error: Attendee already checked in. No badge printed."}
    attendees[user_id] = "pending"
    return {
        "message": "Print request published to message queue.", 
        "current_status": attendees[user_id]
    }
@app.post("/webhook/")
async def webhook(payload: dict):
   user_id = payload.get("user_id")
   if not user_id or user_id not in attendees:
        return {"error": "User not found or missing from payload"}
   if payload.get("status") == "success":
        attendees[user_id] = "checked_in"
        return {"message": "Attendee checked in successfully.", "current_status": attendees[user_id]}
   else:
        attendees[user_id] = "not_checked_in"
        return {"message": "Error: Badge printing failed. Attendee not checked in.", "current_status": attendees[user_id]}
    