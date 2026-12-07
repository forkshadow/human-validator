# HumanValidator API Spec

## POST /v1/validate
Soumettre un média.

```json
{
  "media_url": "https://...",
  "media_type": "image",
  "prompt": "Description demandée",
  "price_usdc": 0.20
}
```

Réponse : `{ "job_id": "...", "status": "queued" }`

## GET /v1/jobs/{id}
Récupérer le résultat.

Paiement : USDC (Base / Solana).