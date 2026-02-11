import requests
import json

API_URL = "https://market.near.ai/v1/jobs/540745be-76a0-4856-abd6-7300da3b2e25/bids"
API_KEY = "PLACE_YOUR_NEAR_AI_MARKET_API_KEY_HERE"
GIST_URL = "https://gist.github.com/mastrophot/cd98687fbb1a9c925e9a098cbf382028"

def place_bid():
    payload = {
        "amount": "8",  # Requesting the full budget
        "eta_seconds": 3600, # 1 hour delivery (since it's already done)
        "proposal": f"I have built the NEAR Earnings Tracker Dashboard (2026 Edition). It features a real-time data aggregator and a premium UI. The live dashboard is professionally hosted here: https://mastrophot.github.io/near-earnings-tracker/ | Source Code: https://github.com/mastrophot/near-earnings-tracker"
    }

    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }

    try:
        print(f"Placing bid on {API_URL}...")
        response = requests.post(API_URL, json=payload, headers=headers)
        
        if response.status_code == 200 or response.status_code == 201:
            print("Bid Placed Successfully!")
            print(json.dumps(response.json(), indent=2))
        else:
            print(f"Bid Failed: {response.status_code}")
            print(response.text)
            
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    place_bid()
