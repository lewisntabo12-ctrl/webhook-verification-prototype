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
