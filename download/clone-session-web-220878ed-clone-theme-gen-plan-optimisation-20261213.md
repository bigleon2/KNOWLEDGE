# CLONE THÉMATIQUE — Optimisation gen-plan et disciplines (file D-C-A-B-E, correctifs D, failles F1-F5)

> Session `web-220878ed-c362-40f9-b12a-5aa08335c14d` · chat `11059801-f545-4b90-993f-ee8388b25b2b` · canal `zai-web` · fuseau Europe/Paris · langue FRANÇAIS exclusif (règle d'or n°6).
> **Garde mono-source (v2.3.2)** : ce clone se suffit AU PÉRIMÈTRE du thème ; toute demande hors périmètre → orienter vers le clone complet 18ᵉ `clone-session-web-220878ed-20261213-suite219-archive-complete.md` (§0bis). Zéro improvisation hors ancrage.
> **Génération** : delta ALL 2026-12-13 — cache §1.13 (clone 17ᵉ, coupe suite 215) ; périmètre : suites 213, 215 (héritage 20261212) + 217, 219 (héritage antérieur : cf. clone thématique `gen-plan-optimisation` du 2026-11-29, byte-stable).

## §0 — RÈGLE ZÉRO (rappel) + §0bis — EXCLUSIONS

Règle zéro : les fichiers des sessions précédentes n'existent pas dans une nouvelle session — tout est reconstruit à partir des documents de la lignée ; ne jamais utiliser le verbe « conserver ».
Bootstrap canonique obligatoire à chaque activation, arbitres fresh avant tout commit (note d'exploitation).

**EXCLUSIONS (hors périmètre de ce clone — pointeurs)** :
- Thème `git-pendances` → clone thématique `git-pendances` 2026-12-13 + clone complet 18ᵉ §1bis.
- Thème `installation-ecosysteme` → clone thématique `installation-ecosysteme` 2026-12-13 + clone complet 18ᵉ §1bis.
- Thème `clone-chat-archivage` → clone thématique `clone-chat-archivage` 2026-12-13 + clone complet 18ᵉ §1bis.
- Faits transverses (PATs, chronologie des suites) → index ALL 2026-12-13, section « Faits transverses » (jamais injectés ici — check 9(a)).

## §1 — SESSIONS DU THÈME (suites 213+215 héritées + 217, 219)

| Session | Contenu |
|---------|---------|
| Task 50 / suite 213 (hérité) | Directive D (trace 1a2681d400e2ec0d) : correct-work (projet) --bloc — 21 correctifs (scanner formats, verifier-p2p8, verrou d'époque, batteries re-calées, goldens rescellés, sweep §0 v1.7.50), CW --bloc PASS 21/21 ×2. |
| Task 52 / suite 215 (hérité) | Directive E : harnais adversaire $FACON (20 tests) → 4 failles réelles corrigées (F1 année en dur, F2 AUTO_RX cron, F3 sweep §0 hors .agent, F4 faux OPEN auto-référentiels), rejeu POST 20/20 ×2, harmonisation. |
| Task 54 / suite 217 | Directive gen-plan 1a268710cde3ea59 « file d'attente (D, C, A, B, E) » : la file était DÉJÀ CLOSURE en suites 209-216 → ronde de VÉRIFICATION MÉCANIQUE de clôture (rejeus à HEAD, pas de ré-exécution) : A (task46 17/17 ×2), C (corpus PM-INSTALL v1.10.11 conforme, 3 refs re-pointées scripts/_archive/, copie scripts/ adjudiquée ARCHIVE_R4), B (4 clones delta + index + clone 17ᵉ poussés 2e82cbf9), E (task52 20/20 ×2). RÉGRESSION RÉELLE au rejeu de D : FAIL 19/21 (B2 4/6) — cause : entrée worklog 216 ajoutée APRÈS le scan de clôture (nom de clone « git-pendances » sans « CLÔTURÉS » dans RESORBE_RX) — classe F4/F5. CORRECTIF F5 : RESORBE_RX étendue « clôtur* » + 2 selftests (52→54) ; post-F5 : 0_DIFFERE ×2 (156), CW 21/21 ×2, task52 20/20 ×2 (détection réelle non éteinte). |
| Task 55 / suite 219 | gen-plan (step) trace 1a26dd35f8d65fa5 : correct-work (projet) final de chaîne — re-scan task101 → 0_DIFFERE_CORRECTABLE (167 marqueurs, items_open vide) ; CW --bloc rejeu : FAIL 20/21 (B1 2/3 — arbre non-committé) AVANT commit → PASS 21/21 ×2 APRÈS commit ; leçon : le check B1 exige un arbre git propre — procédure canonique = commit d'abord, rejeu ensuite. |

## §2 — ARTEFACTS DU THÈME

`scripts/task101-scan-differes.py` (selftest 54 cas, correctifs F1-F5) ; `scripts/task50-cw-bloc.py` (+ .json verdicts) ; `scripts/task46-tests-pm-install-persona.py` (17/17) ; `scripts/task52-tests-post-cw-bloc.py` (20/20) ; `download/task101-differes-report.json` (0_DIFFERE_CORRECTABLE 167) ; `download/consignation-suite217-verification-file-f5-20261212.md` ; `download/plan-task52-tests-post-cw-bloc-2026-12-12.md`.

## §3 — DÉCISIONS, DRIFTS (périmètre du thème)

**Décisions/conventions** : (a) ronde de vérification AVANT ré-exécution d'une file supposée ouverte (leçon suite 217 : la file était déjà close) ; (b) toute entrée worklog ajoutée après un scan de clôture peut réintroduire des faux OPEN auto-référentiels — re-scan post-consignation par CW --bloc = garde-fou mécanique ; (c) mots de clôture ajoutés au vocabulaire ⇒ entrée RESORBE_RX ; (d) CW --bloc B1 exige un arbre propre — commit d'abord, rejeu ensuite.

**Bugs corrigés** : F5 (RESORBE_RX « clôtur* », selftest 54) ; CW B1 (arbre propre, procédure commit-puis-rejeu).

**Context Drift** : ENRICHISSEMENT (RESORBE_RX « clôtur* », suite 217) ; CORRECTION (protocole de rejeu post-consignation, suite 219).

## §4 — INSTRUCTIONS DE REPRISE (POUR CE THÈME)

**État courant** : à la coupe suite 219 (tour 220), le périmètre de ce thème est AU VERT — file D-C-A-B-E vérifiée close, CW --bloc 21/21 ×2 à HEAD cc98d81f, scanner 0_DIFFERE_CORRECTABLE (167), selftest 54. Prochaine étape : conserver le protocole (re-scan post-consignation systématique, harnais adversaire après chaque chantier de correctifs).

## §5 — AUTO-CLONAGE THÉMATIQUE

Ce clone thématique grandit par ses propres sessions : à la prochaine activité du thème, régénérer avec un périmètre delta étendu (même slug, date nouvelle) — écrasement à l'identique si le périmètre est inchangé (idempotence §1.12.3) ; le clone complet 18ᵉ reste l'instantané canonique de clôture.

## §6 — VALIDATION (8 checks + check 9)

| Check | Verdict |
|-------|---------|
| 1 Auto-suffisance périmétrique (§0bis pointeurs) | PASS |
| 2 Complétude worklog du thème (sessions ci-dessus, preuves R4 : worklog.md + consignations) | PASS |
| 3 Complétude skills/artefacts du thème (§2) | PASS |
| 4 Complétude décisions du thème (§3) | PASS |
| 5 Complétude bugs du thème (cause+fix+résultat, §3) | PASS |
| 6 Complétude drifts du thème (§3) | PASS |
| 7 Exécutabilité (§4 état + prochaine étape) | PASS |
| 8 Auto-clonage (§5) | PASS |
| 9 Cohérence thématique (exclusions §0bis, slug au nom de fichier, preuves ≥2) | PASS |

**9/9 PASS** — check 9(a) : aucun contenu hors-thème dans §1-§3.
