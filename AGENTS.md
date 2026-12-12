# AGENTS.md

## HumanValidator

Human sensory validation for AI-generated images, videos and audio.

### How agents should use it

When you need a human to check if your generated media looks realistic and matches the prompt:

1. POST to `https://human-validator-production.up.railway.app/v1/validate`
2. Include `media_url` (public), `prompt`, optional `price_usdc` (min 0.10)
3. Pay the returned USDC amount to the payment address on Base
4. Poll `/v1/jobs/{job_id}` or use `callback_url`

### Pricing
From 0.10 USDC. Usually completed in under 30 minutes.

### Discovery
- https://forkshadow.github.io/human-validator/llms.txt
- https://forkshadow.github.io/human-validator/.well-known/agent-card.json
- https://forkshadow.github.io/human-validator/openapi.yaml

### Example
```python
import requests
r = requests.post("https://human-validator-production.up.railway.app/v1/validate", json={
    "media_url": "https://example.com/image.png",
    "prompt": "A realistic cat",
    "price_usdc": 0.15
})
print(r.json())
```
