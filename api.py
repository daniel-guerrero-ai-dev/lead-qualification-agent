"""
FastAPI webhook — receives raw leads (from WhatsApp via n8n, web forms, etc.)
and returns the qualification result.

Run:
    uvicorn api:app --reload
"""

from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from classifier import qualify
from storage import save, get_all, get_by_category, summary

load_dotenv()

app = FastAPI(title="Lead Qualification Agent", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


class InboundLead(BaseModel):
    name: str
    message: str
    source: str = "whatsapp"
    phone: str = ""


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/qualify")
def qualify_lead(lead: InboundLead):
    """Qualify a single lead and save the result."""
    try:
        result = qualify(lead.model_dump())
        saved = save(result)
        return saved
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/leads")
def list_leads(category: str = None):
    """Return all saved leads, optionally filtered by category."""
    if category:
        return get_by_category(category)
    return get_all()


@app.get("/summary")
def get_summary():
    """Return aggregate stats: total, avg score, category breakdown."""
    return summary()
