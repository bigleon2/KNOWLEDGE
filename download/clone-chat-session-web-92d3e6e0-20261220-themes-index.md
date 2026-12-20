# INDEX DES THÈMES — clone-chat (ALL) — Reproduction KPS, tests photo, conversion identique parente (web-92d3e6e0)

> **Date de l'index** : 2026-12-20
> **Mode** : `clone-chat (ALL)` — v2.3.2
> **Discussion** : session web-92d3e6e0, chat 257990c2 — 7 sessions worklog (suites 193-207)
> **Instantané canonique** : clone-chat-session-web-92d3e6e0-20261220.md (le présent index en dérive, ne le remplace jamais)

---

## Table des thèmes

| # | Thème | Slug | Sessions / fenêtres | Artefacts associés | Preuves (≥2) | Statut |
|---|-------|------|--------------------|--------------------|--------------|--------|
| 1 | Reproduction du full stack kps-converter depuis la parente | reproduction-kps-converter | suites 193-196 + continuations 2026-12-04 (2026-11-30 → 2026-12-04) | kps-converter/ 47 fichiers · zip src · plan/rapports task37 | worklog l. 283-358 · SHA-256 arbre=zip | CLÔTURÉ |
| 2 | Régénération du plan gen-plan STEP + CW projet + PUSH | plan-step-regen-cw-push | suites 197-198 (2026-12-04) | plan-task38 régénéré · harnais 8/8 · scanner recalibré | worklog l. 360-376 · journal-fails E8 | CLÔTURÉ |
| 3 | Comparatif convertisseur parent vs reproduction | comparatif-kps-parente | suites 199-200 (2026-12-19) | comparatif-kps-parent-vs-fullstack.md 28 dimensions | worklog l. 378-393 · CW 7/7 | CLÔTURÉ |
| 4 | Tests fonctionnels photo → full stack corrigé | tests-fonctionnels-photo | suites 201-203 (2026-12-20) | 27/27 + 36/36 · zip corrigé · CW 7/7 (2 rounds) | worklog l. 397-438 · journal-fails #8/#9 | CLÔTURÉ |
| 5 | Conversion KPS de la photo en fiche 100 % identique à la parente | conversion-kps-identique-parente | suites 204-207 (2026-12-20) | fiche identique PDF/HTML · diff binaire VIDE · plan amendé E13 | worklog l. 442-474+ · audit 100 % ×2 | ACTIF (clôture présente) |

## Fichiers produits (set canonique)

| Fichier | Taille | Verdict |
|---------|--------|---------|
| clone-chat-session-web-92d3e6e0-20261220.md (+ .yaml) | le canon | 8/8 checks |
| clone-chat-session-web-92d3e6e0-20261220-reproduction-kps-converter.md (+ .yaml) | thème 1 | 9/9 checks |
| clone-chat-session-web-92d3e6e0-20261220-plan-step-regen-cw-push.md (+ .yaml) | thème 2 | 9/9 checks |
| clone-chat-session-web-92d3e6e0-20261220-comparatif-kps-parente.md (+ .yaml) | thème 3 | 9/9 checks |
| clone-chat-session-web-92d3e6e0-20261220-tests-fonctionnels-photo.md (+ .yaml) | thème 4 | 9/9 checks |
| clone-chat-session-web-92d3e6e0-20261220-conversion-kps-identique-parente.md (+ .yaml) | thème 5 | 9/9 checks |
| clone-chat-session-web-92d3e6e0-20261220-themes-index.md (+ .yaml) | le présent index | — |

## Faits transverses (v2.3.1 — faits clés sans thème, avec preuve d'ancrage)

| # | Fait transverse | Preuve d'ancrage |
|---|-----------------|------------------|
| 1 | Installation/bootstrap de l'écosystème en ouverture de discussion (58 SHA, certification ALL PASS 6/6) — réinstallé/réparé à chaque garde É1-INSTALL (AMNESIE-DETECTEE suite 201, INSTALLE-REPARÉ suites 199-207) | scripts/bootstrap-ecosysteme.py · download/bootstrap-ecosysteme-rapport.json · lignes de garde worklog |
| 2 | KO-L009 : PAT propriétaire fourni en clair à 3 reprises (messages PUSH) — JAMAIS persisté ni commis côté assistant (scan-jetons rc=0 exigé pré-commit) ; RÉVOCATION CRITIQUE = pendance propriétaire-seul reconduite à chaque suite | scan-jetons rc=0 (3 608 fichiers, 0 jeton réel) · worklog §sécurité suite 204 |
| 3 | Lien de partage de la discussion parente illisible côté assistant (page applicative JS) — substituts canoniques = clones scellés du dépôt | tentatives Task 39 (WebFetch) · comparatif §0 |
| 4 | Recyclages plateforme subis : 2026-12-04 (hôte, re-jeu prouvé), 2026-12-20 inter-messages (node_modules perdus → installs ×3 refaits ; server/uploads/ effacé alors que db/custom.db conservé → re-materialisation) | suites 202/206 · échec n°1 DATABASE_URL plateforme (db/custom.db) |
| 5 | Cron 553419 (continuations Task 37, créneaux Europe/Paris) — fenêtres automatisées de continuation | worklog suites 194-196 (traces 1a22180f31f0d481) |
| 6 | Dépôt distant bigleon2/KNOWLEDGE : pushs concurrents d'autres sessions (suites 238), le PUSH Task 41 part d'un état frais intègre les suites locales 199-207 en append-only, parité VIDE exigée | git KNOWLEDGE-repo log · plan D003 |
| 7 | Parité worklog hôte↔dépôt maintenue byte-identique (dépôt puis cp hôte), traces de garde absorbées selon précédent suite 203 | scripts/task41-consignation-suite206.py (474 = 474 lignes) |
| 8 | Pendances propriétaire-seul reconduites SANS invention d'action à chaque suite : RÉVOCATION PAT · lien de partage (substituts = clones) · mouvement GIF (Task 11) | worklog l. 391/414/434/461/… |
| 9 | Leçon E23 appliquée : clonage en DERNIER de l'ordonnancement — le présent set absorbe l'état le plus frais (fiche identique + amendement E13 + PUSH) | présent index + skill clone-chat §6 |
| 10 | Oracle photo byte-identique sur toute la discussion : upload/réservoir standard_2.jpg = archive kps-converter/docs/source/… (sha256 3d4d5109847d9f51…, cmp silencieux) — la même photo que la discussion parente (IMG_20261127_131943.jpg) | suite 202 G2 · garde parent §05 du résumé |
