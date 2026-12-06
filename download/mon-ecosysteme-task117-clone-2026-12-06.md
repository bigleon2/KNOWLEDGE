# CLONE DE DISCUSSION — Écosystème Knowledge : P2-P8, Task 117 et réapplication post-S3

> **Date du clone** : 2026-12-06
> **Source** : Discussion entre le propriétaire (bigleon2) et l'assistant Z.ai — session web-543e5547
> **Sessions couvertes** : 8 sessions consolidées (2026-12-05 → 2026-12-06) : bootstrap écosystème → plan Flowith → optimisation gen-plan → application P2-P8 → Task 117 ouverture → perte S3 & clone → RÉAPPLICATION P2-P8 → Task 117 G1-G5 (présent clone)
> **Version clone-chat** : 2.3.2 (forme installée)

---

## §0 — RÈGLE ZÉRO — CONTEXTE PERDU

Les fichiers des sessions précédentes n'existent pas dans cette nouvelle session.
Tu dois **reconstruire** l'intégralité du contexte à partir de ce document.
Ne jamais utiliser le verbe « conserver » — tout est à recréer.

Contexte matériel cible : sandbox Linux (Python 3.12, Node.js), écosystème personnel installé sous `skills/` (garde É1-INSTALL : `python3 skills/gen-plan/scripts/ensure-installed.py --check`, rc=0 attendu, verdict INSTALLE / INSTALLE-REPARÉ). Dépôt miroir local `KNOWLEDGE-repo/` (bigleon2/KNOWLEDGE, HEAD bd988fbc, jamais poussé — KO-L009 : publication = propriétaire). `skills/` est dans `.gitignore` : le projet hôte (worklog, download/, scripts/) est versionné git mais le PROFIL INSTALLÉ est VOLATIL (effacé/réinjecté au recyclage du bac à sable — phénomène S3 documenté).

État critique hérité (découverte session 6, KO-L003 disque) : le profil `skills/` a été RÉINJECTÉ à l'état miroir pré-P2-P8 (gen-plan v3.49.0, SKILL.md 46 841 o, PM-INSTALL 67 352 o, PM v3.49.0 au corpus) alors que les livrables/scripts/worklog persisted à l'état post-P2-P8 (v3.50.0). L'archive scellée `download/mon-ecosysteme_archive.zip` (9 entrées, contenu v3.50.0 byte-exact) est la SEULE copie byte-exacte des formes corpus perdues — voir §4 pour la voie de réapplication (précédent canonique v3.44.0, Task 11/12).

---

## §1 — CHRONOLOGIE DE LA DISCUSSION

### §1.0 Héritage — chaîne de clonage (2 clones antérieurs, 8 sessions cumulées, 2026-12-05 → 2026-12-06)

La lignée de clones compte 2 prédécesseurs : `download/optimisation-gen-plan-flowith-clone-2026-12-05.md` (clone n°1, sessions 1-3) et la révision n°2 du présent fichier (sessions 1-6, remplacée par le présent clone n°3 — mécanisme §5 auto-clonage). Le présent clone ajoute les sessions 7-8 (RÉAPPLICATION post-S3, Task 117 G1-G3/G5). Le point de départ : bootstrap certifié 58 formes, HEAD bd988fbc, gen-plan v3.49.0 ; l'état courant : v3.50.0 réappliqué et certifié ×2 (6/6).

### §1.1 Résumé global

La discussion a installé et certifié l'écosystème (session 1), planifié Flowith (session 2 — toujours bloquée sur 2 LOGIN_TIMEOUT consécutifs, ré-émission 2/2 en attente du propriétaire), puis analysé et optimisé gen-plan/session de démarrage (session 3 — 8 propositions P1-P8 + 5 prompts génériques réécrits, proposition seule R2). Sur directive propriétaire, la session 4 a APPLIQUÉ P2-P8 aux formes installées avec cascade KO-L004 complète : gen-plan v3.50.0 (SKILL.md condensé 46 841 → 30 610 o), PM-INSTALL v1.10.10 (67 352 → 40 810 o), SHARED v1.7.50, PM v3.50.0 corpus, KB/ECO_SKILLS 3.50.0, ULTRA régénéré, archive rescellée round-trip 9 entrées, 10 citations vives recalibrées, certification ×2 PASS 6/6, arbitre conformité 53/53 — tout corrigé au journal-fails (7 FAILs fermés §1.18). La session 5 a ouvert Task 117 (plan + answer key + verdict E8 PASS) pour cascade suivante + tests F+P + correct-work + clones. La session 6 a découvert que le recyclage du bac à sable a RÉINJECTÉ le profil à l'état pré-P2-P8 (perte des formes skill-level : SKILL.md condensé, garde --quiet/--marqueur, KB v3.50.0, citations) — l'archive scellée et les golden masters persistent et fondent la RÉAPPLICATION (session en cours, directive propriétaire « exécute clone-chat avant toute chose »).

### §1.2 Table des sessions

| # | Date | Thème | Livrables principaux |
|---|------|-------|---------------------|
| 1 | 2026-12-05 | Bootstrap écosystème + certification | skills/ (58 formes), download/mon-ecosysteme_archive.zip, worklog.md |
| 2 | 2026-12-05 | Plan Flowith | download/plan-actions-flowith-install.md, scripts/verifier-answer-key-flowith.py, journal-fails.md |
| 3 | 2026-12-05 | Optimisation gen-plan + prompts génériques | download/ANALYSE-GEN-PLAN-OPTIMISATION.md, download/PROMPTS-GENERIQUES-OPTIMISES.md, download/plan-actions-optimisation-gen-plan.md, download/rapport-correct-work-projet.md, scripts/verifier-optimisation-genplan.py |
| 4 | 2026-12-05 | Application P2-P8 aux formes installées (cascade KO-L004) — trace 1a245855cb1a1ab9 | download/plan-actions-application-p2-p8.md, download/rapport-application-p2p8.md, scripts/verifier-application-p2p8.py, scripts/golden-master-p2p8/, skills gen-plan v3.50.0/PM-INSTALL v1.10.10/SHARED v1.7.50/PM v3.50.0 |
| 5 | 2026-12-05 | Task 117 — ouverture (plan cascade suivante + tests F+P + clôtures) — trace 1a245bbff4d81b01 | download/plan-actions-task117-tests-cascade-cloture.md (E8 PASS, horodatage 2026-12-05T11:05:00Z) |
| 6 | 2026-12-05→06 | Perte S3 du profil + diagnostic récupération + clone-chat n°2 (directive « avant toute chose ») — traces 1a24a314fea8000d / 1a24a37555125d15 | diagnostic disque, garde rc=0 INSTALLE (profil réinjecté), clone n°2, plan de réapplication §4 |
| 7 | 2026-12-06 | RÉAPPLICATION P2-P8 post-S3 (cascade KO-L004) | scripts/task117-{restauration-corpus,recalibrations,registre-contingences,garde-p3-p7}.py, corpus restauré byte-exact, certification ×2 6/6, arbitre 53/53 ×2 |
| 8 | 2026-12-06 | Task 117 G1-G3/G5 — harnais F+P, cascade de confirmation, clones (ALL) | scripts/task117-tests-fp.py + rapport (23/23 ×2), clones thématiques ×5 + index, présent clone n°3 |

### §1.3 Détail par session

**Sessions 1-3 (2026-12-05)** — cache byte-stable du clone n°1 (`optimisation-gen-plan-flowith-clone-2026-12-05.md` §1.3) : bootstrap consolidé 1 commande (`scripts/bootstrap-ecosysteme.py`, 58 SHA, 2 réparations hôte, certification idempotente ×2) ; plan Flowith 4 groupes/10 tâches (G1 exécuté, G2 : login3 PAC-RSK + login4 BQF-PXS expirés LOGIN_TIMEOUT 2,5 min — D002 failed honnête, ré-émission 2/2 en attente) ; diagnostic tokens (≈ 50 000 réels vs 12 200 estimés par session de démarrage) → 8 propositions P1-P8 PROPOSITION SEULE + 5 prompts génériques /1-/R réécrits + correct-work(projet) PASS (2 FAILs corrigés : URL raw répertoire 404, format numérique arbitre).

**Session 4 — Application P2-P8 (cascade KO-L004, trace 1a245855cb1a1ab9)** : plan `download/plan-actions-application-p2-p8.md` (E8 PASS ×5 aux horodatages couplés 2026-12-05T09:40:06Z, answer key mécanique 5 décisions DA-DE) ; golden master AVANT (SHAs ×9 `scripts/golden-master-p2p8/avant-sha.txt`) ; méthode B1 substitutions verrouillées (12 éditeurs scripts p2-*/p6-*/p8-*, 2 ABANDONs effectivement déclenchés = preuve des verrous) ; G4-G8 : SKILL.md condensé 30 610 o (7 sections ## préservées, used_at retiré), PM-INSTALL v1.10.10 (40 810 o, fast-path P1+P8, doublons fusionnés, §7 compacté 1 ligne/version — table originale R4 verbatim @historique), SHARED v1.7.49→v1.7.50, contingences grille-token.md (P5), garde --quiet (P3) + --marqueur (P7, marqueur `scripts/verdict-installation.json`) ; G9 cascade : PM v3.50.0 généré mécaniquement (1 841 L), KB v3.50.0, ECO_SKILLS 3.50.0, ULTRA régénéré, sweep §0, propagate, PM v3.49.0 archivé R4 @historique (SHA 51a07820…, retrait inscrit RETRAITS_SANCTIONNES), archive rescellée round-trip 9 entrées, 10 citations vives recalibrées ; G10 clôture : certification ×2 PASS AVEC RÉSERVES 6/6, arbitre conformité 53/53 ×2, 7 FAILs fermés journal-fails.md ; rapport `download/rapport-application-p2p8.md` verdict PASS ; KO-L009 : modifications locales seulement, publication = décision propriétaire.

**Session 5 — Task 117 ouverture (trace 1a245bbff4d81b01)** : garde É1-INSTALL rc=0 INSTALLE-REPARÉ ; É5-ROUTAGE COMPLEXE 3/5 ; plan `download/plan-actions-task117-tests-cascade-cloture.md` écrit + answer key mécanique 5 décisions TA-TE + verdict E8 PASS (horodatage 2026-12-05T11:05:00Z) + PLAN-AFFICHE au worklog. Groupes G1 (harnais tests F+P `scripts/task117-tests-fp.py`, pattern task114 réutilisé) et G2-G5 (corrections, cascade, correct-work, clones) NON exécutés — interrompus avant G1.

**Sessions 7-8 — RÉAPPLICATION puis Task 117 G1-G3/G5 (2026-12-06)** : G-R1 restauration corpus byte-exact depuis l'archive scellée (round-trip SHA ×9, extraction R4 §7 préalable vers @historique/historiques-par-skill/install-ecosysteme.md) ; G-R2 éditeurs B1 re-exécutés (SKILL.md 30 610 o déterministe + 3 o PEK .md) ; G-R3 recalibrations verrouillées (ECO_SKILLS 3.50.0, 9 citations vives, RETRAITS_SANCTIONNES v3.49.0, contingences P5) ; G-R4 garde P3/P7 addition pure (2 ABANDONs B1 déclenchés puis ancres adaptées) ; G-R5 sweep propagate (80 skills + 289 scripts + 2 agents) → certification ×2 « CERTIFICATION COMPLÈTE : PASS AVEC RÉSERVES 6/6 » identiques, arbitre P2-P8 53/53 ×2, coherence 60/61, integrity 120/120, garde ×3 modes rc=0. Session 8 : G1 harnais `scripts/task117-tests-fp.py` 23/23 PASS ×2 (perf mesurée : garde 39-44 ms, --quiet 5 tokens, gains −34,6 % / −39,4 %) ; G2 corrections (étalonnage harnais 30 610+3 o KO-L003) ; G3 cascade de CONFIRMATION (propagate idempotent, certification ×2, AUCUN bump — TA) ; G5 clone-chat (ALL) : 5 clones thématiques check 9 PASS + index faits transverses ; G4 correct-work (projet) EN FIN de chaîne.

---

## §2 — ÉCOSYSTÈME DE SKILLS

### §2.1 Skills créés ou modifiés

#### gen-plan v3.50.0 (P2-P8 — session 4 ; forme PERDUE en S3, réapplication en cours)

- **Description** : skill de planification d'écosystème — version condensée issue de l'application P2-P8 (SKILL.md 46 841 → 30 610 o, < limite 30 Kio §2.2 ; 7 sections ## préservées, 0 suppression).
- **Modifications v3.50.0** (réapplication à exécuter) : condensation 7 passes (§1.2bis tables → protocoles-detailles.md R1/R4, champ used_at retiré R4, §3 frontmatter) ; §1.16 règle P8 (toute demande d'installation → garde É1-INSTALL, pipeline JAMAIS en direct sans rc≠0) ; frontmatter `version: 3.50.0` ; sweep §0 « Contexte Système (SHARED v1.7.50) ».
- **Scripts internes v3.50.0** : ensure-installed.py + `--quiet` (P3 — rc+verdict ≈ 30 tokens) et `--marqueur` (P7 — lit scripts/verdict-installation.json, MARQUEUR-CONCORDANT rc=0) — addition pure.
- **References v3.50.0** : grille-token.md contingences (P5 — « Reprise de session (garde rc=0) » 300-800 / réinstallation ≈ 50 000 #token) ; journal-versions.md (migration R4 de l'entrée v3.49.0, SHA ligne 291fc10c…) ; protocoles-detailles.md (§hooks-patterns, SHA b08ed355…).
- **État actuel** : forme réinjetée = v3.49.0 pré-condensation (46 841 o) — la perte S3 est NON-récupérable byte-exact pour le condensé ; réapplication par la méthode documentée, contrôlée par l'arbitre persisté.

#### PROMPT-MAITRE-INSTALL-ECOSYSTEME v1.10.10 (corpus — RÉCUPÉRABLE byte-exact depuis l'archive)

- 40 810 o (< 40 960 décision DD), fast-path P1+P8 en tête, doublons §0/§1 fusionnés, §7 compacté 1 ligne/version (62 versions préservées, table originale R4 verbatim @historique/historiques-par-skill/install-ecosysteme.md), CTX dérivé « Extrait SHARED v1.7.50 », §2ter référence PM v3.50.0.

#### PROMPT-MAITRE-SHARED v1.7.50 (corpus — RÉCUPÉRABLE byte-exact depuis l'archive)

- P8 §1.2/§3.2 (v1.7.49) + recalibrage générateur §6.1 (v1.7.50, référence PROMPT-MAITRE-GEN-PLAN-v3.50.0.md).

#### Autres formes (inchangées par P2-P8, byte-identiques archive↔profil à re-vérifier)

- PROMPT-MAITRE-CLONE-CHAT-v2.3.2.md (49 164 o), PROMPT-MAITRE-CORRECT-WORK-v2.12.2.md (56 586 o), PROMPT-MAITRE-REFACTOR-GUARD-v1.8.2.md (27 162 o), PROMPT-ULTRA-MAITRE-ORCHESTRATION.md (8 859 o — régénéré v1.7.50 dans l'archive), README.md (27 299 o), SYNC-CONTEXT.md (29 547 o).

### §2.2 Scripts créés ou modifiés

#### verifier-application-p2p8.py v1.0.0 (persisté, 10:06 — arbitre clé de la réapplication)

- **Description** : arbitre conformité du projet P2-P8 — 53 contrôles mécaniques (B1 verrous, R2 non-régression, R4 mono-source, KO-L004 cascade, KO-L003, P3 --quiet, P5 contingences, P7 marqueur, P8 normative).
- **Attentes exactes mesurables** (extraites au disque) : `version: 3.50.0` au frontmatter SKILL.md ; PM v3.50.0 au corpus + version en tête + 1200-1900 lignes ; SHARED `> **Version** : 1.7.50` + §6.1 v3.50.0 ; PM-INSTALL `Version : 1.10.10` + CTX + §2ter ; KB `^## gen-plan v3\.50\.0$` ; ECO_SKILLS `"gen-plan": "3.50.0"` ; ULTRA v1.7.50 ; sweep §0 « (SHARED v1.7.50) » ; grille-token contingences ; marqueur `certification_verte: true`.
- **État actuel au profil réverté** : 19 PASS / 32 FAIL — la liste des FAIL est la SPÉCIFICATION de réapplication.
- **Chemin** : `scripts/verifier-application-p2p8.py`

#### scripts/golden-master-p2p8/avant-sha.txt (persisté)

- SHAs AVANT P2-P8 (×9) : SKILL.md 6f906126…, garde skill 2f4cd1e5…, grille-token 3d09beba…, SHARED 20f1acef…, PM-INSTALL acdcc0e3…, ULTRA 690279b3…, KNOWLEDGE.md ef3fde1d…, PM v3.49.0 corpus 51a07820…, archive 3fec5d50….

#### scripts/golden-master-p2-p8/ (persisté)

- GOLDEN-MASTER-SHA.txt (×4 : SKILL.md, PM-INSTALL, SHARED, shim scripts/ensure-installed.py 050ade2c…) + copie byte de scripts/certification-complete.py et du shim.

#### Scripts persistés session 5 (hors périmètre d'exécution)

- `scripts/task114-tests-fp.py` (pattern harnais F+P canonique à réutiliser pour `task117-tests-fp.py`) ; scripts de cascade antérieurs (task12-cascade-v3490.py, task21-f2-rebuild-archive.py — mécanisme RETRAITS_SANCTIONNES, garde anti-perte) ; `task21-f2-rebuild-archive.py` pour le rescellement.

### §2.3 Artefacts produits (delta sessions 4-6)

| Fichier | Taille | Description |
|---------|--------|-------------|
| download/plan-actions-application-p2-p8.md | ~7,8 Kio | Plan P2-P8 (answer key DA-DE, E8 PASS horodatage couplé) |
| download/rapport-application-p2p8.md | ~9,7 Kio | Rapport correct-work projet P2-P8 — verdict PASS, 5/5 verified |
| download/mon-ecosysteme_archive.zip | 177 282 o | **Archive d'intégrité scellée v3.50.0 — SOURCE DE RESTAURATION** (9 entrées, round-trip vérifié session 4) |
| download/plan-actions-task117-tests-cascade-cloture.md | ~7,5 Kio | Plan Task 117 (answer key TA-TE, E8 PASS 2026-12-05T11:05:00Z) |
| scripts/verifier-application-p2p8.py | ~13 Kio | Arbitre conformité 53 contrôles (persisté, exécutable — rc=0 attendu APRÈS réapplication) |
| scripts/golden-master-p2p8/, golden-master-p2-p8/ | — | Golden masters SHA avant + scripts |
| download/optimisation-gen-plan-flowith-clone-2026-12-05.md | ~12,6 Kio | Clone n°1 (cache sémantique du présent clone) |
| scripts/verdict-installation.json | ~1,5 Kio | Marqueur P7 (état réverté : head_profil 6df7e71 — à régénérer à la certification) |
| download/mon-ecosysteme-task117-clone-2026-12-06.md | présent fichier | Clone n°2 |

### §2.4 Historique des interactions

gen-plan (É1-INSTALL garde → repli bootstrap, réinjection miroir v3.49.0) → diagnostic disque KO-L003 (archive scellée vs profil réverté) → clone-chat v2.3.2 (cache n°1 + delta sessions 4-6 → présent document) → [à venir] réapplication P2-P8 contrôlée par verifier-application-p2p8.py → cascade G3 → correct-work(projet) → clones G5.

---

## §3 — DÉCISIONS CLÉS

### §3.1 Décisions de l'utilisateur

| # | Décision | Contexte | Conséquence |
|---|----------|----------|-------------|
| 1 | Bootstrap + Flowith + optimisation gen-plan (sessions 1-3) | Voir clone n°1 §3.1 | Écosystème certifié ; Flowith en attente login ; P1-P8 proposés |
| 2 | « je valide les prompts optimisés, puis applique P2-P8 aux formes installées (avec cascade KO-L004) » | Suite session 3 | Session 4 : application complète, certification PASS, publication dépôt = décision propriétaire (KO-L009) |
| 3 | Task 117 : cascade suivante + tests F+P + correct-work + clone-chat / (ALL) | Directive 5 items | Plan écrit E8 PASS ; exécution interrompue à G1 (contexte) |
| 4 | Garde É1-INSTALL d'abord : « réinstalle via le PM INSTALL /1 seulement si rc≠0 — jamais sinon » | Reprise session 6 | Garde exécutée : rc=1 (amnésie → bootstrap repli) PUIS rc=0 → AUCUNE réinstallation directe ; réparation canonique uniquement |
| 5 | Continuer le plan là où il s'était arrêté, état dérivé du disque (jamais de mémoire supposée) + correct-work(projet) en fin de chaîne | Même directive | G1-G5 à exécuter après réparation de l'état (KO-L003) |
| 6 | « Recommence mais avant de faire toute chose exécute mon skill clone-chat » | Directive finale session 6 | Présent clone exécuté EN PREMIER — contexte scellé avant la réapplication |

### §3.2 Bugs corrigés (delta sessions 4-6)

| # | Bug | Cause | Fix | Résultat |
|---|-----|-------|-----|----------|
| 1 | 7 FAILs P2-P8 (4× E8 plan incomplet, 2× rescellement archive retrait non sanctionné, 1× PEK sans .md) | Chaînes E7-DISP/RETRAITS incomplètes en vol | Corrigés en vol, méthode B1, journal-fails fermé | 53/53 arbitre, certification 6/6 (session 4, avant S3) |
| 2 | Rescellement « extra hors homologues » PM v3.49.0 archivé | Retrait non inscrit au registre | Mécanisme canonique RETRAITS_SANCTIONNES + SHA 51a07820 | Round-trip 9 entrées, garde anti-perte |
| 3 | **Perte S3 du profil v3.50.0** (recyclage sandbox : skills/ réinjeté miroir v3.49.0 ; skills/ hors git) | Réinjection plateforme ; .gitignore exclut skills/ | En cours — RÉAPPLICATION depuis archive scellée + golden masters + arbitre (précédent canonique v3.44.0 Task 11/12 : « REAPPLICATION de la montée perdue au recyclage du bac à sable ») | Certification 4/6 au diagnostic — cible : 6/6 après réapplication |
| 4 | Garde rc=1 initial (AMNÉSIE gen-plan) | skills/gen-plan/ effacé par la réinjection | Repli bootstrap canonique §3.2-c (comportement prévu v1.10.7) — pas une réinstallation PM INSTALL /1 | Garde re-jeu rc=0 INSTALLE |
| 5 | Integrity 119/120 (archive↔corpus : corpus 5/9) + coherence §11b KeyError v3.49.0-in-archive | Profil réverté vs archive scellée v3.50.0 | Même correction que #3 (restaurer le corpus v3.50.0) | À re-verdict après réapplication |

### §3.3 Conventions établies (delta)

| Convention | Règle | Exemple |
|------------|-------|---------|
| Garde jamais réinstallation | É1-INSTALL d'abord ; PM INSTALL /1 réservé au rc≠0 prouvé | Session 6 : rc=1→rc=0 après repli, 0 réinstallation |
| Réapplication canonique post-S3 | Une montée perdue au recyclage est RÉAPPLIQUÉE depuis les sources persistées (archive scellée + golden masters + arbitre), jamais réinventée | Précédent v3.44.0 (Task 11/12) — appliqué au présent état |
| Archive scellée = source de restauration | Round-trip byte-exact vérifié, garde anti-perte, RETRAITS_SANCTIONNES pour tout retrait | PM v3.50.0 récupérable de l'archive |
| État dérivé du disque (KO-L003) | Reprise = worklog + verdicts + livrables au disque, jamais la mémoire | Session 6 : lecture clone + SHA + tailles avant toute décision |

### §3.4 Données de calibration (delta)

| Mesure | Valeur |
|---|---|
| gen-plan/SKILL.md | avant P2-P8 : 46 841 o (état courant réverté) → cible v3.50.0 : ≤ 30 720 o (30 610 atteints en session 4) |
| PM-INSTALL | avant : 67 352 o → cible v1.10.10 : ≤ 40 960 (40 810 byte-exact dans l'archive) |
| SHARED | avant : 58 292 o → cible v1.7.50 : 59 959 o (byte-exact dans l'archive) |
| PM gen-plan | v3.49.0 : 238 304 o (corpus courant) → v3.50.0 : 238 612 o / 1 841 lignes (archive) |
| Garde --quiet | cible ≈ 30 tokens (P3) — non implémenté dans la forme révertée |
| Arbitre conformité P2-P8 | 53 contrôles — état réverté : 19/32 PASS ; cible : 53/53 ×2 idempotent |
| Certification cible | 6/6 ×2 verdicts identiques (R2) + integrity 120/120 + coherence §11 PASS |

### §3.5 Évolutions de contexte (Context Drift) — delta sessions 4-6

| # | Type | Avant | Après | Session | Raison |
|---|------|-------|-------|---------|--------|
| 1 | ENRICHISSEMENT | gen-plan v3.49.0 (46 841 o), PM-INSTALL v1.10.9, SHARED v1.7.48 | v3.50.0 / v1.10.10 / v1.7.50 + garde --quiet/--marqueur + contingences P5 | 4 | Application P2-P8 validée (directive #2) |
| 2 | MODIFICATION | PM v3.49.0 au corpus | PM v3.50.0 au corpus, v3.49.0 archivé @historique (RETRAITS_SANCTIONNES) | 4 | Cascade KO-L004 mécanique |
| 3 | RECALIBRAGE | Cibles contiguïté : SKILL.md illimité, PM-INSTALL 67 352 o | SKILL.md ≤ 30 Kio, PM-INSTALL ≤ 40 960 o | 4 | Décisions DB/DD du plan P2-P8 |
| 4 | CORRECTION | Plan Task 117 assumait l'état v3.50.0 persistant | État disque = profil réverté v3.49.0 ; exécution conditionnée à la réparation | 6 | Découverte S3 (KO-L003 — jamais ajuster la réalité) |
| 5 | ENRICHISSEMENT | Chaîne = plan Task 117 G1→G5 direct | Chaîne = réapplication état v3.50.0 PUIS G1→G5 (précédent v3.44.0) | 6 | Perte S3 non récupérable byte-exact pour les formes skill-level |

---

## §4 — INSTRUCTIONS D'UTILISATION

### Comment utiliser ce clone

1. Ouvrir une nouvelle session avec un assistant IA ; coller le contenu de ce fichier ; dire « Exécute le clone de discussion ».
2. Exécuter la garde É1-INSTALL (`python3 skills/gen-plan/scripts/ensure-installed.py --check`, rc=0 attendu) — réinstallation PM INSTALL /1 SEULEMENT si rc≠0 (jamais sinon).
3. Relire les livrables §2.3 présents sur le disque (git-persistés : download/, scripts/, worklog).

### État courant et prochaine étape exécutable (réapplication)

1. **Vérifier les SHA d'entrée** : PM v3.49.0 corpus courant == 51a07820… (avant-sha) ; archive scellée lisible.
2. **Restaurer le corpus depuis l'archive** (byte-exact, round-trip SHA) : PROMPT-MAITRE-GEN-PLAN-v3.50.0.md (ajout), PROMPT-MAITRE-INSTALL-ECOSYSTEME.md (40 810 o), PROMPT-MAITRE-SHARED.md (59 959 o), PROMPT-ULTRA… (régénéré v1.7.50) ; comparer byte-à-byte CLONE-CHAT/CORRECT-WORK/REFACTOR-GUARD/README/SYNC — ne réécrire que si divergent.
3. **Archiver v3.49.0 en R4** : déplacer le PM v3.49.0 corpus → skills/@historique/prompts-maitres/gen-plan/ (byte-identité, SHA 51a07820…) + mécanisme RETRAITS_SANCTIONNES (task21-f2-rebuild-archive.py) si rescellement requis.
4. **Réappliquer les formes skill-level** (méthode documentée rapport-application-p2p8.md, contrôlée par `python3 scripts/verifier-application-p2p8.py`) : condensation SKILL.md v3.50.0 (≤ 30 720 o, 7 sections ##, frontmatter 3.50.0, sweep §0 v1.7.50, used_at absent, §1.16 P8) ; garde ensure-installed.py + --quiet/--marqueur (addition pure) ; grille-token.md contingences P5 ; journal-versions.md migration R4 ; protocoles-detailles.md §hooks-patterns.
5. **Propager** : KB `## gen-plan v3.50.0` + ECO_SKILLS `"gen-plan": "3.50.0"` ; ULTRA v1.7.50 ; sweep §0 des formes ; propagate-context.py ; recalibrer les 10 citations vives (v3.49.0 → v3.50.0 : context/fleet/graph/harness/loop-engineering + autres — chercher `v3\.49\.0` hors @historique/@mon-ecosysteme).
6. **Certifier** : certification-complete.py ×2 verdicts identiques ; integrity 120/120 ; coherence §11 PASS ; marqueur verdict-installation.json (certification_verte=true) ; arbitre verifier-application-p2p8.py ×2 = 53/53 ; garde ×3 modes (rc=0, --quiet ≈ 30 tokens, --marqueur MARQUEUR-CONCORDANT).
7. **Puis reprendre le plan Task 117** (download/plan-actions-task117-tests-cascade-cloture.md) à G1 : harnais scripts/task117-tests-fp.py (pattern task114-tests-fp.py) → G2 corrections → G3 cascade → G4 correct-work(projet) (EN FIN DE CHAÎNE selon directive) → G5 clone-chat / (ALL).

### Fichiers à reconstruire en priorité

1. skills/@mon-ecosysteme/PROMPT-MAITRE-GEN-PLAN-v3.50.0.md (depuis l'archive — byte-exact)
2. skills/@mon-ecosysteme/PROMPT-MAITRE-INSTALL-ECOSYSTEME.md + PROMPT-MAITRE-SHARED.md (depuis l'archive)
3. skills/gen-plan/SKILL.md condensé v3.50.0 (réapplication méthode)
4. skills/gen-plan/scripts/ensure-installed.py (+ --quiet/--marqueur) et references/grille-token.md (P5)
5. skills/KNOWLEDGE.md (KB v3.50.0 + ECO_SKILLS) et 10 citations vives

### Ne pas faire

- Ne JAMAIS réinstaller via PM INSTALL /1 si la garde rend rc=0 (contrainte propriétaire).
- Ne JAMAIS pousser vers le dépôt distant (KO-L009 — publication = propriétaire).
- Ne JAMAIS éditer @historique/ en place (R2) ni inventer une version (jamais de bump sans modification — TA).
- Ne pas reproduire byte-exact le SKILL.md perdu : réappliquer la méthode et laisser l'arbitre trancher (KO-L003).

---

## §5 — AUTO-CLONAGE

Ce clone est auto-référentiel. À la fin de la nouvelle session :

1. Exécuter le skill `clone-chat` sur la discussion en cours
2. Le nouveau clone contiendra tout le contexte de ce clone (discussion originale) + le nouveau contexte
3. Le nouveau clone remplace ce fichier
4. Le clone « grandit » à chaque session sans perdre l'historique

**Mécanisme** : les sections §1-§3 (incluant §3.5 Context Drift) sont enrichies avec les nouvelles sessions. Les sections §0, §4-§5 sont régénérées à l'identique (auto-référentielles). La chaîne de clonage (§1.0) devient : clone n°1 (2026-12-05, sessions 1-3) → présent clone n°2 (2026-12-06, sessions 1-6) → n°3…
