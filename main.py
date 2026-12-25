from fastapi import FastAPI, Request
from schemas import Booking
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

app = FastAPI()

@app.exception_handler(RequestValidationError)
def validation_exception_handler(request: Request, exc: RequestValidationError):

    details = [
        {
            "field": ".".join(str(x) for x in error["loc"][1:]), #Filter out the first element which is 'body'
            "problem": error["msg"] #Add the error message to the details list
        }
        for error in exc.errors() #loop through the errors and create a list of dictionaries with the field and problem keys
    ]
    return JSONResponse(
        status_code=422,
        content={
            "error": {
                "code": "validation_error",
                "message": "The payload is not valid.",
                "details": details
            }
        }
    )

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