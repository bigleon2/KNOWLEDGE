# CLONE THÉMATIQUE — Analyse d'optimisation + PUBLICATION v3.50.0 et PUSH effectif (sessions 10, 11 — Task 120/121)

> **Clone parent** : mon-ecosysteme-task121-clone-2026-12-06.md (clone n°4 — source canonique multi-thèmes)
> **Périmètre** : sessions 10/11 — analyse NON-OPTIMISABLE, publication COMMIT, PUSH avec clé propriétaire, correctif garde, correct-work --bloc.

## §0 — Garde mono-source

Ce clone couvre UNIQUEMENT le thème « publication-push ». Toute demande hors périmètre → clone complet (clone parent). Règle absolue du thème : **clé propriétaire = usage transitoire uniquement** (GIT_ASKPASS éphémère, jamais écrite/persistée/echoée ; scan-jetons rc=0 pré-commit).

## Faits clés du thème

- **Task 120 (session 10, trace 1a24a5f6c009a0d9)** : analyse 16/16 ×2 — 8 candidats O1-O8 TOUS potentiel nul/rejeté/hors-voie (marges plafond 0,35/0,37 %, mécanique P2-P8 épuisée ; CTX embarqué = auto-portance REJETÉ ; SHARED hors flux = gain 0 ; PM corpus hors voie) → **NON-OPTIMISABLE SANS DÉGRADATION** → branche SINON « COMMIT + PUSH ». Publication : réplication profil→dépôt 439 chemins SHA-vérifiée, commit 72bfdd22 (arbitres fresh VERTS pré-commit) ; push git BLOQUÉ (KO-L009 — aucun jeton disponible) → consignation autonome suite 200 via plugin (6b623368) + commit re-joué au-dessus ; PENDANCE push ouverte.
- **Task 121 (session 11, trace 1a24a88856c78885, 5 items)** :
  1. **Tests gen-plan redondances/perf** : harnais `scripts/task121-tests-genplan.py` 19/19 ×2 — garde idempotente 3× (0 réparation répétée), `--reinstall` no-op (« Déjà installé »), `--quiet` isolé 24 o rc=0 (après correctif), fast-path ligne 12 = 570 tokens vs 10 202, 0 lecture lourde en voie normale (mentions @mon-ecosysteme = liste de présence), 0 bump (aucun v3.51), propagate idempotent (2e passage 0/0/0 + 0 delta golden ×9), journal-versions archive R4 cohérente, reprise 199 ≤ 800 (P5), latences médianes 39-43 ms (seuil 51,6), arbitres ALL PASS, certification ×2 verdicts identiques 6/6.
  2. **correct-work (projet) --bloc .** : blocs B1-B5 (items 1-5), verdicts par bloc, findings initiaux → corrections re-vérifiées (rapport `download/rapport-correct-work-task121-bloc.md`).
  3. **Corrections différés** : DÉFAUT découvert par le test — `--quiet` isolé → rc=64 + dump usage 2 694 o (~600 tokens inutiles) ; correctif G3 addition pure (argv_modes filtre le modificateur, mode défaut --check, chaîne arbitre P5-P3 `QUIET = "--quiet" in sys.argv` verbatim) → 24 o rc=0 (−99 % émission). Flowith : contingence présence propriétaire (commande de relance au journal-fails). 5 calibrages harnais fermés §1.18 (l'arbitre défaillant était le harnais — KO-L003).
  4. **PUSH EFFECTIF** : scan-jetons rc=0 pré-commit → sync 14 chemins (garde corrigée, harnais, golden master, livrables, journal, worklog suite 201) → commit 14a63864 (auteur bigleon2) → `git push origin main` avec clé transitoire → **`6b623368..14a63864 main -> main`** → parité HEAD=origin/main CONFIRMÉE (fetch + rev-parse). Pendance Task 120 fermée — publication EFFECTIVE.
  5. **Clones** : clone n°4 + 6 thématiques + index (présent lot).
- **Levier résiduel réalisé** : persistance durable v3.50.0 au miroir publié (≈ 50 000 #token par réversion S3 future évitée — ratio ×192).

## Livrables persistés (disque)

`download/rapport-task120-analyse-optimisation.json`, `download/rapport-task120-publication.json`, `scripts/task120-{analyse-optimisation-tokens,publication-v3500}.py`, `download/plan-actions-task121-genplan-redondances-push.md`, `scripts/task121-{tests-genplan,publication}.py`, `scripts/golden-master-task121/avant-sha.txt`, `download/rapport-task121-tests-genplan.json`, `download/rapport-correct-work-task121-bloc.md`, clones task121 (n°4 + thématiques ×6 + index).
