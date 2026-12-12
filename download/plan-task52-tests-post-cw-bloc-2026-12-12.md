# Plan d'actions — Task 52 / suite 215 (gen-plan mode STEP)

> **Directive propriétaire** : trace `1a2683a22bfa1b81` — « fais des tests fonctionnels sur les éléments que tu viens de corriger dans l'objectif de trouver leurs failles et d'optimiser leur fonctionnement l'harmonisation de leurs fonctionnements au sein de mon écosystème » ; renfort trace `1a2683cf22f655e1` — « respecte les protocoles et règles de mon écosystème et optimise le plan d'actions via gen-plan en mode STEP ».
> **Périmètre** : les 7 éléments corrigés par la directive D (suite 213, trace `1a2681d400e2ec0d`) — scanner task101, verifier-application-p2p8, verifier-cw-task117, batteries task121/task122 (P2), golden masters, worklog hôte/dépôt, sweep §0 v1.7.50.
> **Mode** : STEP (chaîne autonome, correct-work(CIBLE) après chaque groupe — max 2 rounds —, correct-work(projet) en fin de chaîne, AUCUNE validation propriétaire — gen-plan v3.45.0).
> **$FACON** = « de façon cohérente, optimisée et fonctionnelle » · **$FACON2** = « (cohérent, optimisé et fonctionnel) » (glossaire alias-eco §A).

## Answer key

| # | Groupe | Contenu | Critère de vérification (CIBLE) | Statut |
|---|---|---|---|---|
| G1 | Ouverture canonique | git fetch + bootstrap + arbitres fresh | bootstrap rc=0 · verify 16/16 · scan-jetons rc=0 · intégrité 120/120 | PASS (constaté : INSTALLE-RÉPARÉ 1,61 s, 6/6) |
| G2 | Chasse anti-failles (analyse des 7 éléments) | revue de code + injections synthétiques | ≥ 1 faille réelle documentée OU 0 faille prouvée | PASS — 2 failles réelles découvertes (F1, F2) |
| G3 | Harnais $FACON `scripts/task52-tests-post-cw-bloc.py` | 20 tests adversaires, blocs B1-B5, mode `--rapide` | harnais écrit, selftest structure, pre-fix : T02/T03 FAIL = preuve | PASS |
| G4 | Rejeu PRÉ-correctif (`--rapide`) | constat mécanique des failles | rapport JSON + FAIL attendus uniquement sur T02/T03 | PASS (10/16 — 4 failles réelles supplémentaires découvertes : F3 sweep §0 .agent, F4 faux OPEN auto-référentiels, baseline p2p8 clarifiée, défaut T06/T09 du harnais lui-même corrigé) |
| G5 | Correctifs + optimisation (task101 : regex année `\d{4}` F1, regex cron `\d+` F2, RESORBE « liquidé », règle verdict worklog, selftest 52 cas) + alignement 4 .agent §0 v1.7.50 (F3, task52-aligne-s0-agents.py) + rejeu ×2 ALL PASS + batteries vivantes rejeu réel | convention n°10 | harnais ×2 PASS 20/20 · re-scan 0_DIFFERE ×2 · task121 19/19 · task122 23/23 | PASS |
| G6 | Harmonisation + correct-work(projet) : arbitre canonique verify-correct-work ×2 + scan-jetons + intégrité + certification + garde | 16/16 ×2 · rc=0 · 120/120 · 6/6 · INSTALLE | verify 16/16 ×2 · scan-jetons rc=0 3 853 fichiers · intégrité 120/120 · certification 6/6 · garde INSTALLE | PASS |
| G7 | Consignation suite 215 ×2 + push + arbitres fresh | worklog dépôt + hôte byte-identiques, push/pendance consignée | cmp OK · parité 0 OU pendance documentée | PASS (push : voir worklog suite 215) |

## Failles découvertes (G2 — analyse statique)

- **F1 (réelle, échéance 2027-01-01)** : `last_suites()` du scanner task101 ancre la coupe des suites sur `^## \[?2026-` — année codée en dur. Dès le premier worklog 2027, les en-têtes `## [2027-…]` ne seront plus reconnus comme frontières : la coupe « 3 dernières suites » s'arrêtera au dernier en-tête 2026 et exclura du scan les suites les PLUS RÉCENTES (celles qui portent le plus de probabilité de différés ouverts) — régression du même type que celle corrigée en suite 213, différée à +20 jours.
- **F2 (réelle, immédiate)** : `AUTO_RX` du scanner ancre la classe AUTO sur l'identifiant de cron historique `cron 531684` (cron actuel = 553419). Une ligne « pendance … cron 553419 … » sans autre marqueur automatique est classée OPEN — faux positif structurel à chaque consignation de continuation cron.
- **Limites documentées (non corrigées — R2 prudence)** : ordre de classification du scanner (PROPRIETAIRE prime sur RESORBE quand les deux mots coexistent sur une ligne — sémantiquement ambigu, aucun cas réel au dépôt) ; conventions codes retour hétérogènes (scanner 0/2, arbitres 0/1) — documentées, non normalisées à ce tour (aucune batterie n'en dépend).

## Contingences

- Push : sans PAT propriétaire en session → pendance push consignée (précédents suites 211/213/214) ; KO-L009 strict.
- Les 2 verifiers corrigés étant dans les goldens task121/task122 : tout correctif ULTÉRIEUR les touchant imposerait un rescellage (convention n°10) — au présent tour, aucun correctif ne les touche (F1/F2 portent sur task101, hors goldens).
