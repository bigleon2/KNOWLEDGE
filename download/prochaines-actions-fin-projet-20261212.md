# Prochaines actions pour finir le projet — session web-220878ed (à la coupe suite 208, 2026-12-12)

> Source : clone-chat (ALL) 15ᵉ génération §4 — directive gen-plan trace 1a265fb3bc4aeaed, livrable ③.
> Constat de clôture mécanique (suites 194→208) : 0 pendance exécutable côté assistant hors routine cron — le projet est en régime de maintenance ; toutes les pendances restantes sont propriétaire-seul.

## A. Actions propriétaire-seul (bloquantes pour la clôture définitive)

| # | Action | Priorité | Détail |
|---|--------|----------|--------|
| 1 | RÉVOQUER/ROTATER le PAT fourni suite 207 + tout PAT antérieur | CRITIQUE (n°1) | github.com → Settings → Developer settings → Personal access tokens. Tout jeton collé dans une conversation est considéré compromis. |
| 2 | Fournir un nouveau PAT court (durée ≤ 7 jours, scope limité au dépôt KNOWLEDGE) pour les futurs pushes — OU approuver les demandes plugin push_files quand elles apparaissent | Haute | Voie directe PROUVÉE suite 207 ; voie plugin = approbation propriétaire (prouvée suite 206). |
| 3 | Ré-émission login Flowith 1/1 | Moyenne | ~2,5 min dans le navigateur ; commande de relance consignée au journal-fails (09:38Z Task 121). |
| 4 | Pendance n°5 : description du mouvement du GIF PA-GROUPE | Moyenne | Héritage fenêtres F6-F10 ; reconduite à chaque tour. |

## B. Actions assistant (autonomes, routine permanente)

| # | Action | Cadence | Détail |
|---|--------|---------|--------|
| 5 | Continuations cron 553419 | 3×/jour (09:52/14:52/19:52 Paris) | À chaque tour : `git fetch origin` (pushs concurrents propriétaire + fil gen-plan web-543e5547) → bootstrap canonique → arbitres fresh → consignation suite N+1 ×2 → push si jeton/approbation disponible. |
| 6 | Surveillance de la dérive hôte | À chaque activation | 17 occurrences confirmées ; protocole bootstrap systématique la contient ; signaler la récurrence à la plateforme si elle persiste. |
| 7 | Nouveau clone (16ᵉ génération) | À la demande | À la clôture de la prochaine directive propriétaire substantive (les tours cron de pure continuation n'en nécessitent pas) — cf. §5 du clone. |

## C. Définition de « projet fini »

Le projet est considéré clos quand : (i) toutes les pendances propriétaire-seul (A1-A4) sont liquidées ; (ii) la parité locale/origin est maintenue avec 0 avance ; (iii) les arbitres restent AU VERT (16/16 + rc=0 + intégrité 120/120) ; (iv) la dernière génération d'archive est poussée ×2 (hôte + dépôt). À la coupe suite 208 : (ii), (iii) et (iv) sont SATISFAITS — il reste uniquement A1-A4.

---
*Référence canonique : §4 du clone 15ᵉ génération (`archive/clone-session-web-220878ed-20261212-task45-archive-complete.md`) — R4 : ce fichier = vue dérivée.*
