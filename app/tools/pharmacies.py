import requests

BASE_URL = "http://localhost:5000/api"

def get_pharmacies(location=None):
    try:
        params = {}
        if location:
            params["location"] = location

        res = requests.get(f"{BASE_URL}/pharmacies", params=params)
        return res.json()
    except Exception as e:
        return {"error": str(e)}