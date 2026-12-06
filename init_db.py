
from database import engine, Base
from models import Ticket

# Create all tables defined in our models
Base.metadata.create_all(bind=engine)

print("PostgreSQL tables created successfully!")
print("Table: tickets")
