from app.llm.ollama_client import ask_llm
import json
import re


def detect_intent(query: str):
    q = query.lower()

    doctor_keywords = [
        "doctor",
        "doctors",
        "cardiologist",
        "dermatologist",
        "physician",
        "neurologist",
        "pediatrician",
    ]

    pharmacy_keywords = ["pharmacy", "pharmacies", "medical store", "medicine"]

    if any(word in q for word in doctor_keywords):
        return "get_doctors"

    if any(word in q for word in pharmacy_keywords):
        return "get_pharmacies"

    if "book" in q:
        return "book"

    return "general"


def extract_params(query: str):
    prompt = f"""
Extract useful details from the query.

Query: "{query}"

Return ONLY valid JSON.

Fields:
- specialization (if doctor-related, else null)
- location (city name if present)

Example:
{{
  "specialization": "Cardiologist",
  "location": "Delhi"
}}

If not present, use null.
"""

    res = ask_llm(prompt)

    try:
        json_match = re.search(r"\{.*\}", res, re.DOTALL)
        if json_match:
            return json.loads(json_match.group())
    except:
        pass

    return {"specialization": None, "location": None}
