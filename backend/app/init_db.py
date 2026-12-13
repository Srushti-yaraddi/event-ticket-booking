from app.database import Base, engine
from app.models import User, Event, Booking

Base.metadata.create_all(bind=engine)

print("Database tables created successfully!")