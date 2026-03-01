import os
import requests
from dotenv import load_dotenv

load_dotenv()

API_ID = os.getenv("EDAMAM_APP_ID")
API_KEY = os.getenv("EDAMAM_APP_KEY")

BASE_URL = "https://api.edamam.com/api/recipes/v2"

def get_recipes(ingredients, diet = None):
    params = {
        "type" : "public",
        "q" : ingredients,
        "app_id" : API_ID,
        "app_key" : API_KEY
    }

    if diet:
        params["diet"] = diet

    response = requests.get(BASE_URL, params= params)

    if response.status_code != 200:
        raise Exception(f"API Error: {response.status_code} - {response.text}")

    data = response.json()
    return data.get("hits", [])
