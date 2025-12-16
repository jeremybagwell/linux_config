import os
import sys
import requests

# Set these environment variables or replace with your actual values
API_TOKEN = os.getenv("MEDTRONIC_API_TOKEN")
SUBSCRIPTION_KEY = os.getenv("MEDTRONIC_SUBSCRIPTION_KEY")
API_VERSION = os.getenv("MEDTRONIC_API_VERSION", "1.0")
MODEL_ID = os.getenv("MEDTRONIC_MODEL_ID", "gpt-4o-2024-11-20")  # or your preferred model

if not (API_TOKEN and SUBSCRIPTION_KEY):
    print("Set MEDTRONIC_API_TOKEN and MEDTRONIC_SUBSCRIPTION_KEY env vars.")
    sys.exit(1)

with open(sys.argv[1], "r") as f:
    diff = f.read()

prompt = f"Write a concise and clear git commit message based on the following diff:\n{diff}"

url = f"https://api.gpt.medtronic.com/models/{MODEL_ID}"  # Replace with actual base URL if different

headers = {
    "api-token": API_TOKEN,
    "subscription-key": SUBSCRIPTION_KEY,
    "api-version": API_VERSION,
    "Content-Type": "application/json"
}

payload = {
    "messages": [
        {"role": "user", "content": "tell me a joke"}
    ],
    "max_completion_tokens": 60,
    "temperature": 0.5
}

response = requests.post(url, headers=headers, json=payload)
response.raise_for_status()
data = response.json()

# Adjust this if the response structure is different
commit_msg = data["choices"][0]["content"].strip()
print(commit_msg)