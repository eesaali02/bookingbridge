from pydantic import BaseModel, EmailStr, Field
from typing import Literal
from datetime import datetime

class User(BaseModel):
    id: int = Field(gt= 0, description="The unique identifier for the user, must be greater than 0.")
    name: str
    email: EmailStr

class Service(BaseModel):
    id: int = Field(gt= 0, description="The unique identifier for the service, must be greater than 0.")
    name: str
    price: float = Field(ge= 0, description="The price of the service, must be greater than 0.")
    currency: str = Field(min_length=3, max_length=3, description="The currency of the service price, must be a 3-character ISO currency code.")
    duration_minutes: int = Field(gt= 0, description="The duration of the service in minutes, must be greater than 0.")   

class Booking(BaseModel):
    booking_id: int
    user: User
    service: Service
    appointment_date_time: datetime
    event_type: Literal["booking.created", "booking.updated", "booking.cancelled"]
    status: Literal["confirmed", "pending", "cancelled"]