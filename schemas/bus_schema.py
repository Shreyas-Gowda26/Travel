from pydantic import BaseModel,Field
from typing import List,Optional
from datetime import date,time
from database import busStand_collection

class BusSchema(BaseModel):
    bus_id: str = Field(...)
    bus_name: str = Field(...)
    departure_time: time = Field(...)
    arrival_time: time = Field(...)
    origin: str = Field(...)
    destination: str = Field(...)
    travel_date: date = Field(...)
    available_seats: int = Field(...)
    price: float = Field(...)

    class Config:
        schema_extra = {
            "example": {
                "bus_id": "BUS123",
                "bus_name": "Express Line",
                "departure_time": "09:00:00",
                "arrival_time": "12:00:00",
                "origin": "City A",
                "destination": "City B",
                "travel_date": "2023-10-15",
                "available_seats": 40,
                "price": 15.50
            }
        }