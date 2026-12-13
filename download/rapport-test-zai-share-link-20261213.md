# Rapport de test — procédure « lien de partage z.ai » (zai-share-link.js)

Session web-220878ed · chat 11059801 · trace 1a26df931a92385d · 2026-12-13

## Objet

Tester mécaniquement la procédure de contournement du bouton « Partager » hors service
(`download/zai-share-link.js`, livrée suite 220) : harnais unitaire en sandbox vm (mocks
localStorage/location/fetch fidèles au navigateur) + sondes HTTP réelles contre chat.z.ai.

## Verdict global : PASS (8/8 unitaire ×2) + 3/3 sondes live conformes

## Harnais unitaire (scripts/test-zai-share-link.js — Node vm, idempotent ×2)

| Test | Cas | Verdict |
|------|-----|---------|
| T1 | Chemin nominal : jeton `token` JWT présent, POST URL/méthode/headers exacts, extraction `share_id` | PASS |
| T2 | Repli JWT : `token` absent, jeton trouvé par balayage `Object.keys(localStorage)` (mock fidèle : clés stockées énumérables) | PASS |
| T3 | Aucun jeton : message « Jeton introuvable » explicite, 0 appel fetch | PASS |
| T4 | `token` présent mais non-JWT → repli balayage + extraction champ `shareId` camelCase | PASS |
| T5 | Échec API 403 : branche erreur + conseil « session expirée », pas de crash | PASS |
| T6 | pathname court → repli id de discussion par défaut (11059801-…) | PASS |
| T7 | Forme de réponse imbriquée `data.chat.share_id` extraite | PASS |
| T8 | Syntaxe `node --check` | PASS |

Note de correction : échec initial T2 dû au mock (localStorage sans clés énumérables —
non fidèle au navigateur), corrigé dans le harnais, PAS dans le snippet.

## Sondes HTTP réelles (chat.z.ai, curl)

| Sonde | Requête | Attendu | Réel | Corps |
|-------|---------|---------|------|-------|
| P1 | GET /api/v1/chats/{id}/share | 405 | **405** | {"detail":"Method Not Allowed"} |
| P2 | POST sans Authorization | 403 | **403** | {"detail":"Not authenticated"} |
| P3 | POST avec JWT factice (sans signature) | 401/403 | **401** | {"detail":"401 Unauthorized"} |

P3 confirme la branche d'erreur du snippet : le propriétaire verra exactement le message
« Échec API 401 … session expirée — rechargez la page » si son jeton n'est plus valide.

## Conclusion

- Le contrat de route du snippet est confirmé en direct (POST-only, auth Bearer, Open WebUI).
- Tous les chemins de code sont testés unitairement (8/8, idempotent ×2).
- Le seul appel non exécutable depuis le sandbox : le POST avec le VRAI jeton de session
  du navigateur propriétaire (aucun jeton de session disponible ici ; l'exécution se fait
  côté navigateur, procédure 1 minute incluse dans le snippet).
- Lien final attendu après exécution côté navigateur : `https://chat.z.ai/s/<share_id>`.
