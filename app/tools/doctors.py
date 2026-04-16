import requests

BASE_URL = "http://localhost:5000/api"

def get_doctors(specialization=None, location=None):
    try:
        params = {}

        if specialization:
            params["specialization"] = specialization
        if location:
            params["location"] = location

        res = requests.get(f"{BASE_URL}/doctors", params=params)
        return res.json()
    except Exception as e:
        return {"error": str(e)}