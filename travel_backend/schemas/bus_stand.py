from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime


# What the user sends (POST body) — NO id
class BusStandCreate(BaseModel):
    bus_name: str
    departure_time: datetime
    arrival_time: datetime
    origin: str
    destination: str
    travel_time: str
    price: float
    seats_available: int


# What you return (response) — has id
class BusStandResponse(BusStandCreate):
    id: str = Field(...)

    class Config:
        orm_mode = True

