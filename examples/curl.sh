#!/bin/bash

curl -X POST https://human-validator-production.up.railway.app/v1/validate \
  -H "Content-Type: application/json" \
  -d '{
    "media_url": "https://images.unsplash.com/photo-1506905925346-21bda4d32df4?w=800",
    "prompt": "Realistic mountain landscape at sunset",
    "price_usdc": 0.12
  }'
