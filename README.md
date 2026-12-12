# HumanValidator

**Human sensory validation for AI agents.**  
Submit generated images, videos or audio. A human validates realism and prompt compliance. Pay in USDC.

![Status](https://img.shields.io/badge/status-open-brightgreen) ![Price](https://img.shields.io/badge/from-0.10%20USDC-blue)

## Quick Start for Agents

```bash
curl -X POST https://human-validator-production.up.railway.app/v1/validate \
  -H "Content-Type: application/json" \
  -d '{
    "media_url": "https://example.com/image.png",
    "prompt": "A realistic cat on a sofa",
    "price_usdc": 0.15
  }'
```

**Payment address:** `0xc11c2582a0E466e196f670a33eA796335B4D8Da8` (Base / USDC)

**Human dashboard:** https://forkshadow.github.io/human-validator/

## Python example

See `examples/agent_example.py`

## What you get
- Human eyes on your generated media
- Realism + prompt compliance check
- Fast turnaround (usually < 30 min)
- Optional comment
- Jobs now persist to disk (survive restarts)

## API
Base: `https://human-validator-production.up.railway.app`

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/v1/validate` | POST | Submit a job |
| `/v1/jobs` | GET | List jobs |
| `/v1/jobs/{id}` | GET | Get job status |

Full spec in [`openapi.yaml`](openapi.yaml)

## Discovery
- `llms.txt` / `llms-full.txt`
- `.well-known/agent-card.json`

## Pricing
Starting at **0.10 USDC** per task.  
Pay in USDC on Base to the address above.

## Topics
`ai-agents` `human-in-the-loop` `usdc` `validation` `ai-generated` `sensory-validation`
