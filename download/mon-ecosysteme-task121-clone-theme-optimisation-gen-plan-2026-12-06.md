# CLONE THÉMATIQUE — Optimisation gen-plan + prompts génériques (session 3)

> **Clone parent** : mon-ecosysteme-task121-clone-2026-12-06.md (clone n°4 — source canonique multi-thèmes)
> **Périmètre** : session 3 (2026-12-05) — diagnostic tokens et propositions d'optimisation gen-plan (PROPOSITION SEULE, validée par le propriétaire en session 4).

## §0 — Garde mono-source

Ce clone couvre UNIQUEMENT le thème « optimisation-gen-plan ». Toute demande hors périmètre → clone complet (clone parent).

## Faits clés du thème

- **Diagnostic tokens** : consommation réelle d'une session de démarrage ≈ 50 000 #token vs ≈ 12 200 estimés par la grille → écart ×4 — base de la proposition P1-P8.
- **8 propositions (PROPOSITION SEULE R2)** : P1 fast-path lecture PM-INSTALL ; P2 condensation SKILL.md (tables → references/ R4) ; P3 garde `--quiet` (rc+verdict ~30 tokens) ; P5 contingences grille-token ; P7 marqueur `scripts/verdict-installation.json` (MARQUEUR-CONCORDANT) ; P8 règle normative (garde d'abord, lecture complète seulement si rc≠0 // /R) ; + P4/P6 recalibrages citations/sweep.
- **5 prompts génériques /1-/R réécrits** : `download/PROMPTS-GENERIQUES-OPTIMISES.md` — URL ARBRE en page github.com (raw ne sert pas les listings — HTTP 404 corrigé), URL FICHIER (PM INSTALL) en raw seule (HTTP 206 vérifié).
- **Correct-work (projet) PASS** : 2 FAILs corrigés (URL raw répertoire 404 ; format numérique arbitre — KO-L003 invariant dynamisé, « 12 200 » vs « 12200 »).
- **Validation propriétaire** (décision #2 du clone parent §3.1) : « je valide les prompts optimisés, puis applique P2-P8 aux formes installées (avec cascade KO-L004) » → exécution session 4.

## Livrables persistés (disque)

`download/ANALYSE-GEN-PLAN-OPTIMISATION.md`, `download/PROMPTS-GENERIQUES-OPTIMISES.md`, `download/plan-actions-optimisation-gen-plan.md`, `download/rapport-correct-work-projet.md`, `scripts/verifier-optimisation-genplan.py`.
