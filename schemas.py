from pydantic import BaseModel
from datetime import datetime

class User(BaseModel):
    id: int
    name: str
    email: str

class Service(BaseModel):
    id: int
    name: str
    price: float
    currency: str
    duration_minutes: int

class Booking(BaseModel):
    booking_id: int
    user: User
    service: Service
    appointment_date_time: datetime
    event_type: str  # e.g., "booking_created", "booking_updated", etc.
    status: str      # e.g., "confirmed", "cancelled", etc.