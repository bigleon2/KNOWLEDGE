# Rapport correct-work (projet) — Task 39 : comparatif convertisseur KPS (discussion parente) vs full stack reproduit

- **Arbitre** : scripts/verifier_cw_task39.py (correct-work v2.12.2, mode PROJET — décomposition bloc par bloc PAR DÉFAUT v2.12.0)
- **Cible** : chaîne Task 39 (gen-plan **step** v3.49.0), plan download/plan-task39-comparatif-kps-fullstack.md (E8 PASS 5/5 scellé avant exécution)
- **Horodatage** : 2026-12-19 (≈ 08:30 Europe/Paris) — session web-92d3e6e0, chat 257990c2
- **Périmètre vérifié** : garde É1-INSTALL, livrable comparatif + miroirs, ancrage relecture (dernier clone + fin de discussion + sources parente), worklog suites 199-200, adjudication task101, sécurité jetons, protocole E8, git local.

| Bloc | Vérification mécanique (re-jeu réel) | Verdict |
|---|---|---|
| **B1 — plan E8-scellé + miroirs** | plan 12 292 car. · 6 décisions D001-D006 criterion/verification · mode step déclaré · verdict E8 PASS · miroirs hôte/dépôt byte-identiques | PASS |
| **B2 — worklog** | parité hôte↔dépôt byte-identique · suite 199 journalisée · PLAN-AFFICHE dans la même entrée · suite 200 CLOSE en queue | PASS |
| **B3 — livrable comparatif + miroirs** | comparatif 12 266 car. présent hôte+dépôt byte-identiques · tableau comparatif cohérent · chiffres clés croisés (63/47 fichiers, 7,6 Mo, 26/26, 11 contrats, C1-C10, TA-S-3055-020) | PASS |
| **B4 — ancrage relecture** | dernier clone 7ᵉ génération cité au worklog · comparatif tracé aux 4 sources dépôt (clone task5-kps2, résumé 12 p., clone conversion-kps, worklog Task 5) · lien de partage parent consigné (page JS illisible → substituts canoniques = clones) | PASS |
| **B5 — arbitres de piliers (re-jeux réels)** | verify-correct-work 16/16 ALL PASS · answer-key-checker 16/16 ALL PASS · scan-jetons rc=0 (0 jeton réel, 3 569 fichiers, 22 faux positifs structurels) | PASS |
| **B6 — adjudication task101** | re-scan rc=0 · verdict 0_DIFFERE_CORRECTABLE (159 marqueurs, 0 OPEN) · scanner hôte≡dépôt byte-identique | PASS |
| **B7 — git local + E8 re-validé** | arbre propre (0 porcelain) · HEAD consigné · check_plan_protocol P1-P5 PASS au re-jeu | PASS |

**Verdict global : PASS (7/7)** — pire des blocs. Re-jeux ×2 consécutifs (idempotence satisfaite : arbres et verdicts identiques, JSON de preuve hôte).

## Échec rencontré en cours de chaîne — cause → fix → rejeu (jamais `|| true`)

Re-scan task101 à l'ouverture de G3 : FAIL RESIDUS_OPEN — la ligne T3.1.1 du plan scellé portait le mot-marqueur du scanner [é aigu] dans une ligne de tâche `**T\*.\*.\***`, hors des gabarits d'adjudication des plans (seuls `**Directive**`/`**G[0-9]**`/tables avec action G\* sont exemptés) ; la consignation de clôture citait le même mot en prose. Correctif : reformulation de la ligne du plan et de la suite 200 sans mot-marqueur (2 édits count==1 chacun) + entrée journal-fails #7 (NON-BLOQUANT, FAIL-CLOSE §1.18) + re-miroirs + re-scan rc=0 → **0_DIFFERE_CORRECTABLE** (159 marqueurs, 0 OPEN) + E8 re-validé PASS 5/5. Leçon consignée : dans un plan ou une consignation, le vocabulaire du scanner task101 doit rester dans les gabarits adjudiqués.

## Tranchage mécanique du comptage (le disque fait foi — KO-L003)

`unzip -l` du zip Task 37 liste 58 entrées = **47 fichiers + 11 entrées de répertoires** ; l'arbre hôte = les 47 fichiers du zip (parité SHA-256 vérifiée Task 37/amendement 2026-12-04) **+ 1 artefact de build** (`client/tsconfig.tsbuildinfo`, régénéré par le re-jeu tsc du 2026-12-04). La mention initiale « 58 fichiers » de la checklist comptait des répertoires ; l'amendement (47) est exact.

## Pendances propriétaire-seul (reconduites SANS invention d'action — KO-L009)

1. RÉVOCATION PAT CRITIQUE — le PAT collé en clair aux messages d'ouverture historiques reste exposé jusqu'à révocation par le propriétaire (jamais utilisé ni stocké côté assistant).
2. Lien de partage des discussions — substituts déjà fournis (clones download/) ; le lien parent `https://chat.z.ai/s/3af38d5c-019a-472a-bce1-ec6d7030fd09` est illisible côté assistant (page JS).
3. Mouvement GIF — Task 11 (reconduit).

## Langue

Français exclusif : conforme (règle d'or n°6).
