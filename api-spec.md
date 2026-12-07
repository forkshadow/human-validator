# HumanValidator API Spec

Base URL: `https://human-validator-production.up.railway.app`

## Submit a validation job

**POST** `/v1/validate`

```json
{
  "media_url": "https://...",
  "media_type": "image",
  "prompt": "What was requested",
  "price_usdc": 0.15,
  "callback_url": "https://optional-webhook"
}
```

**Response:**
```json
{
  "job_id": "job_abc123",
  "status": "queued",
  "payment_address": "0xc11c2582a0E466e196f670a33eA796335B4D8Da8",
  "payment_chain": "ethereum",
  "amount_usdc": 0.15
}
```

## Get job status

**GET** `/v1/jobs/{job_id}`

## List all jobs

**GET** `/v1/jobs`

## Payment
Send USDC (ERC-20) to:
`0xc11c2582a0E466e196f670a33eA796335B4D8Da8`

Network: Ethereum
