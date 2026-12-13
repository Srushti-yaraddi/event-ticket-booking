
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.booking import Booking
from app.models.event import Event
from app.models.user import User
from app.schemas.booking import BookingCreate, BookingResponse

router = APIRouter(
    prefix="/api/bookings",
    tags=["Bookings"]
)


# Create a ticket booking
@router.post("/", response_model=BookingResponse,
             status_code=status.HTTP_201_CREATED)
def create_booking(
    booking: BookingCreate,
    db: Session = Depends(get_db)
):

    # Check whether user exists
    user = db.query(User).filter(
        User.id == booking.user_id
    ).first()

    if not user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    # Check whether event exists
    event = db.query(Event).filter(
        Event.id == booking.event_id
    ).first()

    if not event:
        raise HTTPException(
            status_code=404,
            detail="Event not found"
        )

    # Check available seats
    if event.available_seats < booking.tickets:
        raise HTTPException(
            status_code=400,
            detail="Not enough seats available"
        )

    # Calculate total price
    total_price = event.ticket_price * booking.tickets

    # Create booking
    new_booking = Booking(
        user_id=booking.user_id,
        event_id=booking.event_id,
        tickets=booking.tickets,
        total_price=total_price,
        status="confirmed"
    )

    # Reduce available seats
    event.available_seats -= booking.tickets

    db.add(new_booking)
    db.commit()
    db.refresh(new_booking)

    return new_booking


# Get all bookings
@router.get("/", response_model=list[BookingResponse])
def get_bookings(db: Session = Depends(get_db)):

    bookings = db.query(Booking).all()

    return bookings


# Get booking by ID
@router.get("/{booking_id}", response_model=BookingResponse)
def get_booking(booking_id: int, db: Session = Depends(get_db)):

    booking = db.query(Booking).filter(
        Booking.id == booking_id
    ).first()

    if not booking:
        raise HTTPException(
            status_code=404,
            detail="Booking not found"
        )

    return booking



# Cancel a booking
@router.delete("/{booking_id}")
def cancel_booking(
    booking_id: int,
    db: Session = Depends(get_db)
):

    # Find booking
    booking = db.query(Booking).filter(
        Booking.id == booking_id
    ).first()

    if not booking:
        raise HTTPException(
            status_code=404,
            detail="Booking not found"
        )

    # Check whether already cancelled
    if booking.status == "cancelled":
        raise HTTPException(
            status_code=400,
            detail="Booking is already cancelled"
        )

    # Find associated event
    event = db.query(Event).filter(
        Event.id == booking.event_id
    ).first()

    if not event:
        raise HTTPException(
            status_code=404,
            detail="Associated event not found"
        )

    # Restore available seats
    event.available_seats += booking.tickets

    # Update booking status
    booking.status = "cancelled"

    db.commit()

    return {
        "message": "Booking cancelled successfully",
        "booking_id": booking.id,
        "status": booking.status,
        "returned_seats": booking.tickets
    }
