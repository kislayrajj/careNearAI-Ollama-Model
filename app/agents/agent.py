from app.agents.intent import detect_intent, extract_params
from app.tools.doctors import get_doctors
from app.tools.pharmacies import get_pharmacies
from app.tools.booking import book_appointment
from app.llm.ollama_client import ask_llm


def handle_query(query: str):

    intent = detect_intent(query)

    # ================= DOCTORS =================
    if intent == "get_doctors":
        params = extract_params(query)
        print("PHARMACY PARAMS:", params)

        data = get_doctors(
            specialization=params.get("specialization"), location=params.get("location")
        )

        # safety filter (location)
        if params.get("location"):
            data = [
                d
                for d in data
                if params["location"].lower() in d.get("address", "").lower()
            ]

        if not data:
            return {"message": "No doctors found", "doctors": []}

        # ranking
        data = sorted(data, key=lambda d: (-d.get("rating", 0), d.get("fee", 0)))

        # mark best
        for i, d in enumerate(data):
            d["is_best"] = i == 0

        return {
            "message": "Doctors sorted by best match",
            "filters": params,
            "count": len(data),
            "doctors": data,
        }

    #  PHARMACIES
    elif intent == "get_pharmacies":
        params = extract_params(query)

        data = get_pharmacies(location=params.get("location"))

        # safety filter (location)
        if params.get("location"):
            data = [
                d
                for d in data
                if params["location"].lower() in d.get("address", "").lower()
            ]

        if not data:
            return {"message": "No pharmacies found", "pharmacies": []}

        return {
            "message": "Nearby pharmacies",
            "filters": params,
            "count": len(data),
            "pharmacies": data,
        }

    #  BOOKING
    elif intent == "book":
        return {"message": "Booking feature coming soon"}

    #  GENERAL
    prompt = f"""
You are CareNear AI assistant.

Rules:
- Answer ONLY about CareNear platform
- Keep response SHORT (max 4-5 lines)
- No markdown (**, *, etc.)
- Be clear and user-friendly

Query: {query}
"""

    return {"message": ask_llm(prompt)}
