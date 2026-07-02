"""
Demo — runs 4 sample leads through the qualifier and prints results.
Requires ANTHROPIC_API_KEY.

Run:
    python demo.py
"""

import json
import os
from dotenv import load_dotenv
from classifier import qualify

load_dotenv()

if not os.environ.get("ANTHROPIC_API_KEY"):
    print("Error: ANTHROPIC_API_KEY not set. Copy .env.example to .env and add your key.")
    exit(1)

SAMPLE_LEADS = [
    {
        "name": "Maria Lopez",
        "source": "whatsapp",
        "message": "Hi! I saw your post about the automation service. We run a restaurant chain with 5 locations and we're spending way too much time on manual invoicing. Budget around $500/month. Can we talk this week?",
    },
    {
        "name": "Carlos",
        "source": "instagram",
        "message": "how much does it cost",
    },
    {
        "name": "Ana Ruiz",
        "source": "form",
        "message": "We're a 20-person marketing agency. We want to automate our client reporting — currently takes 3 days per month. We have budget approved and need this live by end of Q3.",
    },
    {
        "name": "Unknown",
        "source": "whatsapp",
        "message": "can you do this for free? im a student just exploring options no budget right now",
    },
]

print("Lead Qualification Agent — Demo\n")
print("=" * 55)

for lead in SAMPLE_LEADS:
    print(f"\nLead:    {lead['name']} via {lead['source']}")
    print(f"Message: {lead['message'][:80]}{'...' if len(lead['message']) > 80 else ''}")
    print("Qualifying...", end="\r")

    result = qualify(lead)

    score_bar = "█" * result["score"] + "░" * (10 - result["score"])
    print(f"Score:   {score_bar} {result['score']}/10  [{result['category'].upper()}]")
    print(f"Urgency: {result['urgency']}")
    print(f"Intent:  {result['intent']}")
    print(f"Action:  {result['next_action']}")
    if result.get("disqualified"):
        print(f"⚠ Disqualified: {result['disqualify_reason']}")
    print("-" * 55)
