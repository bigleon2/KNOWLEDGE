# CLONE THÉMATIQUE — Application P2-P8 aux formes installées + réapplication post-S3 (sessions 4 et 6-7)

> **Date du clone** : 2026-12-06
> **Mode** : clone-chat (ALL) — thème « application-p2-p8-reapplication » (check 9 : cohérence thématique)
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

**Périmètre** : Application P2-P8 aux formes installées + réapplication post-S3 (sessions 4 et 6-7) — Session 4 (2026-12-05) + sessions 6-7 (2026-12-05→06).
**Preuves (R4, ≥ 2)** :
- download/plan-actions-application-p2-p8.md + rapport-application-p2p8.md (53/53)
- download/mon-ecosysteme_archive.zip (9 entrées v3.50.0) + scripts/task117-restauration-corpus.py + certification ×2 6/6

**Exclusions** (hors périmètre → clone complet) : toutes les autres sessions et thèmes de la discussion (bootstrap/Flowith/optimisation/P2-P8/Task 117 selon le cas), les décisions et livrables hors thème, la chaîne complète de certification.
### §1 — Sessions du thème

**Session 4 — Application P2-P8 (cascade KO-L004)** : plan + answer key DA-DE (E8 PASS horodatage couplé 2026-12-05T09:40:06Z) ; golden master AVANT (SHAs ×9) ; méthode B1 (12 éditeurs verrouillés, 2 ABANDONs déclenchés = preuve des verrous) ; SKILL.md condensé 46 841 → 30 610 o (7 sections ##) ; PM-INSTALL v1.10.10 (40 810 o, fast-path P1+P8, §7 compacté R4 verbatim @historique) ; SHARED v1.7.49→v1.7.50 ; garde --quiet (P3) + --marqueur (P7) ; contingences grille-token (P5) ; cascade : PM v3.50.0 généré (1 841 L), KB v3.50.0, ECO_SKILLS, ULTRA, sweep §0, propagate, PM v3.49.0 archivé @historique (SHA 51a07820…, RETRAITS_SANCTIONNES), archive rescellée round-trip 9 entrées, 10 citations vives recalibrées ; certification ×2 PASS 6/6 ; arbitre conformité 53/53 ×2 ; rapport PASS 5/5 verified ; 7 FAILs fermés §1.18.

**Sessions 6-7 — Perte S3 + RÉAPPLICATION (traces 1a24a314fea8000d / 1a24a37555125d15)** : recyclage sandbox → profil skills/ réinjeté miroir pré-P2-P8 (skills/ hors .gitignore — S3) ; livrables/scripts/worklog persistés. Garde : rc=1 (AMNÉSIE gen-plan) → repli bootstrap → re-jeu rc=0 INSTALLE (0 réinstallation PM INSTALL /1). Diagnostic KO-L003 : anomalies arbitres toutes expliquées par le décalage archive↔corpus. RÉAPPLICATION canonique (précédent v3.44.0 Task 11/12) : corpus restauré byte-exact depuis l'archive scellée (scripts/task117-restauration-corpus.py — round-trip SHA ×9, extraction R4 §7 préalable) ; éditeurs B1 persistés re-exécutés (passes 1-7 → 30 610 o déterministe + 3 o PEK .md contrôle 5c) ; recalibrations verrouillées (ECO_SKILLS, 9 citations vives, RETRAITS_SANCTIONNES, contingences P5) ; P3/P7 addition pure (2 ABANDONs B1 déclenchés puis ancres adaptées) ; sweep propagate (80 skills + 289 scripts + 2 agents) ; certification ×2 PASS 6/6 identiques ; arbitre 53/53 ×2.

### §2 — Artefacts du thème

| Artefact | Rôle |
|---|---|
| download/plan-actions-application-p2-p8.md + rapport-application-p2p8.md | Plan + rapport correct-work du projet P2-P8 (PASS) |
| scripts/verifier-application-p2p8.py | Arbitre 53 contrôles B1/R2/R4/KO-L004/KO-L003/P3/P5/P7/P8 (spécification de réapplication) |
| scripts/task117-restauration-corpus.py | Restauration corpus byte-exact depuis l'archive (round-trip anti-perte) |
| scripts/task117-{recalibrations,registre-contingences,garde-p3-p7}.py | Éditeurs B1 verrouillés de la réapplication |
| scripts/golden-master-p2p8/avant-sha.txt + golden-master-p2-p8/ | Golden masters SHA (avant) |
| download/mon-ecosysteme_archive.zip | Archive scellée v3.50.0 — SOURCE de restauration |
| skills/gen-plan/SKILL.md (30 613 o) | Forme condensée réappliquée (30 610 + 3 o PEK .md) |

### §3 — Décisions, bugs, conventions du thème

- **Décisions** : bump unique v3.50.0 (DA) ; SKILL.md ≤ 30 720 (DB) ; garde intacte + --quiet/--marqueur (DC) ; PM-INSTALL ≤ 40 960 (DD) ; cascade complète (DE). Session 6 : réapplication depuis sources persistées, jamais réinventée.
- **Bugs corrigés** : 7 FAILs session 4 (4× E8 plan, 2× rescellement, 1× PEK .md) ; perte S3 (réapplication) ; AMNÉSIE garde (repli bootstrap) ; 2 ABANDONs B1 (ancres adaptées) ; 75 en-têtes §0 + 4 vives + PEK (sweep + fixes).
- **Conventions** : archive scellée = source de restauration (round-trip anti-perte) ; RETRAITS_SANCTIONNES pour tout retrait de PM ; garde jamais réinstallation ; KO-L009 publication = propriétaire.
- **Drifts** : ENRICHISSEMENT v3.50.0 ; MODIFICATION corpus (PM v3.49.0 retiré R4) ; CORRECTION plan Task 117 (état disque ≠ supposé) ; RECALIBRAGE cibles 30 Kio/40 960 o.

### §4 — Reprise POUR CE THÈME

État courant : v3.50.0 réappliqué et certifié ×2 (6/6). Prochaines étapes exécutables : garde É1-INSTALL rc=0 ; arbitre 53/53 ; si un nouveau recyclage S3 survient → re-jouer scripts/task117-restauration-corpus.py puis éditeurs B1 puis certification ×2 (chaîne §4 du clone complet). Publication dépôt = décision propriétaire (KO-L009).

## §5 — AUTO-CLONAGE (thématique)

Ce clone thématique grandit par ses propres sessions (clone-chat (<theme>) à chaque clôture
du thème). La reprise GLOBALE de la discussion exige le clone complet
`download/mon-ecosysteme-task117-clone-2026-12-06.md` ou `clone-chat (ALL)` — ce clone se suffit AU PÉRIMÈTRE du thème (check 9).
