# Lead Qualification Agent

Automatically qualifies inbound leads from WhatsApp, web forms, or any source using Claude. Each lead gets a score (1–10), category (hot/warm/cold), urgency, and a recommended next action — in under 2 seconds.

## The Problem

Sales teams waste hours manually reading and triaging incoming messages. A message like "we need automation for our 5-location restaurant chain, budget approved, call us this week" should instantly surface as a HOT lead — not sit unread for hours.

## How It Works

```
WhatsApp / Form / Instagram
           |
      POST /qualify
           |
    classifier.py  ──► Claude Haiku (structured JSON output)
           |
      {
        "score": 9,
        "category": "hot",
        "urgency": "immediate",
        "next_action": "Call within 2 hours — budget confirmed",
        "disqualified": false
      }
           |
      storage.py  ──► leads.json (swap for Firestore / Airtable)
```

## Sample Output

```
Lead:    Maria Lopez via whatsapp
Message: We run a restaurant chain with 5 locations... Budget around $500/month...
Score:   █████████░ 9/10  [HOT]
Urgency: immediate
Intent:  Automate invoicing for multi-location restaurant chain with confirmed budget
Action:  Call within 2 hours — budget and timeline confirmed

Lead:    Unknown via whatsapp
Message: can you do this for free? im a student just exploring...
Score:   ██░░░░░░░░ 2/10  [COLD]
⚠ Disqualified: No budget and student exploring — not a sales opportunity
```

## Setup

```bash
git clone https://github.com/daniel-guerrero-ai-dev/lead-qualification-agent.git
cd lead-qualification-agent
python -m venv venv && venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
# Add ANTHROPIC_API_KEY to .env
```

### Run demo (4 sample leads)

```bash
python demo.py
```

### Run API

```bash
uvicorn api:app --reload
```

```bash
curl -X POST http://localhost:8000/qualify \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Ana Ruiz",
    "message": "We need to automate client reporting. Budget approved, deadline Q3.",
    "source": "form"
  }'
```

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/qualify` | Qualify a lead and save it |
| GET | `/leads` | List all leads (filter with `?category=hot`) |
| GET | `/summary` | Stats: total, avg score, category breakdown |

## Key Design Decisions

- **Structured output via prompt**: Claude returns JSON because the system prompt defines the exact schema and says "return ONLY a JSON object" — no output parser library needed
- **Code fence stripping**: Claude sometimes wraps JSON in ```json blocks; the classifier handles both cases
- **Storage abstraction**: `storage.py` is a thin layer — swap the JSON file for Firestore/Airtable/Postgres without touching `classifier.py` or `api.py`
- **Disqualification flag**: explicitly marking dead leads prevents the sales team from wasting time on students, competitors, or spam

## Tech Stack

| Layer | Technology |
|---|---|
| Language | Python 3.11+ |
| LLM | Claude Haiku (Anthropic) |
| API | FastAPI + Uvicorn |
| Storage | JSON file (Firestore-ready) |
| Integration | n8n → WhatsApp Cloud API |

## Author

Daniel Guerrero — AI Systems Builder  
LinkedIn: https://www.linkedin.com/in/danielguerrero-warrior-agency  
GitHub: https://github.com/daniel-guerrero-ai-dev
