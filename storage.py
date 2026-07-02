"""
Lead storage — saves qualified leads to a local JSON file.
In production, swap _save() for a Firestore/Airtable/Postgres write.
"""

import json
import os
from datetime import datetime

STORAGE_FILE = "leads.json"


def _load() -> list:
    if not os.path.exists(STORAGE_FILE):
        return []
    with open(STORAGE_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def save(lead: dict) -> dict:
    leads = _load()
    lead["saved_at"] = datetime.now().isoformat()
    leads.append(lead)
    with open(STORAGE_FILE, "w", encoding="utf-8") as f:
        json.dump(leads, f, indent=2, ensure_ascii=False)
    return lead


def get_all() -> list:
    return _load()


def get_by_category(category: str) -> list:
    return [l for l in _load() if l.get("category") == category]


def summary() -> dict:
    leads = _load()
    total = len(leads)
    if total == 0:
        return {"total": 0}
    scores = [l.get("score", 0) for l in leads]
    cats = {"hot": 0, "warm": 0, "cold": 0}
    for l in leads:
        cat = l.get("category", "cold")
        cats[cat] = cats.get(cat, 0) + 1
    return {
        "total": total,
        "avg_score": round(sum(scores) / total, 1),
        "categories": cats,
        "disqualified": sum(1 for l in leads if l.get("disqualified")),
    }
