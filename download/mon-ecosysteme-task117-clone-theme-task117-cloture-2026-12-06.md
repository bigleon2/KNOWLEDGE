# CLONE THÉMATIQUE — Task 117 — plan, harnais F+P, cascade de confirmation, clôtures (sessions 5 et 7-8)

> **Date du clone** : 2026-12-06
> **Mode** : clone-chat (ALL) — thème « task117-cloture » (check 9 : cohérence thématique)
> **Version clone-chat** : 2.3.2
## §0 — RÈGLE ZÉRO — CONTEXTE PERDU

Les fichiers des sessions précédentes n'existent pas dans cette nouvelle session.
Tu dois **reconstruire** l'intégralité du contexte à partir de ce document.
Ne jamais utiliser le verbe « conserver » — tout est à recréer.

Contexte matériel : sandbox Linux (Python 3.12), écosystème Knowledge installé sous `skills/`
(garde É1-INSTALL : `python3 skills/gen-plan/scripts/ensure-installed.py --check`, rc=0 attendu —
réinstallation PM INSTALL /1 SEULEMENT si rc≠0, jamais sinon). Dépôt miroir `KNOWLEDGE-repo/`
(HEAD bd988fbc, jamais poussé — KO-L009). `skills/` volatil (S3) ; worklog/download/scripts persistés (git).

**Garde mono-source (v2.3.2)** : toute demande hors du périmètre de ce clone thématique →
orienter vers le clone complet `download/mon-ecosysteme-task117-clone-2026-12-06.md` (cf. §0bis) — zéro improvisation hors ancrage.

## §0bis — PÉRIMÈTRE ET EXCLUSIONS (check 9)

**Périmètre** : Task 117 — plan, harnais F+P, cascade de confirmation, clôtures (sessions 5 et 7-8) — Session 5 (2026-12-05) + sessions 7-8 (2026-12-06).
**Preuves (R4, ≥ 2)** :
- download/plan-actions-task117-tests-cascade-cloture.md (E8 PASS, answer key TA-TE)
- scripts/task117-tests-fp.py + download/rapport-task117-tests-fp.json (23/23 ×2) + clone n°2/n°3

**Exclusions** (hors périmètre → clone complet) : toutes les autres sessions et thèmes de la discussion (bootstrap/Flowith/optimisation/P2-P8/Task 117 selon le cas), les décisions et livrables hors thème, la chaîne complète de certification.
### §1 — Sessions du thème

**Session 5 — ouverture Task 117 (2026-12-05)** : garde rc=0 INSTALLE-REPARÉ ; É5-ROUTAGE COMPLEXE 3/5 ; plan `download/plan-actions-task117-tests-cascade-cloture.md` écrit + answer key mécanique TA-TE + verdict E8 PASS (horodatage 2026-12-05T11:05:00Z) + PLAN-AFFICHE worklog ; exécution interrompue à G1 (contexte).

**Session 8 — directive « clone-chat avant toute chose » puis reprise (2026-12-06, trace 1a24a37555125d15)** : clone-chat exécuté EN PREMIER (clone n°2, 8/8 checks, worklog inscrit) ; recommence = garde rc=0 + reprise du plan ; RÉAPPLICATION post-S3 exécutée (thème frère) ; G1 harnais `scripts/task117-tests-fp.py` (pattern task114) : 23/23 PASS ×2 idempotent — (F) garde ×3 modes, formes v3.50.0/v1.10.10/v1.7.50, KB/ECO_SKILLS/PM/ULTRA, archive round-trip 9/9, citations sans stale, arbitre 53/53, réapplication déterministe 30 613 o ; (P) latence garde --quiet 39-44 ms / --check médiane < 1 s, empreinte --quiet 5 tokens, gains gen-plan −16 228 o (−34,6 %) et PM-INSTALL −26 542 o (−39,4 %), integrity 0,04 s ; 2 FAILs initiaux (F7/P3 — taille pré-correctif PEK encodée) corrigés par étalonnage KO-L003 (30 610 + 3 o) ; G3 cascade de CONFIRMATION (TA) : propagate idempotent, certification ×2 6/6 identiques, integrity 120/120, arbitre 53/53, round-trip 9/9, garde ×3 — AUCUN bump (jamais de version sans modification) ; G5 présents clones + (ALL).

### §2 — Artefacts du thème

| Artefact | Rôle |
|---|---|
| download/plan-actions-task117-tests-cascade-cloture.md | Plan Task 117 (answer key TA-TE, E8 PASS) |
| scripts/task117-tests-fp.py + download/rapport-task117-tests-fp.json | Harnais F+P (×2 idempotent) + rapport mesuré |
| download/mon-ecosysteme-task117-clone-2026-12-06.md | Clone complet (n°2 → n°3, mécanisme §5) |
| download/mon-ecosysteme-task117-clone-theme-*.md + themes-index | Clone-chat (ALL) — clones thématiques + index |

### §3 — Décisions, bugs, conventions du thème

- **Décisions answer key** : TA cascade au bon état (confirmation idempotente, 0 bump) ; TB harnais périmètre récent (réapplication incluse) ; TC performances MESURÉES avec baselines 46 841/67 352 ; TD FAIL-CLOSE §1.18 ; TE clones + index (union ≈ faits clés).
- **Bugs corrigés** : F7/P3 étalonnage harnais (taille pré-PEK) ; clone n°2 check c2 (artefact regex).
- **Drifts** : CORRECTION exécution conditionnée à la réparation S3 ; ENRICHISSEMENT chaîne (réapplication PUIS G1→G5, correct-work EN FIN).

### §4 — Reprise POUR CE THÈME

Chaîne restante après les présents clones : G4 correct-work (projet) EN FIN de chaîne (rapport + worklog) puis bloc récapitulatif au chat. Verdicts à relire : download/rapport-task117-tests-fp.json + scripts/certification-report.json.

## §5 — AUTO-CLONAGE (thématique)

Ce clone thématique grandit par ses propres sessions (clone-chat (<theme>) à chaque clôture
du thème). La reprise GLOBALE de la discussion exige le clone complet
`download/mon-ecosysteme-task117-clone-2026-12-06.md` ou `clone-chat (ALL)` — ce clone se suffit AU PÉRIMÈTRE du thème (check 9).
