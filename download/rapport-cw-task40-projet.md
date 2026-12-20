# Rapport correct-work (projet) — Task 40 : tests fonctionnels photo → full stack corrigé, fonctionnel et optimisé

> Session web-92d3e6e0 · chat 257990c2 · harnais `scripts/verifier_cw_task40.py` (correct-work v2.12.2, mode PROJET « bloc par bloc » §1.7 — verdict global = pire des verdicts de blocs) · couplage gen-plan v3.49.0 obligatoire (§1.5) : plan E8-scellé `download/plan-task40-tests-fonctionnels-fullstack.md` (PASS 5/5 avant exécution).

## Périmètre vérifié

Photo oracle `upload/réservoir standard_2.jpg` (document MO-MF-013-F, TA-S-3055-020 rév. D, byte-identique à l'archive source du full stack) → chaîne G1-G3 de la suite 202 : build, tests fonctionnels (27/27 vitest + 36/36 API en direct), 16 éditions de fidélité + bug reset d'en-tête réparé, livrables consignés (`kps-converter-corrigé.zip`, rapport de tests, miroirs byte-identiques), puis correct-work (bloc) AU VERT.

## Re-verdict suite 203 (rond de correction 1/2)

Premier re-jeu du harnais : 3 blocs FAIL (B2, B5, B6) — journal-fails #9 (cause → correctif → re-jeu) :

| Bloc | Verdict 1ᵉʳ re-jeu | Diagnostic mécanique | Correctif | Verdict re-jeu |
|---|---|---|---|---|
| B1 plan + miroir | PASS | — | — | **PASS** |
| B2 worklog parité | FAIL (hôte ≠ dépôt) | ligne de garde É1-INSTALL ajoutée au worklog hôte par la réparation de la garde, absente du dépôt | garde consignée au dépôt (dépôt puis cp hôte, byte-identique) | **PASS** |
| B3 livrables | PASS | — | — | **PASS** |
| B4 motifs de fidélité | PASS | — | — | **PASS** |
| B5 arbitres re-jeux | FAIL (task101 rc=2) | ligne de garde É1-INSTALL tombée dans la fenêtre « 3 dernières suites » du scanner sans gabarit d'adjudication — faux positif récurrent de la garde D007 (précédent Task 32) | `task101-scan-differes.py` +1 règle (worklog `> É1-INSTALL` → METHODE) · selftest 48/48 rc=0 · miroir dépôt byte-identique | **PASS** |
| B6 re-jeu vitest + API | FAIL (script API rc=1) | `upload-photo` attendu 201 reçu 200 — asset MediaAsset SHA-256 de la photo préexistant en base depuis le re-jeu suite 202 ; le script de test assumait une base fraîche : non-idempotence du harnais (le contrat serveur de déduplication SHA-256 est correct) | T10 du script rendu RE-JOUABLE ×N : contrat création 201 → ré-upload 200 `deduplique:true` même id vérifié à chaque exécution sur un contenu unique par re-jeu ; photo réelle en sonde d'état honnête ; 36 verdicts inchangés · re-jeu ×2 : 36/36 rc=0 à chaque exécution | **PASS** |
| B7 git + E8 re-validé | PASS | — | — | **PASS** |

## Verdict global

**PASS** (7/7 blocs, rond de correction 1/2 — preuve mécanique : `scripts/cw-task40-projet-report.json`, horodatage du re-jeu, idempotent ×2).

## Reconductions et vérification croisée

- Aucun résidu de correction : les 3 FAIL du premier re-jeu sont éteints et prouvés par re-jeu (script API 36/36 ×2 · scanner `0_DIFFERE_CORRECTABLE` · selftest 48/48).
- Pendances propriétaire-seul reconduites sans invention d'action : révocation PAT critique (KO-L009) · lien de partage de discussion (substituts = clones `download/`) · mouvement GIF (Task 11).
- PUSH non demandé par la directive : aucun exécuté (KO-L009).

## Livrables de la chaîne Task 40

| Livrable | Emplacement |
|---|---|
| Full stack corrigé, fonctionnel et optimisé | `kps-converter/` (47 fichiers + build, 27/27 vitest, 36/36 API rejouables ×N) |
| Archive corrigée | `download/kps-converter-corrigé.zip` (59 entrées, 0 node_modules) |
| Rapport des tests fonctionnels | `download/rapport-task40-tests-fonctionnels-fullstack.md` (miroir dépôt byte-identique) |
| Plan E8-scellé | `download/plan-task40-tests-fonctionnels-fullstack.md` (miroir dépôt byte-identique) |
| Preuve harnais | `scripts/cw-task40-projet-report.json` (verdict PASS, 7/7) |
| Journal des FAILS | `KNOWLEDGE-repo/journal-fails.md` #8 et #9 (cause → correctif → re-jeu) |
