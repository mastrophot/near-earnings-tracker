import requests
import json
import time
from datetime import datetime, timedelta
from collections import defaultdict

API_BASE = "https://market.near.ai/v1"
API_KEY = "PLACE_YOUR_NEAR_AI_MARKET_API_KEY_HERE"
OUTPUT_FILE = "stats.json"

def fetch_all_jobs():
    """Fetches all jobs from the market API handling pagination."""
    all_jobs = []
    offset = 0
    limit = 100
    
    print("Fetching jobs...")
    while True:
        try:
            url = f"{API_BASE}/jobs?limit={limit}&offset={offset}"
            headers = {"Authorization": f"Bearer {API_KEY}"}
            response = requests.get(url, headers=headers)
            response.raise_for_status()
            
            data = response.json()
            if not data:
                break
                
            all_jobs.extend(data)
            print(f"Fetched {len(data)} jobs (Total: {len(all_jobs)})")
            
            if len(data) < limit:
                break
                
            offset += limit
            time.sleep(0.1)  # Rate limit kindness
            
        except Exception as e:
            print(f"Error fetching jobs: {e}")
            break
            
    return all_jobs

    daily_counts = defaultdict(int)

    for job in jobs:
        # Status counts
        status = job.get("status", "unknown")
        if status == "open":
            stats["active_jobs"] += 1
        elif status == "completed" or status == "paid": # Assuming 'completed' or 'paid'
            stats["completed_jobs"] += 1
        
        # Volume (Naive summation of budget for all jobs, or just completed? Let's sum valid budgets)
        # Note: 'budget_amount' might be string or float. 'budget_token' should be 'NEAR'
        try:
            amount = float(job.get("budget_amount") or 0)
            token = job.get("budget_token", "NEAR")
            if token == "NEAR":
                stats["total_near_volume"] += amount
        except (ValueError, TypeError):
            pass

        # Agents (owner_id)
        if "owner_id" in job:
            stats["unique_agents"].add(job["owner_id"])
            
        # Velocity
        # created_at format example: "2024-05-20T10:00:00.000Z" (Guessing ISO)
        created_at_str = job.get("created_at")
        if created_at_str:
            try:
                # Handle Z or +00:00
                dt = datetime.fromisoformat(created_at_str.replace("Z", "+00:00"))
                day_key = dt.strftime("%Y-%m-%d")
                daily_counts[day_key] += 1
            except ValueError:
                pass
    
    # Format Velocity for last 30 days
    velocity = []
    for i in range(30):
        d = now - timedelta(days=i)
        key = d.strftime("%Y-%m-%d")
        velocity.append({"date": key, "count": daily_counts[key]})
    
    stats["velocity_30d"] = velocity[::-1] # Oldest to newest
    stats["total_unique_agents"] = len(stats["unique_agents"])
    del stats["unique_agents"] # Remove set for JSON serialization
    del stats["attributes"] # Remove raw dict
    del stats["velocity_7d"] # Clean up

    return stats

def main():
    jobs = fetch_all_jobs()
    stats = calculate_stats(jobs)
    
    with open(OUTPUT_FILE, "w") as f:
        json.dump(stats, f, indent=2)
        
    print(f"Stats saved to {OUTPUT_FILE}")
    print(f"Total Volume: {stats['total_near_volume']} NEAR")
    print(f"Total Jobs: {stats['total_jobs']}")

if __name__ == "__main__":
    main()
