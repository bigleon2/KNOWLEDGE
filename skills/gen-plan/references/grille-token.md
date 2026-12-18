```markdown
# Grille de calibration #token — gen-plan v3.7.0

## Grille par agent/skill

| Agent/Skill | #token sortie (min) | #token sortie (max) | Coeff. complexité |
|-------------|--------------------|--------------------|------------------|
| Planification E1-E2 | 800 | 1500 | 1.0x |
| Classification E3 | 200 | 500 | 1.0x |
| Estimation E4 | 300 | 800 | 1.0x |
| Sélection E5 | 500 | 1200 | 1.2x |
| Profilage E6 | 200 | 400 | 1.0x |
| Création plan E7 | 1000 | 2500 | 1.5x |
| Validation E8 | 500 | 1500 | 1.0x |
| Exécution simple (1 skill) | 2000 | 5000 | 1.0x |
| Exécution moyenne (2-3 skills) | 5000 | 10000 | 1.3x |
| Exécution complexe (4+ skills) | 10000 | 20000 | 1.5x |
| Surveillance E10-E12 | 500 | 1500 | 1.0x |
| Auto-calibration E15 | 800 | 2000 | 1.0x |

## Grille par type de tâche (usage clone-chat)

| Mode | Longueur discussion | #token estimé | Profil min. |
|------|---------------------|---------------|-------------|
| clone-court | < 5 sessions | 2000-3500 | ECO |
| clone-moyen | 5-15 sessions | 3500-5500 | NORMAL |
| clone-long | > 15 sessions | 5500-9000 | NORMAL |

> Note (historique v1.2.0) : estimation +10% pour couvrir l'Étape 3.5 Context Drift et l'intégration gen-plan.

## Coefficients d'ajustement

| Facteur | Coefficient | Condition |
|---------|-------------|-----------|
| Complexité faible | 0.8x | Tâche routinière, template existant |
| Complexité standard | 1.0x | Cas nominal |
| Complexité élevée | 1.3x | Multi-skills, dépendances croisées |
| Complexité critique | 1.5x | Projet nouveau, aucune référence |
| Profil ECO | 0.7x | Réduction surveillance, snippets simplifiés |
| Profil VIEUX PC | 0.5x | Scripts légers, pas de graphiques |
| **Profil frais local** | **3-4x** (v3.28.1) | Première exécution sur profil restauré/réinstallé — coût de découverte du corpus (lectures multi-fichiers, PMs longs, KB, outillage) non couvert par les grilles calibrées sur environnement établi |
| **Appels API en masse** | **2-3x** (v3.28.1) | Phases avec appels LLM/API répétés — rate-limit 429, retries, backoff 12-48 s + pause anti-rafale 45 s ; guidance : ThreadPoolExecutor 2-4 workers, throttle 1-2 s/appel, journal d'état idempotent, tri par taille croissante |
| **Récupération externe bloquée** | **3-4x** (v3.28.2) | Contenu externe adversarial (WAF CDN 405, SPA non rendue en headless, rate-limit API web) — multi-tours de contournement règle d'or n°1 avant la voie gagnante (escalade : WebFetch → curl → agent-browser [double-open] → z-ai function `page_reader`), puis lecture intégrale du contenu récupéré ; la campagne de récupération porte son budget propre AVANT l'étape qui la requiert (preuve : Task 6 E15 — 2 liens chat.z.ai, 10+ tours d'adaptation, ~60 k de texte ; recommandation E15 consignée au worklog, sollicitée par le propriétaire) |

## Historique de calibration

| Exécution | Date | Type tâche | #token estimé | #token réel | Écart | Action |
|-----------|------|-----------|---------------|-------------|-------|--------|
| 1 | 2026-07-18 | Planification 66 skills | 4500 | 5200 | +15.6% | Aucune (0-20%) |
| 2 | 2026-07-18 | Test E2E gen-plan | 3000 | 3600 | +20.0% | Aucune (seuil) |
| 3 | 2026-07-29 | clone-chat v1.1.0 | 4000 | 5200 | +30.0% | Ajustement grille |
| 4 | 2026-07-29 | clone-chat v1.2.0 (historique) | 4400 | 4600 | +4.5% | Aucune (0-20%) |
| 5 | 2026-08-29 | correct-work PROJET écosystème | 12000 | ~11000 | -8.3% | Aucune (0-20%) |
| 6 | 2026-08-29 | Frontmatters + clone-chat 08-29 | 10000 | ~9500 | -5.0% | Aucune (0-20%) |
| 7 | 2026-08-29 | QA clone GML + spell-check | 11000 | ~9800 | -10.9% | Aucune (0-20%) |
| 8 | 2026-08-30 | ZIP v1.1.0 + réconciliation | 9000 | ~8800 | -2.2% | Aucune (0-20%) |
| 9 | 2026-08-30 | correct-work PROJET + archéologie versions + lignée clones | 9500 | ~9800 | +3.2% | Aucune (0-20%) |
| 10 | 2026-08-30 | correct-work PROJET + alignement gen-plan v3.7.0 au sein de correct-work | 9000 | ~9200 | +2.2% | Aucune (0-20%) |
| 11 | 2026-08-30 | Propagation knowledge-repo (Tasks 8-9, commit c79fdb6) | 4500 | ~4700 | +4.4% | Aucune (0-20%) |
| 12 | 2026-10-25 | Audit écosystème complet (profil frais local — session web-eb6c8580, Tasks 1-5) | 12200 | ~52000 | ×3-4 (326 %) | **Recalibration complète** : + coefficient profil frais local ×3-4 (row v3.28.1) |
| 13 | 2026-10-26 | Directive 10 tâches P0-P2 (session web-eb6c8580 — 233 fichiers API en masse, rate-limit 429) | 78000 | ~120000 (partiel) | ×1,5-1,7 (grille déjà recalibrée ×3-4 au plan) | Contingence API en masse ×2-3 + guidance parallélisation ajoutées (row v3.28.1) |
| 14 | 2026-10-30 | Task 6 publication GO + trio TSI + re-mesure voie L (session web-eb6c8580 — récupération externe adversariale : 2 liens chat.z.ai, WAF CDN 405 + SPA non rendue) | 17000 | ~60000-70000 (ressenti, non instrumenté) | ×3,5-4 (> 35 %) | **Contingence « récupération externe bloquée ×3-4 » ajoutée** (row v3.28.2 — recommandation E15 Task 6 consignée au worklog, sollicitée par le propriétaire le 2026-10-30) |
| 15 | 2026-12-18 | suite 233 (web-220878ed — tests $FACON2 gen-plan 100 % + correctifs bootstrap FL-1/FL-2) | 8200 | ~12000-13000 | +50-60 % (> 35 %) | **Contingence « chaîne bootstrap défaillante +3-4 k » ajoutée** (row v3.53.0 — diagnostic FL-1/FL-2 + réparation chaîne + simulations ; latences excellentes par ailleurs : garde 43 ms, routage 49 ms, bootstrap complet 1,6 s) |
```

<!-- BLOC-DEPLACÉ:contingences:v3.38.0:04dbc8a16d98f41c -->

## Contingences de calibration (déplacées du SKILL.md §4 — re-curation R1 v3.39.0, 2026-11-08)

> **Provenance (R4 byte-identité — re-curation R1 v3.39.0, Task 72 G1, 2026-11-08, directive propriétaire « Chantier R1 prioritaire : re-curation progressive disclosure de gen-plan »)** : contenu déplacé VERBATIM depuis le SKILL.md gen-plan v3.38.0 — jamais réédité, jamais dupliqué (le SKILL.md ne conserve qu'un résumé opérationnel NOUVEAU + le présent pointeur, lecture à la demande — progressive disclosure, étude Task 70 R1). SHA-256 du bloc d'origine : `04dbc8a16d98f41c67570fb480e57b964fa28a3e34cd2d13e1692058eb143e66`.

- **Coefficient profil frais local ×3-4** (v3.28.1 — recalibration E15, session web-eb6c8580) : première exécution sur un profil local restauré/réinstallé — le coût de DÉCOUVERTE du corpus (lectures multi-fichiers, PMs longs, registre KB, outillage) n'est pas couvert par les grilles calibrées sur environnement établi (preuve : session audit 2026-10-25, estimé 12,2 k → réel 45-60 k)
- **Contingence appels API en masse ×2-3** (v3.28.1) : toute phase mobilisant des appels LLM/API répétés (traduction batch, génération, synchronisation) subit le rate-limit (HTTP 429), les retries et le backoff (12-48 s + pause anti-rafale 45 s) — guidance de parallélisation : `ThreadPoolExecutor` 2-4 workers, throttle 1-2 s/appel, journal d'état idempotent (reprise par lots — anti-perte au reset, D008), fichiers traités triés par taille croissante (les petits d'abord)
- **Contingence récupération externe bloquée ×3-4** (v3.28.2 — recommandation E15 Task 6, sollicitée par le propriétaire) : la récupération de contenu externe adversarial (WAF CDN 405, SPA non rendue en headless, rate-limit API web) exige des multi-tours de contournement (règle d'or n°1 — escalade WebFetch → curl → agent-browser [double-open] → z-ai function `page_reader`) puis la lecture intégrale du contenu récupéré — la campagne de récupération porte son budget propre ×3-4 AVANT l'étape qui la requiert (preuve : Task 6 E15, estimé ~17 k → réel 60-70 k ; même famille que « profil frais local »)
- **Contingence Reprise de session (garde rc=0) : 300-800 #token** (v3.50.0 — P5, validation propriétaire P2-P8) : une reprise de session se borne à la garde É1-INSTALL (`ensure-installed.py --check`, rc=0 → no-op ; jamais de réinstallation planifiée sans verdict rc≠0, P8) ; **contingence réinstallation dirigée : ≈ 50 000 #token** (v3.50.0 — P5) : réservée au cas prouvé rc≠0 (écosystème ABSENT/ENDOMMAGÉ), ×3-4 de la reprise — le coût est visible à E4 (preuve : analyse optimisation session 2026-12-05, ~52 000 réels vs 12 200 estimés)
- **Contingence chaîne bootstrap défaillante : +3 000-4 000 #token** (v3.53.0 — recalibration E15 suite 233, trace 1a2899bc1c0924be5) : quand le bootstrap consolidé rend ECHEC (garde R2 bloquante, certification < 6/6, corpus absent — classe FL-1), le diagnostic multi-arbitres (sorties pipeline, integrity, coherence, cross) + la réparation (sync drift, étape 0 seeds-first, re-jeux ×2, simulation amnésie) ajoutent ce surcoût au plan qui l'a déclenché — estimer le plan avec la contingence dès qu'un verdict bootstrap ECHEC est constaté ou anticipé (preuve : suite 233, estimé 8,2 k → réel ~12-13 k, écart +50-60 % — attribution : diagnostic FL-1/FL-2 + réparation chaîne non estimés)
