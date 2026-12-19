# CLONE THÉMATIQUE « gen-link-optimisation » — Session web-220878ed · trace 1a28d0b1049e1f3d

> §0bis — Garde mono-source : ce clone couvre UNIQUEMENT la chaîne gen-link (suites 225-230 héritées du résumé + re-exécutions 232/233). Toute demande hors périmètre → orienter vers le clone complet `clone-session-web-220878ed-suite236-complet-20261218.md`, zéro improvisation hors ancrage.

## §0 — Règle zéro
FRANÇAIS exclusif · aucun jeton de session z.ai ne transite vers le sandbox (KO-L009) · le POST réel s'exécute dans le navigateur du propriétaire.

## §1 — Chronologie
- suites 225/227/228/229 : console DevTools refusée 3 fois (gardes anti-collage) — la voie bookmarklet remplace la voie console.
- suite 230 : première exécution réelle de bout en bout du favori « gen-link » (capture n°4 du propriétaire : boîte « LIEN DE PARTAGE (discussion 11059801-…) », URL https://chat.z.ai/s/3af38d5c-019a-472a-bce1-ec6d7030fd09) — v2.1.0 (FA-1 auto-copie meilleur effort, FA-2 délai 15 s AbortController, FA-3 couverture T13/T14/B6/B7) ; harnais v3 21/21 ×2 ; kit v4 (bookmarklet d7bf134f95e3e657…, snippet 4b2ca0ca6f34d98a…, guide 50a98bdcb5187772…).
- suites 232/233 : re-analyse capture n°4 (message « Ctrl+C pour copier » = repli auto-copie conforme — dégradation gracieuse) ; harnais 21/21 ×2 sur kit v4 ET références du skill ; contrat API inchangé (POST /api/v1/chats/{id}/share, Bearer JWT localStorage).
- suite 236 (en cours) : gen-link est CIBLE des fixes WARN (réciproques déclarées par clone-chat/livraison-garantie) ; kit v4 inchangé (sha256 identiques).

## §2 — Fichiers/Artefacts
skills/gen-link/SKILL.md (v2.1.0, 99 %) · scripts/generer-lien-partage.py (selftest 8/8 ×2) · scripts/test-gen-link-harnais.js (21/21 ×2) · download/gen-link-bookmarklet-v4-11059801.url.txt · download/gen-link-snippet-v4-11059801.js · download/gen-link-installation-v4-11059801.md · historique @historique/historiques-par-skill/gen-link.md.

## §3 — Décisions
- Voie 1 canonique = favori bookmarklet (la console DevTools est fermée côté z.ai) ; Voie 2 = Extraits DevTools en repli.
- Verdict « 99 % » honnête : le 1 % restant = dépendances externes (disponibilité API z.ai, garde presse-papiers, format de réponse) — tout ce qui est sous contrôle du skill est testé mécaniquement ×2.
- T14 : l'UUID de discussion est extrait dynamiquement du pathname (priorité) — couvre « n'importe quelle discussion ».

## §3.5 — Drifts
| Avant | Après |
|---|---|
| 4 échecs console (suites 225-229) | favori validé en réel (suite 230) |
| v2.0.0 sans auto-copie/délai | v2.1.0 robustesse + replis testés |

## §4 — Instructions de reprise
- Ne jamais modifier le kit v4 sans re-jeu harnais 21/21 ×2 + selftest 8/8 ×2 + sha256 consignés.
- Toute nouvelle exécution propriétaire (capture) → analyser le message exact affiché (copié vs Ctrl+C) avant de conclure sur l'auto-copie.
- Re-vérification d'accessibilité d'un lien /s/ : le sandbox peut échouer (HTTP 408 proxy) — la preuve reste la capture propriétaire.

## §5 — Auto-clonage
Thème 3/3 du mode ALL ; index = clone-session-web-220878ed-suite236-themes-index-20261218.md.
