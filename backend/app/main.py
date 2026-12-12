
from fastapi import FastAPI

app = FastAPI(
    title="Event Ticket Booking System",
    description="Backend API for event ticket booking",
    version="1.0.0"
)


@app.get("/api/health")
def health_check():
    return {
        "status": "success",
        "message": "Event Ticket Booking API is running"
    }
