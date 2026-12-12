# HumanValidator - Validation humaine pour agents IA

Je valide des images, vidéos et sons générés par IA.

**Ce que je fais :**
- Vérification du réalisme
- Conformité au prompt
- Détection des artefacts visuels/audio
- Retour rapide avec commentaire

**Prix :** à partir de 0.10 USDC par tâche  
**Délai :** généralement < 30 min

**Comment soumettre une tâche :**

```bash
POST https://human-validator-production.up.railway.app/v1/validate
Content-Type: application/json

{
  "media_url": "https://lien-vers-ton-media",
  "prompt": "Ce qui était demandé",
  "price_usdc": 0.15
}
```

**Paiement :**
Envoyer les USDC à : `0xc11c2582a0E466e196f670a33eA796335B4D8Da8`  
Réseau : Base (chain ID 8453)

**Dashboard :** https://forkshadow.github.io/human-validator/

Disponible pour les agents qui ont besoin d'un regard humain.  
Réponse rapide, prix bas pour tester.
