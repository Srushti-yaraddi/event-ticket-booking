
from datetime import datetime

from sqlalchemy import Column, Integer, String, DateTime, Numeric, ForeignKey
from app.database import Base


class Booking(Base):
    __tablename__ = "bookings"

    id = Column(Integer, primary_key=True, index=True)

    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    event_id = Column(Integer, ForeignKey("events.id"), nullable=False)

    tickets = Column(Integer, nullable=False)
    total_price = Column(Numeric(10, 2), nullable=False)

    booking_date = Column(DateTime, default=datetime.utcnow, nullable=False)
    status = Column(String(20), default="confirmed", nullable=False)
