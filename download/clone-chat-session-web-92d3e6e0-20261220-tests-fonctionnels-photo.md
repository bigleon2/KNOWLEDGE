# CLONE THÉMATIQUE — TESTS FONCTIONNELS PHOTO — Reproduction KPS, tests photo, conversion identique parente (web-92d3e6e0)

> **Date du clone** : 2026-12-20
> **Mode** : `clone-chat (ALL)` — v2.3.2
> **Thème** : Tests fonctionnels photo → full stack corrigé (slug : tests-fonctionnels-photo)
> **Périmètre** : suites 201-203 (2026-12-20, traces 1a28d668b6fbdcb9 · 1a292d0a9350c095 · 1a292e05d651b455)
> **Preuves du périmètre (≥2)** : worklog l. 397-438 · plan-task40 + rapport-task40-tests-fonctionnels-fullstack.md · kps-converter-corrigé.zip · rapport-cw-task40-projet.md 7/7
> **Projet global** : clone complet de référence clone-chat-session-web-92d3e6e0-20261220.md
> **Version clone-chat** : 2.3.2

---

## §0 — RÈGLE ZÉRO — CONTEXTE PERDU + PÉRIMÈTRE

Les fichiers des sessions précédentes n'existent pas dans cette nouvelle session. Tu dois **reconstruire** l'intégralité du contexte du thème à partir de ce document. Ne jamais utiliser le verbe « conserver » — tout est à recréer.

**Auto-suffisance périmétrique** : ce clone se suffit AU PÉRIMÈTRE du thème tests-fonctionnels-photo. La reprise GLOBALE exige le clone complet ou `clone-chat (ALL)`.

**Garde mono-source (v2.3.2)** : toute demande hors périmètre → orienter vers le clone complet, cf. §0bis ; zéro improvisation hors ancrage.

### §0bis — Exclusions (hors périmètre du thème)

| # | Exclu (thème / sections) | Où le retrouver |
|---|--------------------------|-----------------|
| 1 | Reproduction + plan STEP (193-198) | clones thématiques reproduction-kps-converter + plan-step-regen-cw-push |
| 2 | Comparatif (199-200) | clone thématique comparatif-kps-parente |
| 3 | Conversion identique parente (204-207) | clone thématique conversion-kps-identique-parente |
| 4 | Relecture des règles/protocoles (suite 203 intro) | clone complet §3.3 |

---

## §1 — CHRONOLOGIE DU THÈME

### §1.1 Résumé du thème

La photo upload/réservoir standard_2.jpg (standard non-KPS MO-MF-013-F, TA-S-3055-020 rév. D — byte-identique à l'archive source du full stack, sha256 3d4d5109847d…) sert d'oracle de fidélité pour des tests fonctionnels cohérents sur tout le stack : build (27/27 vitest existants), API en direct (36/36 verdicts), 16 éditions chirurgicales de fidélité (approbateur Fabien BERNAERT ajouté de bout en bout schéma→seed→Zod→serialiser→PUT→exports→miroir kpsAudit→UI ; annotation manuscrite « ④ CLAMP → 3J09900182 » portée en pointsAttention ; libellé littéral « ⑤ JOINT ») et un BUG réel découvert par test (demo/reset ne restaurait pas les en-têtes — upsert update:{{}}) réparé avec test dédié. Le re-verdict correct-work (projet) a exigé 2 rounds (parité worklog rompue par la trace de garde, faux positif scanner D007, non-idempotence du harnais T10) — les trois FAIL réparés par re-jeu, verdict final PASS 7/7.

### §1.2 Table des sessions du thème

| # | Date | Session / fenêtre | Livrables du thème |
|---|------|-------------------|--------------------|
| 1 | 2026-12-20 10:45 | Task 40 / suite 201 — ouverture | Faits photo extraits · plan E8 scellé PASS 5/5 · écarts E-a/E-b/E-c consignés |
| 2 | 2026-12-20 11:15 | Task 40 / suite 202 — clôture exécution | 27/27 + 36/36 · 16 éditions + bug reset réparé · zip corrigé 59 entrées |
| 3 | 2026-12-20 12:20 | Task 40 / suite 203 — re-verdict CW projet | 3 blocs FAIL (B2/B5/B6) → réparés → PASS 7/7 (rond 1/2) · reformulations (rond 2/2) |

### §1.3 Détail par session

**Suite 201** : É1-INSTALL AMNESIE-DETECTEE (seeds absents — réinjection plateforme) → repli bootstrap canonique → INSTALLE-REPARÉ (réparation autorisée : garde non amorçable) ; faits photo : 4 signataires datés, révisions A-D conformes, nomenclature 7, couples 12~13,5 / 9~11 Nm, annotation manuscrite ; cachet rouge 21/10/2024 = réception (non date d'effet).
**Suite 202** : npm install ×3 + prisma db push + seed count=1 + build rc=0 ; 26/26 AVANT correctifs ; 16 éditions count==1 ; bug reset en-tête → test de fidélité dédié → 27/27 ; script API : 1ʳᵉ exécution FAIL 22/36 (chemins /api omis, journal-fails #8) → 36/36 rc=0 ; latences 1,2-1,7 ms ; livrables + miroirs + consignation ×2 — PUSH non demandé.
**Suite 203** : relecture PM SHARED §0/§9 + PM CORRECT-WORK §1.7/§2.7 ; re-jeu harnais : B2/B5/B6 FAIL → causes racines (asset préexistant = contrat de dédup correct, harnais non idempotent ; trace de garde hors gabarits scanner ; parité rompue) → correctifs (T10 re-jeuable ×N sur contenu unique ; +1 règle d'adjudication ; parité rétablie) → PASS 7/7 ; rond 2 : 2 candidats OPEN reformulés + re-miroirs.

---

## §2 — ARTEFACTS DU THÈME

### §2.1 Skills créés ou modifiés (thème)

Aucun — mobilisés : gen-plan v3.49.0 (plan D001-D008), correct-work v2.12.2 (mode projet bloc par bloc, 2 rounds max §1.7).

### §2.2 Scripts créés ou modifiés (thème)

| Script | Description | Preuve |
|--------|-------------|--------|
| scripts/task40-tests-api.sh | 36 verdicts API en direct, re-jeuable ×N | 36/36 rc=0 à chaque exécution |
| scripts/task40-applique-correctifs.py | 16 éditions chirurgicales count==1 | 27/27 vitest |
| scripts/task40-generer-fixture-fr.py | Fixtures françaises de test | vitest |
| scripts/verifier_cw_task40.py | Harnais CW projet B1-B7 | PASS 7/7, idempotent ×2 |
| scripts/task101-scan-differes.py | +1 règle « > É1-INSTALL → METHODE » | selftest 48/48 |

### §2.3 Artefacts produits (thème)

| Fichier | Taille | Description |
|---------|--------|-------------|
| kps-converter/ (corrigé) | ~2,9 Mo | 27/27 vitest + 36/36 API rejouables ×N |
| download/kps-converter-corrigé.zip | ~3 Mo | Archive corrigée (59 entrées, 0 node_modules) |
| download/plan-task40-tests-fonctionnels-fullstack.md | ~3 Ko | Plan E8-scellé D001-D008 |
| download/rapport-task40-tests-fonctionnels-fullstack.md | ~4 Ko | Rapport des tests (miroir dépôt) |
| download/rapport-cw-task40-projet.md | ~3 Ko | Re-verdict PASS 7/7 + journal-fails #8/#9 |

---

## §3 — DÉCISIONS CLÉS DU THÈME

### §3.1 Décisions de l'utilisateur (thème)

| # | Décision | Contexte | Conséquence |
|---|----------|----------|-------------|
| 1 | Tests fonctionnels cohérents via la photo | Photo = document source exact | 3 écarts photo corrigés + 1 bug réel réparé |
| 2 | Livrer corrigé/fonctionnel/optimisé | — | Full stack + zip corrigé livrés |

### §3.2 Bugs corrigés (thème)

| # | Bug | Cause | Fix | Résultat |
|---|-----|-------|-----|----------|
| 1 | demo/reset ne restaurait pas les en-têtes | upsert update:{{}} | upsert restaurateur + test dédié | 27/27 |
| 2 | Script API FAIL 22/36 | Chemins /api omis | Corrigés (journal-fails #8) | 36/36 |
| 3 | T10 non-idempotent (attendu 201, reçu 200) | Harnais assumait base fraîche ; dédup SHA-256 = contrat correct | T10 re-jeuable ×N sur contenu unique (201 frais / 200 dédup) | 36/36 ×2 (journal-fails #9) |
| 4 | B2/B5 faux positifs | Trace de garde + scanner | Parité consignée au dépôt ; +1 règle d'adjudication | PASS 7/7 |

### §3.3 Conventions établies (thème)

| Convention | Règle | Exemple |
|------------|-------|---------|
| Oracle photo byte-identique | Tester contre le document source exact (cmp silencieux) | sha256 3d4d5109847d… |
| Idempotence du HARNIS | Le harnais doit être re-jeuable ×N, pas seulement le serveur | Leçon suite 203 |

### §3.5 Évolutions de contexte du thème (Context Drift)

| # | Type | Avant | Après | Session | Ligne worklog | Raison |
|---|------|-------|-------|---------|---------------|--------|
| 1 | ENRICHISSEMENT | 26 tests | 27 tests (test de fidélité reset en-tête) | suite 202 | worklog l. 412 | Bug découvert par test |
| 2 | RECALIBRAGE | Contrat upload 201 seulement | 201 frais / 200 dédup journalisé honnêtement | suite 203 | worklog l. 429 | Idempotence harnais |

---

## §4 — INSTRUCTIONS DE REPRISE DU THÈME

### État courant du sous-projet

CLOSE — full stack corrigé/fonctionnel/optimisé (27/27 + 36/36 ×N), zip corrigé livré, CW projet re-verdict PASS 7/7, journal-fails #8/#9 fermés. Les corrections fidélité (approbateur, annotation, libellé) sont ensuite portées/transformées par le thème conversion-kps-identique-parente (certaines hypothèses y sont réalignées sur le canon parent).

### Prochaine étape exécutable

Aucune (CLOSE) — pour rejouer : npm install ×3, prisma db push, seed, npm test, bash scripts/task40-tests-api.sh (serveur tsx sur :3001).

### Fichiers à reconstruire en priorité

1. **scripts/task40-tests-api.sh** — le harnais 36 verdicts re-jeuable
2. **download/rapport-task40-tests-fonctionnels-fullstack.md** — l'état des tests
3. **scripts/verifier_cw_task40.py** — le harnais CW 7/7

---

## §5 — AUTO-CLONAGE THÉMATIQUE

Ce clone est auto-référentiel SUR SON PÉRIMÈTRE : reprise par ce clone, croissance par ré-exécution `clone-chat (tests-fonctionnels-photo)`, carte des thèmes par `clone-chat --theme`, canon absorbé par le clone complet.

**Validation** : 8 checks standards + check 9 (cohérence thématique) = 9/9 PASS.
