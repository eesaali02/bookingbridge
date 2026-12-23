from fastapi import FastAPI
from schemas import Booking

app = FastAPI()

@app.get("/hello")
def say_hello():
    return {"message": "Hello"}

@app.get("/health")
def health_check(): 
    return {"status": "ok"}

events = []
@app.post("/webhooks/bookings")
def receive_booking_event(event: Booking):
    events.append(event)
    return {"message": "Event received", "event": event}

@app.get("/events")
def get_events():
    return {"events": events}