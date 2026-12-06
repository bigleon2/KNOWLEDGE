# CLONE THÉMATIQUE — Optimisation gen-plan et prompts génériques (session 3)

> **Date du clone** : 2026-12-06
> **Mode** : clone-chat (ALL) — thème « optimisation-gen-plan » (check 9 : cohérence thématique)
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

**Périmètre** : Optimisation gen-plan et prompts génériques (session 3) — Session 3 (2026-12-05).
**Preuves (R4, ≥ 2)** :
- download/ANALYSE-GEN-PLAN-OPTIMISATION.md + PROMPTS-GENERIQUES-OPTIMISES.md
- download/rapport-correct-work-projet.md (verdict PASS) + scripts/verifier-optimisation-genplan.py

**Exclusions** (hors périmètre → clone complet) : toutes les autres sessions et thèmes de la discussion (bootstrap/Flowith/optimisation/P2-P8/Task 117 selon le cas), les décisions et livrables hors thème, la chaîne complète de certification.
### §1 — Sessions du thème

**Session 3 — Optimisation gen-plan (2026-12-05)** : constat chiffré mesuré (SKILL.md 46 841 o > 30 Kio ; PM-INSTALL 67 352 o ; grille-token 12 200 estimé vs ~52 000 réels ×3-4) ; 5 causes racines (C1 ordre d'installation au lieu de garde, C2 URLs blob, C3 surpoids SKILL.md, C4 double chemin garde/pipeline, C5 sémantique creuse) ; 8 propositions P1-P8 (PROPOSITION SEULE — 0 mutation skills/, P6 vérifié) ; 5 prompts génériques réécrits (/1-/5 + /R réinstallation explicite) ; correct-work(projet) PASS après 2 FAILs corrigés (URL raw de répertoire 404 ; format numérique de l'arbitre).

### §2 — Artefacts du thème

| Artefact | Rôle |
|---|---|
| download/ANALYSE-GEN-PLAN-OPTIMISATION.md | Diagnostic chiffré + P1-P8 + priorisation |
| download/PROMPTS-GENERIQUES-OPTIMISES.md | Prompts /1-/R réécrits + règles de style |
| download/plan-actions-optimisation-gen-plan.md | Plan gen-plan mode step |
| download/rapport-correct-work-projet.md | Rapport correct-work(projet) — PASS |
| scripts/verifier-optimisation-genplan.py | Arbitre 6 contrôles (×2 idempotent) |

### §3 — Décisions, bugs, conventions du thème

- **Décision propriétaire** : « je valide les prompts optimisés » → déclenche l'application P2-P8 (thème frère).
- **Bugs corrigés** : URL raw de répertoire (arbre = page github.com, fichier = raw HTTP 206) ; faux-négatif arbitre P3 (normalisation formats numériques KO-L003).
- **Conventions** : garde JAMAIS installation (~200 tokens vs ~50 000) ; imbrication simple des prompts.
- **Drifts** : MODIFICATION /2 (installe → garde) ; ENRICHISSEMENT /R ; RECALIBRAGE coût visible à E4.

### §4 — Reprise POUR CE THÈME

Les P1-P8 ont été APPLIQUÉS en session 4 (voir thème application-p2-p8-reapplication) — ce thème est CLÔTURÉ côté propositions ; la publication des prompts génériques au dépôt reste une décision propriétaire (KO-L009).

## §5 — AUTO-CLONAGE (thématique)

Ce clone thématique grandit par ses propres sessions (clone-chat (<theme>) à chaque clôture
du thème). La reprise GLOBALE de la discussion exige le clone complet
`download/mon-ecosysteme-task117-clone-2026-12-06.md` ou `clone-chat (ALL)` — ce clone se suffit AU PÉRIMÈTRE du thème (check 9).
