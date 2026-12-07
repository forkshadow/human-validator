import requests

API = "https://human-validator-production.up.railway.app"

# Submit a validation job
response = requests.post(f"{API}/v1/validate", json={
    "media_url": "https://images.unsplash.com/photo-1519681393784-d120267933ba?w=800",
    "prompt": "An orange cat sitting on a sofa",
    "price_usdc": 0.15
})

print(response.json())
# {
#   "job_id": "job_...",
#   "status": "queued",
#   "payment_address": "0xc11c2582a0E466e196f670a33eA796335B4D8Da8",
#   "amount_usdc": 0.15
# }

# Then send USDC to the payment_address before or after.
