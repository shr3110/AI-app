from fastapi import FastAPI
import os                                           #inbuild in python
from dotenv import load_dotenv

from models import TicketCreate, Ticket
from services import AIService

load_dotenv()

#if os.getenv()

aiservice = AIService()
app = FastAPI(title = "AI App")
tickets_db = []



@app.get("/Health")
def health():
    return {"msg":"Backend is running"}

@app.post("/tickets")
def create_ticket(ticket: TicketCreate):
    tickets_id = len(tickets_db) + 1

    prompt = f"""
    you are a support agent, given a problem by user you should answer it politely, clearly and concisely.
    user query:
    title: {ticket.title}
    description: {ticket.description}
    """

    response = aiservice.generate_reply(prompt)

    new_ticket = Ticket(
        title=ticket.title,
        description=ticket.description,
        id=tickets_id,
        ai_reply=response,
    )
    tickets_db.append(new_ticket)

    return {
        "msg": "Ticket created successfully",
        "ticket": new_ticket
    }


@app.get("/tickets")
def get_tickets():
    return tickets_db

