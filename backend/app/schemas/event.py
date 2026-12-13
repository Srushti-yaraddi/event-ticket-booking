
from pydantic import BaseModel, Field, ConfigDict
from datetime import datetime
from decimal import Decimal


class EventCreate(BaseModel):
    event_code: str = Field(min_length=2, max_length=50)
    name: str = Field(min_length=2, max_length=150)
    venue: str = Field(min_length=2, max_length=200)
    category: str = Field(min_length=2, max_length=50)
    date_time: datetime
    ticket_price: Decimal = Field(gt=0)
    available_seats: int = Field(ge=0)


class EventResponse(BaseModel):
    id: int
    event_code: str
    name: str
    venue: str
    category: str
    date_time: datetime
    ticket_price: Decimal
    available_seats: int

    model_config = ConfigDict(from_attributes=True)
