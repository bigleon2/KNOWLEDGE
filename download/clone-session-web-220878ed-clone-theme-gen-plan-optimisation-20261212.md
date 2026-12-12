# CLONE THÉMATIQUE — Optimisation gen-plan & correct-work (directives D et gen-plan step)

> Session `web-220878ed-c362-40f9-b12a-5aa08335c14d` · chat `11059801-f545-4b90-993f-ee8388b25b2b` · canal `zai-web` · fuseau Europe/Paris · langue FRANÇAIS exclusif (règle d'or n°6).
> **Garde mono-source (v2.3.2)** : ce clone se suffit AU PÉRIMÈTRE du thème ; toute demande hors périmètre → orienter vers le clone complet 17ᵉ `clone-session-web-220878ed-20261212-suite216-archive-complete.md` (§0bis). Zéro improvisation hors ancrage.
> **Génération** : delta ALL 2026-12-12 — cache §1.13 (clone 16ᵉ, coupe suite 211) ; périmètre : suites 213 et 215 (Tasks 50, 52) (héritage antérieur : cf. clone thématique `gen-plan-optimisation` du 2026-11-29, byte-stable).

## §0 — RÈGLE ZÉRO (rappel) + §0bis — EXCLUSIONS

Règle zéro : les fichiers des sessions précédentes n'existent pas dans une nouvelle session — tout est reconstruit à partir des documents de la lignée ; ne jamais utiliser le verbe « conserver ».
Bootstrap canonique obligatoire à chaque activation, arbitres fresh avant tout commit (note d'exploitation).

**EXCLUSIONS (hors périmètre de ce clone — pointeurs)** :
- Thème `git-pendances` → clone thématique `git-pendances` 2026-12-12 + clone complet 17ᵉ §1bis.
- Thème `installation-ecosysteme` → clone thématique `installation-ecosysteme` 2026-12-12 + clone complet 17ᵉ §1bis.
- Thème `clone-chat-archivage` → clone thématique `clone-chat-archivage` 2026-12-12 + clone complet 17ᵉ §1bis.
- Faits transverses (PATs, suites worklog hors périmètre) → index ALL 2026-12-12, section « Faits transverses » (jamais injectés ici — check 9(a)).

## §1 — SESSIONS DU THÈME (suites 213 et 215 (Tasks 50, 52))

| Session | Contenu |
|---------|---------|
| Task 50 / suite 213 | Directive D 1a2681d400e2ec0d : CW (projet) --bloc — 21 correctifs (scanner formats d'en-tête, verifier-p2p8 pins v1.10.11 + BASE 53/53, verrou d'époque cw-117, batteries task121/122 re-calées, goldens rescellés NO-OP, worklog hôte resynchronisé, sweep §0 v1.7.50) — PASS 21/21 ×2. |
| Task 52 / suite 215 | Directive gen-plan (step) 1a2683a22bfa1b81+1a2683cf22f655e1 : harnais adversaire $FACON (20 tests) sur les 7 éléments corrigés — rejeu PRÉ 10/16 → 4 failles réelles corrigées (F1-F4) ; baseline p2p8 clarifiée ; rejeu POST 20/20 ×2 ; CW(projet) fin de chaîne AU VERT. |

## §2 — ARTEFACTS DU THÈME

`scripts/task50-cw-bloc.py` (harnais CW B1-B5), `scripts/task50-reseal-golden-masters.py`, `scripts/task52-tests-post-cw-bloc.py` + JSON, `scripts/task52-aligne-s0-agents.py`, `download/plan-task52-tests-post-cw-bloc-2026-12-12.md` (7/7 PASS), `download/consignation-suite213-cw-bloc-differes-20261212.md`.

## §3 — DÉCISIONS, DRIFTS (périmètre du thème)

**Décisions/conventions** : Convention (b) goldens « avant-sha » ≠ goldens d'état courant (rescellage interdit, R4) ; convention (a) harnais adversaire systématique après chaque chantier de correctifs ; directive E assumée comme extension des tests $FACON/$FACON2 du cadre A.

**Context Drift** : CORRECTION ×3 (F1 regex années, F2 motif cron générique, F3 sweep .agent chirurgical) + ENRICHISSEMENT (F4 DOC_VERDICT_CW) + CORRECTION (sémantique goldens) — cf. §3.5 du clone 17ᵉ entrées 12-16.

## §4 — INSTRUCTIONS DE REPRISE (POUR CE THÈME)

**État courant** : à la coupe suite 215 (tour 216), le périmètre de ce thème est AU VERT et clos — Toute nouvelle directive gen-plan (step) : plan STEP autonome sans porte, harnais $FACON, re-jeux ×2, CW(projet) fin de chaîne ; réutiliser le cadre adversaire task52.

## §5 — AUTO-CLONAGE THÉMATIQUE

Ce clone thématique grandit par ses propres sessions : à la prochaine activité du thème, régénérer avec un périmètre delta étendu (même slug, date nouvelle) — écrasement à l'identique si le périmètre est inchangé (idempotence §1.12.3) ; le clone complet 17ᵉ reste l'instantané canonique de clôture.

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
