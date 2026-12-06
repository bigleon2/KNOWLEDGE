# CLONE THÉMATIQUE — Bootstrap et certification de l'écosystème (session 1)

> **Date du clone** : 2026-12-06
> **Mode** : clone-chat (ALL) — thème « bootstrap-certification » (check 9 : cohérence thématique)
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

**Périmètre** : Bootstrap et certification de l'écosystème (session 1) — Session 1 (2026-12-05).
**Preuves (R4, ≥ 2)** :
- worklog.md Task 1-3 (bootstrap consolidé, réparations, re-certification)
- scripts/bootstrap-ecosysteme.py + download/bootstrap-ecosysteme-rapport.json

**Exclusions** (hors périmètre → clone complet) : toutes les autres sessions et thèmes de la discussion (bootstrap/Flowith/optimisation/P2-P8/Task 117 selon le cas), les décisions et livrables hors thème, la chaîne complète de certification.
### §1 — Sessions du thème

**Session 1 — Bootstrap écosystème (2026-12-05)** : clone bigleon2/KNOWLEDGE (épinglé 673382bc, réaligné main → bd988fbc), `scripts/bootstrap-ecosysteme.py` (entrée consolidée canonique GO-1 Task 107) : dry-run 58 divergences hôte, installation canonique 58 SHA, sweep §0, certification — premier verdict ECHEC 4/6 (faux doublon download/README.md plateforme + worklog absent) → réparations → re-certification idempotente ×2 INSTALLE. Suite prévue : installation Flowith.

### §2 — Artefacts du thème

| Artefact | Rôle |
|---|---|
| scripts/bootstrap-ecosysteme.py | Entrée consolidée canonique du bootstrap de session (pipeline PM-INSTALL §3.2-c) |
| download/bootstrap-ecosysteme-rapport.json | Rapport d'installation (58 SHA) |
| download/mon-ecosysteme_archive.zip | Archive d'intégrité scellée (round-trip — rescellée aux cascades) |
| skills/ (58 formes) | Profil installé certifié |

### §3 — Décisions, bugs, conventions du thème

- **Bugs corrigés** : faux doublon corpus↔download (marqueur plateforme supprimé — artefact S3 règle d'or n°1) ; worklog absent (créé).
- **Conventions** : bootstrap consolidé en 1 commande ; certification ×2 idempotente ; worklog SHARED §1.4.
- **Drifts** : aucun (session unique, aucun contexte renversé).

### §4 — Reprise POUR CE THÈME

État courant : écosystème certifié 6/6 (voir clone complet §4 pour la chaîne complète). La prochaine étape exécutable de CE thème : re-jeu garde É1-INSTALL (rc=0 attendu) puis bootstrap ×2 si doute.

## §5 — AUTO-CLONAGE (thématique)

Ce clone thématique grandit par ses propres sessions (clone-chat (<theme>) à chaque clôture
du thème). La reprise GLOBALE de la discussion exige le clone complet
`download/mon-ecosysteme-task117-clone-2026-12-06.md` ou `clone-chat (ALL)` — ce clone se suffit AU PÉRIMÈTRE du thème (check 9).
