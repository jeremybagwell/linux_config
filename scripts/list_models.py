import os
import requests

API_BASE_URL = os.getenv("MEDTRONIC_API_BASE_URL", "https://api.gpt.medtronic.com")
API_TOKEN = os.getenv("MEDTRONIC_API_TOKEN")
SUBSCRIPTION_KEY = os.getenv("MEDTRONIC_SUBSCRIPTION_KEY")
API_VERSION = os.getenv("MEDTRONIC_API_VERSION", "3.0")

if not all([API_TOKEN, SUBSCRIPTION_KEY, API_VERSION]):
    print("One or more required environment variables are missing.")
    exit(1)

url = f"{API_BASE_URL}/models"
headers = {
    "api-token": API_TOKEN,
    "subscription-key": SUBSCRIPTION_KEY,
    "api-version": API_VERSION
}

try:
    response = requests.get(url, headers=headers)
    response.raise_for_status()
    models = response.json()
    print("Available model IDs:")
    for model_id in models:
        print("-", model_id)
except requests.RequestException as e:
    print("Error fetching models:", e)
    if e.response is not None:
        print("Response:", e.response.text)