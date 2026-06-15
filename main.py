from fastapi import FastAPI, Request
import requests

app = FastAPI()

SPRING_BOOT_URL = "http://localhost:8070"

@app.post("/events")
async def create_event(request: Request):

    data = await request.json()

    print("EVENT RECEIVED IN GATEWAY")
    print(data)

    response = requests.post(
        f"{SPRING_BOOT_URL}/events",
        json=data
    )

    return response.json()