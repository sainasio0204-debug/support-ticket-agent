
from sqlalchemy import Column, Integer, String, Text, DateTime, Boolean, func
from database import Base


class Ticket(Base):
    __tablename__ = "tickets"

    id = Column(Integer, primary_key=True, index=True)

    # Customer's ticket details
    subject = Column(String(255), nullable=False)
    message = Column(Text, nullable=False)
    customer_id = Column(String(100), nullable=True)

    # Classification results
    category = Column(String(100), nullable=True)
    priority = Column(String(30), nullable=True)
    sentiment = Column(String(30), nullable=True)
    ai_response = Column(Text, nullable=True)
    review_status = Column(String(20), nullable=False, default="pending")

    # Human review decision
    escalate = Column(Boolean, nullable=False, default=False)

    # Ticket tracking
    status = Column(String(30), nullable=False, default="new")
    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )
