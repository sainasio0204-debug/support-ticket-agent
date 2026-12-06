
# from fastapi import FastAPI
# from pydantic import BaseModel

# app = FastAPI(title="Support Ticket Triage Agent")


# # Define the structure of an incoming support ticket
# class TicketRequest(BaseModel):
#     subject: str
#     message: str
#     customer_id: str


# # Check whether our API is running
# @app.get("/")
# def home():
#     return {
#         "message": "Support Ticket Agent is running"
#     }


# # Receive a new support ticket
# @app.post("/tickets")
# def create_ticket(ticket: TicketRequest):
#     return {
#         "status": "received",
#         "subject": ticket.subject,
#         "message": ticket.message,
#         "customer_id": ticket.customer_id
#     }









from fastapi import FastAPI, Depends, HTTPException
from pydantic import BaseModel
from sqlalchemy.orm import Session

from database import SessionLocal, engine, Base
from models import Ticket
from rag import search_faq, SIMILARITY_THRESHOLD
from llm import generate_response

app = FastAPI(title="Support Ticket Triage Agent")

# Ensure the ticket table exists
Base.metadata.create_all(bind=engine)


# Request format for incoming tickets
class TicketRequest(BaseModel):
    subject: str
    message: str
    customer_id: str


# Create a database session for each request
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def classify_ticket(subject: str, message: str):
    text = f"{subject} {message}".lower()

    # 1. Classify the category
    
    if any(word in text for word in ["refund", "charged", "payment", "billing"]):
        category = "Billing"
    elif any(word in text for word in ["subscription", "upgrade plan", "downgrade plan", "cancel plan", "premium plan"]):
        category = "Subscription"
    elif any(word in text for word in ["login", "password", "account", "sign in"]):
        category = "Account"
    elif any(word in text for word in [
        "error", "crash", "bug", "not working",
        "service down", "service is down",
        "system down", "application down",
        "outage", "unavailable",
        "cannot access", "can't access"
    ]):
        category = "Technical"
    else:
        category = "General"


    # 2. Detect negative sentiment
    negative_words = [
        "angry", "ridiculous", "terrible",
        "unacceptable", "furious", "hate"
    ]
    negative = any(word in text for word in negative_words)
    sentiment = "Negative" if negative else "Neutral"

    # 3. Assign priority
    urgent_words = [
    "urgent", "immediately", "asap",
    "critical", "can't access", "cannot access"
    ]

    outage_words = [
        "service down", "service is down",
        "system down", "application down",
        "outage"
    ]

    high_priority = (
        negative
        or any(word in text for word in urgent_words)
        or any(word in text for word in outage_words)
    )

    priority = "High" if high_priority else "Normal"

    # 4. Decide whether human review is needed
    sensitive_words = [
    # Legal complaints
        "legal", "lawsuit", "lawyer", "attorney",
        "sue your company", "take legal action",

    # Fraud and payment security
        "fraud", "stolen card", "card stolen",
        "unauthorized transaction", "unauthorised transaction",
        "identity theft",

    # Cybersecurity
        "data breach", "security breach",
        "hacked", "account takeover",
        "unauthorized access", "unauthorised access","without permission",
        "exposed data"
    ]
    escalate = (
        category == "Billing"
        or negative
        or any(word in text for word in sensitive_words)
        or any(word in text for word in outage_words)
    )

    return {
        "category": category,
        "priority": priority,
        "sentiment": sentiment,
        "escalate": escalate
    }


@app.get("/")
def home():
    return {"message": "Support Ticket Agent is running"}


@app.post("/tickets")
def create_ticket(
    ticket: TicketRequest,
    db: Session = Depends(get_db)
):
    classification = classify_ticket(
        ticket.subject,
        ticket.message
    )
    
    relevant_faqs, distances = search_faq(
        f"{ticket.subject} {ticket.message}",
        return_scores=True
    )

    if distances and distances[0] <= SIMILARITY_THRESHOLD:
        ai_response = generate_response(
            ticket.message,
            relevant_faqs
        )
        rag_confidence = "sufficient"
    else:
        ai_response = (
            "We could not find sufficiently relevant information "
            "in our knowledge base. Your ticket requires human support review."
        )
        rag_confidence = "low"

    if rag_confidence == "low":
        classification["escalate"] = True


    # Create a ticket record for PostgreSQL
    new_ticket = Ticket(
        subject=ticket.subject,
        message=ticket.message,
        customer_id=ticket.customer_id,
        category=classification["category"],
        priority=classification["priority"],
        sentiment=classification["sentiment"],
        ai_response=ai_response,
        review_status="pending",
        escalate=classification["escalate"]
    )

    db.add(new_ticket)
    db.commit()
    db.refresh(new_ticket)

    
    return {
        "status": "received",
        "ticket_id": new_ticket.id,
        "ticket": {
            "subject": new_ticket.subject,
            "message": new_ticket.message,
            "customer_id": new_ticket.customer_id
    },
        "classification": classification,
        "relevant_faqs": relevant_faqs,
        "ai_response": ai_response,
        "rag_confidence": rag_confidence
    }



@app.get("/tickets")
def get_tickets(db: Session = Depends(get_db)):
    tickets = (
        db.query(Ticket)
        .order_by(Ticket.id.desc())
        .all()
    )

    return {
        "tickets": [
            {
                "id": ticket.id,
                "subject": ticket.subject,
                "message": ticket.message,
                "customer_id": ticket.customer_id,
                "category": ticket.category,
                "priority": ticket.priority,
                "sentiment": ticket.sentiment,
                "escalate": ticket.escalate,
                "status": ticket.status,
                "created_at": ticket.created_at
            }
            for ticket in tickets
        ]
    }

@app.get("/tickets/escalated")
def get_escalated_tickets(db: Session = Depends(get_db)):
    tickets = db.query(Ticket).filter(
        Ticket.escalate == True
    ).order_by(Ticket.id.desc()).all()

    return {
        "total_escalated": len(tickets),
        "escalated_tickets": [
            {
                "id": ticket.id,
                "subject": ticket.subject,
                "message": ticket.message,
                "category": ticket.category,
                "priority": ticket.priority,
                "sentiment": ticket.sentiment,
                "status": ticket.status
            }
            for ticket in tickets
        ]
    }

@app.get("/tickets/pending-review")
def get_pending_review_tickets(db: Session = Depends(get_db)):
    tickets = db.query(Ticket).filter(
        Ticket.review_status == "pending",
        Ticket.ai_response.isnot(None),
        Ticket.ai_response != ""
    ).order_by(Ticket.id.desc()).all()

    return {
        "total_pending": len(tickets),
        "pending_tickets": [
            {
                "id": ticket.id,
                "subject": ticket.subject,
                "message": ticket.message,
                "category": ticket.category,
                "priority": ticket.priority,
                "sentiment": ticket.sentiment,
                "ai_response": ticket.ai_response,
                "review_status": ticket.review_status,
                "status": ticket.status
            }
            for ticket in tickets
        ]
    }




@app.get("/tickets/{ticket_id}")
def get_ticket(ticket_id: int, db: Session = Depends(get_db)):
    ticket = db.query(Ticket).filter(Ticket.id == ticket_id).first()

    if ticket is None:
        raise HTTPException(
            status_code=404,
            detail="Ticket not found"
        )

    return {
        "id": ticket.id,
        "subject": ticket.subject,
        "message": ticket.message,
        "customer_id": ticket.customer_id,
        "category": ticket.category,
        "priority": ticket.priority,
        "sentiment": ticket.sentiment,
        "ai_response": ticket.ai_response,
        "review_status": ticket.review_status,
        "escalate": ticket.escalate,
        "status": ticket.status,
        "created_at": ticket.created_at
    }

@app.put("/tickets/{ticket_id}/review")
def review_ticket(
    ticket_id: int,
    review_status: str,
    db: Session = Depends(get_db)
):
    ticket = db.query(Ticket).filter(Ticket.id == ticket_id).first()

    if ticket is None:
        return {"error": "Ticket not found"}

    if review_status not in ["approved", "rejected"]:
        return {
            "error": "Invalid review status. Use approved or rejected."
        }

    if ticket.review_status != "pending":
        return {
            "error": "This ticket has already been reviewed."
        }

    if not ticket.ai_response:
        return {
            "error": "Cannot review a ticket without an AI response."
        }

    ticket.review_status = review_status

    db.commit()
    db.refresh(ticket)

    return {
        "message": "Ticket review updated successfully",
        "ticket_id": ticket.id,
        "review_status": ticket.review_status
    }



@app.put("/tickets/{ticket_id}/status")
def update_ticket_status(
    ticket_id: int,
    status: str,
    db: Session = Depends(get_db)
):
    allowed_statuses = ["new", "in_progress", "resolved"]

    if status not in allowed_statuses:
        return {"error": "Invalid status"}

    ticket = db.query(Ticket).filter(Ticket.id == ticket_id).first()

    if ticket is None:
        return {"error": "Ticket not found"}

    ticket.status = status
    db.commit()
    db.refresh(ticket)

    return {
        "message": "Ticket status updated successfully",
        "ticket_id": ticket.id,
        "new_status": ticket.status
    }




