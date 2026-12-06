# CLONE THÉMATIQUE — Installation de Flowith — plan et sessions login (session 2)

> **Date du clone** : 2026-12-06
> **Mode** : clone-chat (ALL) — thème « flowith-install » (check 9 : cohérence thématique)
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

**Périmètre** : Installation de Flowith — plan et sessions login (session 2) — Session 2 (2026-12-05).
**Preuves (R4, ≥ 2)** :
- download/plan-actions-flowith-install.md (E8 PASS, D002 failed honnête)
- journal-fails.md entrées LOGIN_TIMEOUT login3/login4 + clone n°1 §1.3 session 2

**Exclusions** (hors périmètre → clone complet) : toutes les autres sessions et thèmes de la discussion (bootstrap/Flowith/optimisation/P2-P8/Task 117 selon le cas), les décisions et livrables hors thème, la chaîne complète de certification.
### §1 — Sessions du thème

**Session 2 — Plan Flowith (2026-12-05)** : gen-plan v3.49.0 mode step — plan 4 groupes/10 tâches ≈ 2 800 #token (E8 PASS) ; G1 exécuté (0 processus canvas-cowork résiduel, shim /tmp/bin/xdg-open, cache npx sain, ensure-installed --check rc=0) ; G2 : 2 sessions login CLI émises (login3 code PAC-RSK, login4 code BQF-PXS), toutes deux expirées sans approbation (LOGIN_TIMEOUT 2,5 min — le CLI exige un clic navigateur, propriétaire absent de la fenêtre) ; D002 honnêtement `failed`, ré-émission 2/2 EN ATTENTE de la prochaine entrée propriétaire.

### §2 — Artefacts du thème

| Artefact | Rôle |
|---|---|
| download/plan-actions-flowith-install.md | Plan 4 groupes/10 tâches + answer key 4 décisions |
| scripts/verifier-answer-key-flowith.py | Arbitre answer key (adaptation règle d'or n°1) |

### §3 — Décisions, bugs, conventions du thème

- **Bugs** : LOGIN_TIMEOUT ×2 (login3/login4) — contrainte de présence, pas un bug agent ; sondage borné KO-L001 ≤ 2,5 min.
- **Décision** : ré-émission T2.1.1 (2/2 consommées à la prochaine entrée — ensuite escalade au propriétaire).
- **Drifts** : RECALIBRAGE du budget Flowith (contingences login ×1.2 intégrées au plan).

### §4 — Reprise POUR CE THÈME

1. Exécuter la garde É1-INSTALL (rc=0 attendu). 2. Ré-émission login : `npx -y https://edge.flowith.io/cw/canvas-cowork-2.3.3.tgz login --agent 'Z.ai'` avec shim /tmp/bin/xdg-open + setsid nohup ; donner lien + code au propriétaire IMMÉDIATEMENT, sondage borné KO-L001. 3. Si 3e timeout : STOP — escalade propriétaire (0 ré-émission au-delà de 2).

## §5 — AUTO-CLONAGE (thématique)

Ce clone thématique grandit par ses propres sessions (clone-chat (<theme>) à chaque clôture
du thème). La reprise GLOBALE de la discussion exige le clone complet
`download/mon-ecosysteme-task117-clone-2026-12-06.md` ou `clone-chat (ALL)` — ce clone se suffit AU PÉRIMÈTRE du thème (check 9).
