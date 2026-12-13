
from fastapi import FastAPI

from app.database import Base, engine
from app import models
from app.routes.auth import router as auth_router
from app.routes.events import router as events_router
from app.routes.booking import router as booking_router
from fastapi.middleware.cors import CORSMiddleware

# Initialize database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Event Ticket Booking System",
    description="Backend API for event ticket booking",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://127.0.0.1:5500",
        "http://localhost:5500"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
# Register authentication routes
app.include_router(auth_router)

app.include_router(events_router)

app.include_router(booking_router)


@app.get("/api/health")
def health_check():
    return {
        "status": "success",
        "message": "Event Ticket Booking API is running"
    }
