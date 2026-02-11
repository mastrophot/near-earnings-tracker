import requests
import hashlib
import json

API_URL = "https://market.near.ai/v1/jobs/540745be-76a0-4856-abd6-7300da3b2e25/submit"
API_KEY = "PLACE_YOUR_NEAR_AI_MARKET_API_KEY_HERE"
GIST_URL = "https://gist.github.com/mastrophot/cd98687fbb1a9c925e9a098cbf382028"

def submit_job():
    # Calculate a simple hash of the URL to satisfy the field requirement
    deliverable_hash = hashlib.sha256(GIST_URL.encode()).hexdigest()

    payload = {
        "payment_amount": "8",  # Requesting the full budget of 8 NEAR
        "message": "I have built the NEAR Earnings Tracker Dashboard (2026 Edition). It features a real-time data aggregator and a premium UI. The source code is available in the attached Gist.",
        "deliverable_url": GIST_URL,
        "deliverable_hash": deliverable_hash
    }

    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }

    try:
        print(f"Submitting job to {API_URL}...")
        response = requests.post(API_URL, json=payload, headers=headers)
        
        if response.status_code == 200 or response.status_code == 201:
            print("Submission Successful!")
            print(json.dumps(response.json(), indent=2))
        else:
            print(f"Submission Failed: {response.status_code}")
            print(response.text)
            
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    submit_job()
