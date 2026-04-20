

from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.templating import Jinja2Templates
from fastapi import Body
from mcp_tools import get_new_nse_listings
from email_utils import send_email


app = FastAPI()

# ✅ FIX HERE
templates = Jinja2Templates(directory="templates")


@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})




@app.get("/check")
def check_listings():
    data = get_new_nse_listings()
    if data:
        return {"status": "New listings found", "data": data}
    else:
        return {"status": "No new listings", "data": []}


# New endpoint to send listings to a receiver
from fastapi import Request
from fastapi import status
from fastapi import BackgroundTasks
from typing import List

@app.post("/send_email")
async def send_email_endpoint(
    payload: dict = Body(...),
    background_tasks: BackgroundTasks = None
):
    receiver = payload.get("receiver")
    listings = payload.get("listings")
    if not receiver or not listings:
        return JSONResponse({"status": "Missing receiver or listings"}, status_code=400)
    # Send each listing as a separate email (demo)
    for listing in listings:
        background_tasks.add_task(send_email, listing, receiver)
    return {"status": f"Emails sent to {receiver}"}