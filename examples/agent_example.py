#!/usr/bin/env python3
"""
Example agent script to submit a validation job to HumanValidator.
Usage: python agent_example.py
"""
import requests
import time

API = "https://human-validator-production.up.railway.app"

def submit_job(media_url: str, prompt: str, price: float = 0.15):
    r = requests.post(f"{API}/v1/validate", json={
        "media_url": media_url,
        "media_type": "image",
        "prompt": prompt,
        "price_usdc": price
    })
    r.raise_for_status()
    return r.json()

def poll_job(job_id: str, timeout=300):
    start = time.time()
    while time.time() - start < timeout:
        r = requests.get(f"{API}/v1/jobs/{job_id}")
        if r.status_code == 200:
            job = r.json()
            if job["status"] == "completed":
                return job
        time.sleep(10)
    return None

if __name__ == "__main__":
    print("Submitting test job...")
    job = submit_job(
        "https://picsum.photos/512/512",
        "A realistic photo of a landscape"
    )
    print(f"Job created: {job['job_id']}")
    print(f"Pay {job['amount_usdc']} USDC to {job['payment_address']} on {job['payment_chain']}")
    print("Waiting for human validation...")
    result = poll_job(job["job_id"])
    if result:
        print(f"Result: approved={result['approved']}, comment={result.get('comment')}")
    else:
        print("Timeout")
