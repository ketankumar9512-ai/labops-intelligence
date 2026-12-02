from fastapi import FastAPI, Depends
from pydantic import BaseModel
from sqlalchemy.orm import Session
from .database import get_db, engine, Base
from . import models

Base.metadata.create_all(bind=engine)
app = FastAPI(title="LabOps Intelligence AI")


class TicketCreate(BaseModel):
    description: str


@app.get("/")
def home():
    return {"message": "LabOps Intelligence AI is running"}


@app.get("/assets")
def list_assets(db: Session = Depends(get_db)):
    return [
        {
            "id": a.id,
            "name": a.name,
            "type": a.asset_type,
            "model": a.model,
            "workflow": a.supports_workflow,
            "department": a.department.name if a.department else None,
        }
        for a in db.query(models.Asset).all()
    ]


@app.get("/tickets")
def list_tickets(db: Session = Depends(get_db)):
    return [
        {
            "id": t.id,
            "description": t.description,
            "category": t.category,
            "priority": t.priority,
            "status": t.status,
            "asset": t.asset.name if t.asset else None,
            "department": t.department.name if t.department else None,
        }
        for t in db.query(models.Ticket).all()
    ]


@app.post("/tickets")
def create_ticket(payload: TicketCreate, db: Session = Depends(get_db)):
    ticket = models.Ticket(description=payload.description)
    db.add(ticket)
    db.commit()
    db.refresh(ticket)
    return {"id": ticket.id, "status": ticket.status}