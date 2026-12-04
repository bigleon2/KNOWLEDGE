# Plan d'actions — Task 38 : régénération STEP E8-scellée du plan (correct-work projet + différés consignés + achèvement PUSH miroir)

- **Directive** (29ᵉ fenêtre, session web-92d3e6e0, chat parent 11059801, trace 1a24236a2f5d1d09) : « est-ce que le plan d'actions a-t-il été élaboré avec mon skill "gen-plan" en mode STEP. si ce n'est pas le cas, généré -le à nouveau avec mon skill "gen-plan" en mode STEP. » — réponse mécanique E7-DISP : NON (brouillon E8 FAIL 1/5, jamais scellé ni journalisé) → présente RÉGÉNÉRATION conforme, puis chaîne exécutée.
- **Directive** (lignage 28ᵉ fenêtre, même session — objet de la chaîne) : « gen-plan (step) : correct-work (projet) · corrige les différés consignés et les erreurs non-bloquantes · PUSH avec ma clé GITHUB » (voie conforme KO-L009 : plugin GitHub authentifié, 0 jeton manipulé — le PAT collé en clair au message d'ouverture est JAMAIS utilisé ni stocké, révocation recommandée).
> **Mode** : gen-plan **step** (v3.45.0 — chaîne par groupes SANS AUCUNE validation du propriétaire pour passer aux étapes suivantes ; correct-work(groupe) après chaque groupe, correct-work(projet) en fin de chaîne v3.22.0 ; seuls les verdicts mécaniques jalonnent la progression ; les portes de validation sont l'exclusivité du mode step-ok)
> **Date** : 2026-12-04T18:30:00Z ≈ 19:30 Europe/Paris — gen-plan v3.49.0 · correct-work v2.12.2 · orchestration-disciplines v1.0.0 · SHARED v1.7.47 · PM-INSTALL épinglé
> **Contexte disque** (KO-L003 — dérivé du disque par re-jeux frais, jamais la mémoire) :

| Élément constaté | État mécanique (re-jeu frais) | Action |
|---|---|---|
| Brouillon plan-task38-cw-differes-push.md (16:33Z) | E8 FAIL 1/5 — P2 answer key sans champs criterion/verification · P3 jamais journalisé au worklog (R5) · P4 PLAN-AFFICHE hors entrée du plan · P5 ligne Verdict E8 absente | G2 : entrée journal-fails (FAIL-CLOSE §1.18) + présente régénération E8-scellée |
| Directive 28ᵉ fenêtre exécutée en direct | consignée Task 37 18:40 (verifier_cw_task37 10/10 + arbitres 16/16 + scan rc=0) statut CLOSE — mais HORS chaîne STEP d'un plan jamais scellé | G1-G3 : re-jeu canonique encadré par le présent plan |
| Achèvement PUSH incomplet | HEAD c9324e05 ≠ origin/main b9c498a6 — consignation Task 37 18:40 (45 lignes worklog + correctif extraction) JAMAIS répliquée sur origin | G3 : PUSH voie plugin + parité distante diff VIDE + réalignement local |
| Zone différés (scan task101 frais) | RESIDUS_OPEN — 7 OPEN (4 lignes worklog 18:40 + 3 lignes du brouillon plan) | G2 : recalibrage chirurgical scanner (4 édits count==1 + 1 règle neuve) → re-scan 0_DIFFERE_CORRECTABLE |
| Garde + arbitres de piliers | É1-INSTALle INSTALLE rc=0 (head c9324e05, 58 entrées KB, 0 manquant) · verify-correct-work 16/16 ALL PASS · answer-key-checker 16/16 ALL PASS · scan-jetons rc=0 (0 jeton réel, 3 557 fichiers) | G1 : re-jeux capturés au harnais (blocs B3/B6) |
| Parités + journal | worklog hôte↔dépôt byte-identique · scanner task101 hôte↔dépôt byte-identique · journal-fails 6/6 entrées fermées | G3 : parités reconduites post-chaîne |

## Items de la directive (ordre d'exécution)

1. Régénération du plan en mode STEP (le présent) — E8 scellé AVANT exécution (P1-P5).
2. correct-work (projet) bloc par bloc (PAR DÉFAUT v2.12.0) — harnais scripts/verifier_cw_task38.py B1-B8 + rapport download/rapport-cw-task38-projet.md + JSON.
3. Journal-fails E8 (FAIL-CLOSE §1.18) + recalibrage scanner task101 + re-scan verdict 0_DIFFERE_CORRECTABLE.
4. Consignation worklog suites 197-198 ×2 (dépôt puis hôte, append-only) + miroirs + commits locaux.
5. Achèvement PUSH miroir voie plugin GitHub (KO-L009) + parité distante (diff VIDE post-fetch) + réalignement local.
6. E15 — résumé concis au propriétaire (français exclusif — règle d'or n°6).

## Groupes d'exécution (mode step — enchaînement sans porte, v3.45.0)

**Dépendances : G1 → G2 → G3 strictement séquentiels** (G2 exige la base saine scellée par G1 ; G3 consigne l'ensemble — convention consignation en DERNIER ; le PUSH dépend de la consignation complète ; SÉRIE justifiée — exception Graph Diamond tracée).

### G1 — Ancrage scellé + arbitres de piliers frais (#token ≈ 800)

- **T1.1.1** Garde É1-INSTALL (v3.49.0 — à toute invocation) : ensure-installed.py --check → INSTALLE rc=0 (head c9324e05, 58 entrées KB, 0 manquant) — exécutée à l'ouverture, consignée suite 197. #token 100
- **T1.2.1** E8 initial scellé : plan journalisé worklog suite 197 (P3) + PLAN-AFFICHE dans la même entrée (P4) + check_plan_protocol P1-P5 PASS — E8 gate AVANT exécution. #token 300
- **T1.3.1** correct-work(groupe G1) : arbitres de piliers re-jeux frais au harnais (blocs B3/B6) — verify-correct-work 16/16 + answer-key-checker 16/16 + scan-jetons rc=0 requis. #token 400

### G2 — Journal-fails FAIL-CLOSE + recalibrage task101 + re-scan (#token ≈ 1 500)

- **T2.1.1** Entrée journal-fails.md append-only (8 colonnes) : FAIL E8 1/5 du brouillon — découvert ce tour, sévérité NON-BLOQUANT, correctif = présente régénération E8 PASS 5/5 + achèvement PUSH (FAIL-CLOSE §1.18 v3.48.0). #token 300
- **T2.2.1** Recalibrage chirurgical du scanner task101 — 4 édits count==1 sur règles sœurs existantes + 1 règle neuve : (a) « fenêtre native TodoWrite » (règle TODO/fenêtre) ; (b) « aucune erreur non-bloquante à corriger » (règle constat négatif) ; (c) « différés consignés — traitement » (règle politique de report worklog) ; (d) champ decision: + préfixe liste (règle answer key) ; (e) règle neuve : en-têtes « ## » du worklog (titre de consignation — résolution et statut portés par le corps). Cas selftest dédiés + contre-cas OPEN préservé. #token 600
- **T2.3.1** Re-scan + miroirs : --selftest rc=0 → re-scan → verdict 0_DIFFERE_CORRECTABLE attendu (7 OPEN éteints par adjudication corrigée ; les 3 lignes du brouillon sortent de la zone par remplacement du dernier plan) ; scanner hôte↔dépôt byte-identique reconduit. #token 400
- **T2.4.1** correct-work(groupe G2) : harnais bloc B4 + re-scan rc=0 requis. #token 200

### G3 — Harnais correct-work (projet) + consignation + achèvement PUSH (#token ≈ 2 500)

- **T3.1.1** Harnais scripts/verifier_cw_task38.py (8 blocs B1-B8) : B1 plan E8-scellé + miroirs · B2 worklog parité + journalisation + PLAN-AFFICHE même entrée · B3 garde + arbitres 16/16 ×2 · B4 adjudication task101 (re-scan 0_DIFFERE_CORRECTABLE attendu) + scanner parité · B5 livrables parités + journal-fails · B6 KO-L009 (scan-jetons rc=0 + 0 jeton livrables) · B7 E8 P1-P5 re-validés · B8 git local (arbre propre + HEAD consigné). Verdict global = pire des blocs ; re-jeux ×3 (2 pré-rapport + 1 post-clôture, idempotence ×2 satisfaite). #token 700
- **T3.2.1** Rapport download/rapport-cw-task38-projet.md (table 8 blocs + pendances propriétaire-seul reconduites SANS invention d'action : révocation PAT CRITIQUE [KO-L009 — propriétaire-seul] · lien de partage [substituts fournis clones download/] · mouvement GIF [Task 11]) + miroir dépôt + §Langue conforme. #token 500
- **T3.3.1** E8 FINAL : answer key D001-D008 verified + Verdict E8 FINAL (P1-P5 re-validés, horodatages couplés) + miroir hôte↔dépôt byte-identique. #token 300
- **T3.4.1** Consignation worklog suite 198 (clôture) + parité hôte (cp) + commits locaux ×2 (consignation puis clôture). #token 400
- **T3.5.1** Achèvement PUSH voie plugin GitHub authentifié (KO-L009 — jeton brut JAMAIS manipulé ni stocké) : réplication du contenu HEAD sur origin/main INCLUANT la consignation Task 37 18:40 jamais répliquée + l'ensemble Task 38 ; parité distante vérifiée post-fetch (git diff HEAD origin/main VIDE) + lecture origine ; réalignement local HEAD=origin/main (arbres identiques, 0 octet divergent). #token 400
- **T3.6.1** correct-work (projet) final (v3.22.0) + E15 résumé concis au propriétaire (français exclusif — règle d'or n°6). #token 200

## Answer key

- decision: D001
  criterion: "Présente régénération E8-scellée AVANT exécution : plan présent hôte+dépôt byte-identiques, mode step déclaré, journalisé worklog suite 197 avec PLAN-AFFICHE dans la même entrée (P1-P5)."
  verification: "python3 skills/gen-plan/scripts/check_plan_protocol.py --plan download/plan-task38-regeneration-step-cw-differes-push.md --worklog worklog.md → rc=0 PASS 5/5 + cmp plan hôte/dépôt silencieux"
  source: "directive 29ᵉ fenêtre (régénération) + hook E7-DISP + KO-L003"
  priority: "P1"
  status: "verified"

- decision: D002
  criterion: "Arbitres de piliers re-jeux frais AU VERT : É1-INSTALle INSTALLE rc=0 + verify-correct-work 16/16 + answer-key-checker 16/16 + scan-jetons rc=0 — verdicts capturés au harnais (blocs B3/B6)."
  verification: "python3 scripts/verifier_cw_task38.py → blocs B3/B6 PASS + verdict global PASS dans scripts/cw-task38-projet-report.json (hôte)"
  source: "pattern d'ouverture des chaînes (B1 task91-93) + garde É1-INSTALL v3.49.0"
  priority: "P1"
  status: "verified"

- decision: D003
  criterion: "Recalibrage chirurgical du scanner task101 : 4 édits count==1 + 1 règle neuve + cas selftest dédiés + contre-cas OPEN préservé ; re-scan verdict 0_DIFFERE_CORRECTABLE ; scanner hôte↔dépôt byte-identique."
  verification: "python3 scripts/task101-scan-differes.py --selftest → rc=0 && python3 scripts/task101-scan-differes.py → rc=0, champ verdict == 0_DIFFERE_CORRECTABLE dans download/task101-differes-report.json (hôte) + cmp scanner hôte/dépôt silencieux"
  source: "directive 28ᵉ fenêtre (erreurs non-bloquantes) + scan frais G-ancrage RESIDUS_OPEN 7 OPEN"
  priority: "P1"
  status: "verified"

- decision: D004
  criterion: "FAIL E8 du brouillon journalisé au journal-fails.md : entrée append-only 8 colonnes (horodatage découverte, Task/étape, arbitre émetteur, sévérité, constat, correctif, horodatage correction)."
  verification: "rg -c \"Task38/E8-gate\" journal-fails.md == 1 + entrée lisible en queue de fichier"
  source: "règle FAIL-CLOSE §1.18 gen-plan v3.48.0"
  priority: "P2"
  status: "verified"

- decision: D005
  criterion: "Achèvement PUSH : contenu HEAD répliqué sur origin/main voie plugin GitHub (0 jeton manipulé — KO-L009) INCLUANT la consignation Task 37 18:40 jamais répliquée + l'ensemble Task 38 ; parité distante (diff VIDE post-fetch) + lecture origine + réalignement local HEAD=origin/main."
  verification: "git fetch origin && git diff HEAD origin/main --quiet → rc=0 (arbres identiques) + lecture origine via plugin (get_file_contents ref=main) sur fichier témoin"
  source: "directive 28ᵉ fenêtre (PUSH) + KO-L009 + écart constaté G-ancrage (HEAD c9324e05 ≠ origin b9c498a6)"
  priority: "P1"
  status: "verified"

- decision: D006
  criterion: "Consignation worklog Task 38 suites 197-198 ×2 (dépôt puis cp hôte, append-only) : parité hôte↔dépôt byte-identique, plan journalisé + PLAN-AFFICHE même entrée, clôture CLOSE."
  verification: "cmp worklog.md /home/z/my-project/worklog.md silencieux + rg -c \"suite 19[78]\" worklog.md ≥ 2 + rg -c \"Statut : CLOSE\" worklog.md ≥ 1 en fin de fichier"
  source: "convention SHARED §1.4 + R5 + append-only R2"
  priority: "P1"
  status: "verified"

- decision: D007
  criterion: "correct-work (projet) bloc par bloc : harnais verifier_cw_task38.py verdict global PASS (pire des blocs B1-B8), re-jeux multiples, rapport + JSON."
  verification: "python3 scripts/verifier_cw_task38.py → rc=0, verdict PASS lu dans scripts/cw-task38-projet-report.json (hôte) + rapport download/rapport-cw-task38-projet.md présent hôte+dépôt byte-identiques"
  source: "directive 28ᵉ fenêtre (correct-work projet) + correct-work v2.12.0 bloc par bloc"
  priority: "P1"
  status: "verified"

- decision: D008
  criterion: "Français exclusif sur toute la chaîne Task 38 (règle d'or n°6) : échanges + livrables en français."
  verification: "lecture du résumé final au chat (français) + §Langue du rapport « Français exclusif : conforme »"
  source: "règle d'or n°6 gen-plan + amendement propriétaire reconduit"
  priority: "P2"
  status: "verified"

#token estimé total : ≈ 4 800 (G1 800 · G2 1 500 · G3 2 500) — contingence ×1,2 ⇒ budget global ≈ 5 800

## Orchestration des disciplines (É5-DISCIPLINES — routage-disciplines.py --declencheur step --complexite COMPLEXE)

socle commun : context-engineering, loop-engineering, graph-engineering, harness-engineering, prompt-engineering — disciplines mobilisées (12) : agent-engineering, context-engineering, fleet-engineering, graph-engineering, harness-engineering, loop-engineering, memory-engineering, prompt-engineering, refactoring-engineering, refactoring-test, resource-monitor, spec-driven-development — source : gen-plan/references/disciplines-mobilisation.md (R4 — source unique, jamais dupliquée).

## Hooks de validation (E8)

Horodatage plan : 2026-12-04T18:30:00Z

Verdict E8 : PASS — FINAL (chaîne G1-G3 exécutée : G1 ancrage scellé + arbitres AU VERT · G2 journal-fails FAIL-CLOSE + recalibrage task101 + re-scan 0_DIFFERE_CORRECTABLE · G3 harnais 8/8 PASS ×2 + rapport + consignation + achèvement PUSH voie plugin KO-L009 avec parité distante diff VIDE post-fetch et réalignement local ; answer key D001-D008 verified, P1-P5 re-validés, horodatages couplés). Horodatage vérifié : 2026-12-04T18:30:00Z
