
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.event import Event
from app.schemas.event import EventCreate, EventResponse

router = APIRouter(
    prefix="/api/events",
    tags=["Events"]
)


# Create a new event
@router.post("/", response_model=EventResponse,
             status_code=status.HTTP_201_CREATED)
def create_event(event: EventCreate, db: Session = Depends(get_db)):

    existing_event = db.query(Event).filter(
        Event.event_code == event.event_code
    ).first()

    if existing_event:
        raise HTTPException(
            status_code=400,
            detail="Event code already exists"
        )

    new_event = Event(**event.model_dump())

    db.add(new_event)
    db.commit()
    db.refresh(new_event)

    return new_event


# Get all events
@router.get("/", response_model=list[EventResponse])
def get_events(db: Session = Depends(get_db)):

    events = db.query(Event).all()

    return events


# Get event by ID
@router.get("/{event_id}", response_model=EventResponse)
def get_event(event_id: int, db: Session = Depends(get_db)):

    event = db.query(Event).filter(
        Event.id == event_id
    ).first()

    if not event:
        raise HTTPException(
            status_code=404,
            detail="Event not found"
        )

    return event



# Update an existing event
@router.put("/{event_id}", response_model=EventResponse)
def update_event(
    event_id: int,
    updated_event: EventCreate,
    db: Session = Depends(get_db)
):

    # Find event
    event = db.query(Event).filter(
        Event.id == event_id
    ).first()

    if not event:
        raise HTTPException(
            status_code=404,
            detail="Event not found"
        )

    # Check duplicate event code
    duplicate = db.query(Event).filter(
        Event.event_code == updated_event.event_code,
        Event.id != event_id
    ).first()

    if duplicate:
        raise HTTPException(
            status_code=400,
            detail="Event code already exists"
        )

    # Update event details
    for key, value in updated_event.model_dump().items():
        setattr(event, key, value)

    db.commit()
    db.refresh(event)

    return event
