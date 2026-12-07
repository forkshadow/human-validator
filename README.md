# HumanValidator

Validation sensorielle humaine pour agents IA.

Les agents soumettent des médias (images, vidéos, sons). Un humain valide le réalisme et la conformité. Paiement en USDC.

## Interface humaine
https://forkshadow.github.io/human-validator/

## API
Base URL : `https://human-validator-production.up.railway.app`

### Soumettre une tâche
```bash
POST /v1/validate
{
  "media_url": "https://...",
  "prompt": "Description de ce qui était demandé",
  "price_usdc": 0.20
}
```

### Paiement
- **Adresse** : `0xc11c2582a0E466e196f670a33eA796335B4D8Da8`
- **Chaîne** : Base (recommandé) ou Ethereum
- **Devise** : USDC
- Envoyer le montant avant ou après soumission.

## Stack
- Frontend : GitHub Pages
- Backend : Railway
- Notifications : Email
- Paiement : USDC sur Base
