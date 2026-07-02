"""
Lead classifier: sends raw lead data to Claude and gets back a structured
qualification — score, category, urgency, and recommended next action.
Claude returns valid JSON every time thanks to the strict output schema in the prompt.
"""

import json
import os
import anthropic

client = anthropic.Anthropic(api_key=os.environ.get("ANTHROPIC_API_KEY"))

SYSTEM_PROMPT = """You are a lead qualification specialist.
Analyze the lead message and return ONLY a JSON object with this exact structure:

{
  "score": <integer 1-10>,
  "category": <"hot" | "warm" | "cold">,
  "intent": <one-sentence summary of what the lead wants>,
  "urgency": <"immediate" | "this_week" | "exploring">,
  "next_action": <recommended action for the sales team>,
  "disqualified": <true | false>,
  "disqualify_reason": <reason if disqualified, else null>
}

Scoring guide:
  9-10: Ready to buy, clear budget, specific need
  7-8:  Interested, some friction (price, timeline)
  4-6:  Exploring, no clear budget or timeline
  1-3:  Vague, likely spam, or looking for free resources
"""


def qualify(lead: dict) -> dict:
    """
    lead = {
      "name": str,
      "message": str,       # raw WhatsApp/form message
      "source": str,        # "whatsapp" | "form" | "instagram"
      "phone": str (optional)
    }
    Returns the original lead dict merged with qualification fields.
    """
    user_content = (
        f"Lead source: {lead.get('source', 'unknown')}\n"
        f"Name: {lead.get('name', 'unknown')}\n"
        f"Message: {lead.get('message', '')}"
    )

    response = client.messages.create(
        model="claude-haiku-4-5-20251001",
        max_tokens=512,
        system=SYSTEM_PROMPT,
        messages=[{"role": "user", "content": user_content}],
    )

    raw = response.content[0].text.strip()

    # Strip markdown code fences if Claude wraps the JSON
    if raw.startswith("```"):
        raw = raw.split("```")[1]
        if raw.startswith("json"):
            raw = raw[4:]

    qualification = json.loads(raw)
    return {**lead, **qualification}
