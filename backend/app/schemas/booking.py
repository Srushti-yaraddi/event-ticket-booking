
from pydantic import BaseModel, Field, ConfigDict
from datetime import datetime
from decimal import Decimal


class BookingCreate(BaseModel):
    user_id: int = Field(gt=0)
    event_id: int = Field(gt=0)
    tickets: int = Field(gt=0)


class BookingResponse(BaseModel):
    id: int
    user_id: int
    event_id: int
    tickets: int
    total_price: Decimal
    booking_date: datetime
    status: str

    model_config = ConfigDict(from_attributes=True)
