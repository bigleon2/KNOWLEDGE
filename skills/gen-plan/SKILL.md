---
name: gen-plan
version: 3.51.0
category: ecosystem
language: fr
tags:
  - planning
  - task-management
  - token-estimation
  - auto-calibration
  - ecosystem
description: >
  Skill de planification de tâches pour assistant IA — 4 modes (M1-M4), 15 étapes (E1-E15),
  classification Type 1-4, tagging #token, Python uniquement (N3), progressive disclosure R1,
  glossaire alias-eco inline $FACON/$FACON2 (§A), déclencheurs verbatim
  « intègre dans le plan d'actions » (E13) et « met à jour » (re-génération), mode step
  SANS AUCUNE validation du propriétaire (seul step-ok en demande), correct-work(CIBLE)
  par étape terminée (v3.44.0), règle FAIL-CLOSE §1.18 (v3.48.0), garde É1-INSTALL à
  TOUTE invocation (v3.49.0 — fermeture MINIMALE, INSTALLE-POUR-PLAN), É1-PROMPT-GATEWAY
  by-pass « déjà-normalisé » (v3.50.0), É5-ROUTAGE + porte agents COMPLEXE >= 2/5 (§1.17),
  É5-DISCIPLINES (v3.49.0), P2-P8 (v3.50.0) — lignage : references/journal-versions.md.
  Skill de planification de tâches pour assistant IA — 4 modes (M1-M4), 15 étapes (E1-E15),
  classification Type 1-4, tagging #token, scripts Python uniquement (N3),
  progressive disclosure R1 (résumés inline, intégral en references/), glossaire alias-eco
  inline $FACON/$FACON2 (§A), déclencheurs verbatim « intègre dans le plan d'actions » (E13)
  et « met à jour » (re-génération), mode step SANS AUCUNE validation du propriétaire
  (seul step-ok en demande), correct-work(CIBLE) par étape terminée (v3.44.0),
  règle FAIL-CLOSE §1.18 (v3.48.0), garde É1-INSTALL à TOUTE invocation (v3.49.0 —
  réinstallation INDISPENSABLES ADAPTÉS au plan, fermeture MINIMALE, INSTALLE-POUR-PLAN),
  É1-PROMPT-GATEWAY by-pass « déjà-normalisé » (v3.50.0), É5-ROUTAGE + porte agents
  COMPLEXE >= 2/5 (§1.17), É5-DISCIPLINES (v3.49.0), P2-P8 économie tokens (v3.50.0) —
  lignage : references/journal-versions.md.
  Skill de planification de tâches pour assistant IA — 4 modes (M1-M4), 15 étapes (E1-E15),
  classification Type 1-4, tagging #token, scripts Python uniquement (N3),
  progressive disclosure R1 (résumés inline, intégraux en references/ à la demande),
  glossaire alias-eco inline $FACON/$FACON2 (§A — auto-contenu),
  déclencheurs verbatim « intègre dans le plan d'actions » (E13) et « met à jour » (re-génération $FACON2),
  mode step SANS AUCUNE validation du propriétaire (seul step-ok en demande, v3.45.0),
  chaîne correct-work(CIBLE) par étape terminée (v3.44.0) + règle FAIL-CLOSE §1.18 (v3.48.0),
  garde É1-INSTALL à TOUTE invocation (v3.49.0 — réinstallation INDISPENSABLES ADAPTÉS au plan via
  le PM INSTALL, fermeture MINIMALE, INSTALLE-POUR-PLAN + point d'entrée AMORÇABLE + SEEDS-FIRST),
  É1-PROMPT-GATEWAY avec by-pass « déjà-normalisé » (v3.50.0), routage É5-ROUTAGE (v3.47.0)
  + porte agents COMPLEXE >= 2/5 (§1.17), hook É5-DISCIPLINES (v3.49.0),
  P2-P8 économie tokens (v3.50.0 : --quiet, contingences grille, PM-INSTALL < 40 Kio,
  marqueur certification, installation-via-garde normative) ; garde d'entrée mode step (v3.51.0 — sans plan courant : E1-E8 + affichage E7-DISP intégral AVANT tout enchaînement ; variante « gen-plan (step) » espace reconnue) — détails de lignage :
  references/journal-versions.md.
dependencies:
  - skill: correct-work
    version: ">=2.4.0"
  - skill: clone-chat
    version: ">=2.0.0"
    optional: true
  - skill: skills-inventory
    version: ">=1.0.0"
  - skill: knowledge-observer
    version: ">=1.0.0"
  - skill: resource-monitor
    version: ">=1.0.0"
  - skill: agent-prompt-engineering
    version: ">=1.2.0"
  - skill: orchestration-disciplines
    version: ">=1.0.0"
read_when:
  - Déclencher quand la demande concerne : skill de planification de tâches pour assistant IA
  - Déclencher si la demande mentionne : plan d'actions, planification, adaptation, answer, intègre dans le plan d'actions, met à jour (le plan d'actions), gen-plan(step), gen-plan (step) (variante espace — v3.51.0), gen-plan(step-ok), orchestre
  - Ne pas déclencher hors de ce périmètre (convention protocole, Task 28).
---

## §A — DÉCLENCHEURS (v3.28.0 — intégration du §A du PM GEN-PLAN, tâche 1 directive 10 tâches)

> **Glossaire alias-eco inline (v3.37.0 — directive propriétaire 2026-11-07 : lecture auto-contenue)** : **`$FACON` = « de façon cohérente, optimisée et fonctionnelle »** (adverbe modal : la manière d'exécuter) · **`$FACON2` = « (cohérent, optimisé et fonctionnel) »** (qualificatif : la propriété du livrable). Source : registre `@historique/@Alias/aliases.json` — le glossaire fait foi pour la lecture du skill, le registre pour l'expansion des messages ; recalibrage KO-L004 à chaque montée de version.

- `gen-plan:` suivi d'une description de tâche
- `gen-plan:correct-work(projet)` — vérification et correction d'un projet complet
- `gen-plan:correct-work(<cible>)` — vérification/correction d'un élément spécifique
- `plan d'actions` — demande explicite de planification
- « intègre dans le plan d'actions » — intégration d'une nouvelle demande dans le plan courant (E13, règle d'or n°3 — extension, jamais réécriture destructrice R2 ; déclencheur verbatim v3.17.2, directive propriétaire)
- « met à jour (le plan d'actions) » — re-génération $FACON d'un NOUVEAU plan d'actions $FACON2 : consolidation de l'état vérifiable du plan courant (groupes terminés reportés avec preuves — statuts dérivés du disque : worklog, verdicts d'arbitres, livrables ; règle d'or n°5 — KO-L003) + restes-à-faire re-planifiés + nouvelles demandes (E13 intégrées à la consolidation) + re-estimation #token + answer key re-numérotée ; le NOUVEAU plan (fichier horodaté dans `download/`) devient la référence d'exécution, l'ancien est conservé (R2) ; chaîne E7-DISP complète (answer key, E8 horodatages couplés, R5, PLAN-AFFICHE) — VOIE DISTINCTE de « intègre dans le plan d'actions » (extension E13 du plan courant EN PLACE) (règle d'or n°3 — déclencheur verbatim v3.37.0, directive propriétaire 2026-11-07)
- `gen-plan(step) : <instructions>` (variante espace « gen-plan (step) » reconnue — v3.51.0) — **garde d'entrée (v3.51.0) : sans plan courant valide ⇒ E1-E8 complet D'ABORD — plan E7 écrit `download/` + E7-DISP intégral AFFICHÉ (bloc récapitulatif au chat + fenêtre native + PLAN-AFFICHE au worklog + verdict E8) AVANT l'ouverture du premier groupe ; AUCUN groupe ne s'exécute tant que le plan n'a pas été affiché dans la session courante** ; puis enchaînement autonome des groupes séquentiels du plan d'actions, correct-work(groupe) après chaque groupe (max 2 rounds de correction), correct-work(projet) en fin de chaîne (v3.22.0) ; à l'ouverture de chaque groupe : vue d'évolution PLAN-AFFICHE (E7-DISP v3.36.0 — tous modes) ; **JAMAIS de validation du propriétaire pour passer aux étapes/groupes suivants (v3.45.0 — aucune porte, aucune pause : l'exécution enchaîne intégralement jusqu'à la clôture de la chaîne, seuls les verdicts mécaniques correct-work(groupe)/(projet) jalonnent la progression ; les portes de validation sont l'EXCLUSIVITÉ du mode step-ok)**
- `gen-plan(step-ok) : <instructions>` — identique au mode step avec demande de confirmation du propriétaire avant chaque groupe — **SEUL mode à portes de validation (v3.45.0 : les modes step et NULL n'en demandent JAMAIS — hors step-ok, aucune validation n'est requise pour passer aux étapes suivantes)** (nom canonique v3.22.1) ; alias `step-confirm` (v3.22.0) et `step-confim` normalisés en `step-ok` (R4) ; **clause mode NULL** — toute invocation sans `<mode>` explicite (`gen-plan : <instructions>`, ex. « gen-plan : continue ») conserve le comportement antérieur à l'introduction des modes step/step-ok (v3.21.0) : intégration E13 ou exécution classique, sans portes de confirmation (directive propriétaire 2026-10-11) ; **chaîne de vérification par étape terminée (v3.44.0)** : chaque étape du plan d'actions terminée est vérifiée par `correct-work(livrables de l'étape, mode=CIBLE)` AVANT l'étape suivante — le statut `verified` de l'answer key est subordonné au verdict CIBLE (KO-L003) ; tout autre mode → clarification demandée, jamais d'invention de mode (R2)
- `orchestre` — orchestration multi-agents
- Toute demande impliquant plusieurs étapes séquentielles avec des livrables
- `gen-plan:generate(<description>)` — génération d'un plan auto-exécutable

## §0 — Contexte Système (SHARED v1.7.51)

> Écosystème Knowledge : {{SKILLS_ROOT}}=skills/ | {{KB_PATH}}=skills/KNOWLEDGE.md | {{KB_ENABLED}}=true | {{PROFILE_DEFAULT}}=NORMAL
> Conventions : kebab-case (dossiers/fichiers) | semver (versions) | #token (tags) | {{VARIABLE}} (variables) | @mon-ecosysteme/ (PMs) | @historique/ (archive documentaire des versions — R4 git mv byte-identité, R2 jamais éditer, jamais source d'installation KO-L003)
> Règle Zéro : skills auto-contenus, versionnés semver, registre KB source de vérité, dépendances YAML, cross-references bidirectionnelles.
> Langue : FRANÇAIS exclusif pour tous les échanges avec le propriétaire (règle d'or n°6 gen-plan — directive 2026-10-31, renforcée 2026-11-06) : dès le PREMIER mot de toute session ou reprise, la langue d'un message, d'un résumé de continuation ou d'un canal ne dérive JAMAIS la réponse ; toute dérive est corrigée immédiatement.
> Règles d'or & lecture SHARED à l'exécution (directive propriétaire 2026-11-06 — SHARED §9) : tout skill/agent/script exécuté lit le §0, ses sections dédiées du PM SHARED (§3/§4/§7) et les règles d'or de l'écosystème (résumé §9 — canonique gen-plan §1.5).
> Référence canonique skill/agent (directive propriétaire 2026-11-07 — SHARED §0/§1.2) : toute référence à « mon skill X »/« mon agent X » désigne la forme installée à la racine `skills/X/SKILL.md`, JAMAIS le prompt maître du corpus `@mon-ecosysteme/` (ex-nommé `@PM-SKILLS/`) — les PMs sont des spécifications générées mécaniquement (KO-L004), les skills installés sont les formes exécutables.

**RAPPEL PERMANENT — LANGUE DU DIALOGUE (règle d'or n°6 durcie, v3.47.0 — directive propriétaire trace 1a2025ce4a6ed095, rappel à CHAQUE exécution AVANT tout autre)** : dialogue en FRANÇAIS exclusif — JAMAIS de chinois ni d'anglais, dès le PREMIER mot de tout message, TODO, fenêtre de tâches, résumé de continuation ou livrable ; toute dérive est CORRIGÉE IMMÉDIATEMENT dans le même message et journalisée au worklog ; artefacts techniques verbatim exceptés (code, CLI, identifiants d'API).

## §1 — Spécification fonctionnelle

### §1.1 Les 4 modes

**M1 Planification** (analyse, classification, estimation, création du plan) · **M2 Exécution** (passage à l'action selon le plan) · **M3 Surveillance** (monitoring temps réel, détection d'écarts) · **M4 Adaptation** (ajustement du plan en cas de dérive).

### §1.2 Les 15 étapes (E1-E15)

**M1 Planification** : E1 analyse de la demande · E2 inventaire des ressources · E3 classification Type 1-4 · E4 estimation #token · E5 sélection des skills · E6 profilage ressource · E7 création du plan · E8 validation du plan. **M2 Exécution** : E9 lancement · E14 finalisation. **M2/M3** : E10 suivi d'étape. **M3 Surveillance** : E11 checkpoint · E12 détection d'écart. **M4 Adaptation** : E13 ajustement. **M1/M4** : E15 bilan et auto-calibration.

> Détail complet de chaque étape : `references/etapes-detaillees.md`

### §1.2bis Hooks patterns avancés (v3.13.0, phase N20 — table intégrale déplacée R1 v3.50.0 : `references/protocoles-detailles.md` §hooks-patterns)

<!-- PATTERN:GEN-PLAN-HOOKS-PATTERNS-v1.0.0 -->

**9 hooks normatifs** — intégral (mécanique + arbitres) : `references/protocoles-detailles.md` §hooks-patterns (Answer key E1 · answer-key-checker E7/E8 · E7-DISP · Graph Diamond E9-E14 · Sondage borné · Observer E15 · E5-POIDS · R2-CACHE · É5-DISCIPLINES v3.49.0).

**Hook E1-RES** : 4 vérifications AVANT analyse — intégral : `references/protocoles-detailles.md` (E1-RES).
**Hook E7-DISP** : affichage obligatoire, 6 points, garde bloquante (fenêtre native v3.39.0) — intégral : `references/protocoles-detailles.md` (point 6).

<!-- FIN-PATTERN:GEN-PLAN-HOOKS-PATTERNS-v1.0.0 -->

<!-- RÉSUMÉ v3.50.0 — table intégrale déplacée R1/R4 byte-identité : references/protocoles-detailles.md (§hooks-patterns) -->

### §1.3 Normes

**N1** tagging #token (grille auto-calibrée après exécutions) · **N2** snippets réutilisables tagués et versionnés · **N3** Python uniquement (aucun bash/sh/powershell).

### §1.4 Philosophie clés

1. **Read before planning** — toujours lire le projet avant de planifier.
2. **Performance-driven sélection** — le choix skill/agent est dicté par le gain de performance.
3. **Skills can launch specialized agents** — modèle à deux couches : Skill → Agent Spécialisé.
4. **Parallélisation par défaut sur preuve d'indépendance** (v3.24.0/v3.32.0 + émission v3.40.0 + sondage borné v3.41.0) — Graph Diamond (E9-E14), série = exception tracée ; dégradation 429 : `references/protocoles-detailles.md` (#4).
5. **Visible progress** — l'utilisateur sait toujours où on en est.
6. **CoT + Chaining avec auto-correction** — raisonnement structuré avant chaque action.
7. **Lecture bloc par bloc** — fichiers > 500 lignes : blocs successifs + synthèses (`references/profils-ressource.md`).
8. **Downgrade irréversible** — le profil ressource ne remonte jamais automatiquement.

### §1.5 Règles d'or (résumé opérationnel — intégral : `references/regles-or.md` ; miroir SHARED §9)

| N° | Règle | Portée |
|----|-------|--------|
| 1 | **Adaptation autonome** | Blocage = adaptation journalisée, jamais d'arrêt implicite ; pause explicite si inatteignable. |
| 2 | **Régénération post-installation** | Écosystème installé → plan re-généré via le gen-plan installé (R2). |
| 3 | **Mise à jour à chaque demande** | E13 (extension, jamais réécriture) ; « intègre dans le plan d'actions » = extension en place ; « met à jour » = NOUVEAU plan consolidé $FACON2. |
| — | **Modes** | `step` : chaîne par groupes SANS AUCUNE validation pour passer aux étapes suivantes (v3.45.0) ; `step-ok` : SEUL mode à confirmation ; NULL : comportement antérieur + correct-work(CIBLE) par étape terminée (v3.44.0) ; autre mode → clarification (R2). |
| 4 | **Dépôt par clone** | Clone git local, jamais de lecture distante ; jeton éphémère jamais persisté ; publication = validation propriétaire. |
| 5 | **État vérifiable** | Chiffres et statuts du disque, jamais pré-écrits (KO-L003) ; dépôt = source R4. |
| 6 | **Langue française** | Tout texte de l'agent en français dès le premier mot ; dérive → correction + worklog + durcissement. |
| 7 | **Mémoire complète** | Oubli de coupure → relire clones/sauvegardes avant (re-)génération. |
| 8 | **Formes installées** | PM INSTALL installe `skills/<skill>/` uniquement ; prompts maîtres jamais installés. |
| 9 | **Vérification d'installation** | Garde mécanique à toute invocation ; rétablissement auto puis re-génération du plan. |
| KO | **KO-L005** | gen-plan modifiée et validée → re-génération du plan (arbitres → montée → L004 → E8). |
| KO | **KO-L009** | Secret exposé : jamais utiliser ; révocation immédiate ; push = propriétaire, jamais l'agent. |
### §1.6 Disciplines d'ingénierie de prompts (résumé — tables intégrales : `references/disciplines-mobilisation.md`)

- **Socle** (détail SHARED §7) : context (SHARED d'abord, lecture bloc par bloc) · loop (E10-E13 + auto-calibration E15) · graph (KB = graphe bidirectionnel versionné) · harness (profils + signaux, hooks E8/par phase, worklog) · prompt-engineering (méthode-mère gen-plan, PEK v4.1) · refactoring engineering n°55 (comportement observable préservé ; refactor-guard) · refactoring test (outil n°55, anti-auto-certification) · agent engineering n°56 (tâches d'agents).
- **Mobilisation** : tables intégrales `references/disciplines-mobilisation.md` ; socle commun à tout déclencheur §A ; hook continu E9-E14 : G-RES aux checkpoints E11 (PRESSION → ECO, CRITIQUE → série/PAUSE) ; **Orchestration (v3.49.0)** : décision + protocole d'évolution (E13 règle d'or n°3 + re-injection MÉCANIQUE des résultats vérifiés aux checkpoints E11/frontières — scan disque KO-L003) portées par `orchestration-disciplines` — tables = source unique R4.
### §1.7 Pipeline d'optimisation écosystème Z0-Z6 (PM v3.11.0 §1.10)

**Z0** Inventaire (règle zéro SHARED §0) · **Z1** Normalisation (frontmatters complets SHARED §1.3) · **Z2** Optimisation par fichier (règles d'or, disciplines §1.6, dépendances, cohérence) · **Z3** Optimisation scripts Python (N3 ; arbitres) · **Z4** Vérifications croisées (SHARED §3.2 ; hooks correct-work) · **Z5** Journalisation (worklog SHARED §1.4) · **Z6** Idempotence (R1-R6 §1.8).

### §1.8 Règles d'idempotence R1-R6 (PM v3.11.0 §1.11)

R1 vérifier présence avant insertion · R2 ne jamais rétrograder · R3 fusionner les frontmatters ·
R4 ne jamais dupliquer · R5 journaliser · R6 auto-adaptation sans duplication.

### §1.14 Leçons knowledge-observer — économie API et arbitres (résumé — intégral : `references/regles-or.md`)

- **KO-L001 — Économie API (429)** : une seule sonde par message utilisateur, travail local 100 % entre les sondes, suites armées à QUOTA_OK (`--skip-done`) ; pas d'attente en-tour.
- **KO-L003 — Arbitres à invariants dynamisés** : invariants dérivés de l'état courant, jamais figés ; divergence → dynamiser l'arbitre + re-verdict honnête, jamais ajuster la réalité.

### §1.14bis Leçons knowledge-observer — adaptation autonome aux erreurs runtime (résumé — intégral : `references/regles-or.md`)

- **KO-L011 — Assainissement SSE avant JSON.parse** (v3.43.0) : `SyntaxError` + `data:` (trame SSE soumise à JSON.parse) → jamais de re-jeu à l'identique (erreur déterministe) ; assainir AVANT parse — `scripts/adaptation-json-sse.py` (strip préfixes `data:`/`event:`/`id:`/`retry:`, filtre `[DONE]`, parse par payload, rc 0/2) ; échec persistant → voie non-streaming (max 2 rounds — SHARED §4.4) ; journalisée worklog.

### §1.15 Leçons knowledge-observer — recalibrage croisé (résumé — intégral : `references/regles-or.md`)

- **KO-L004 — Recalibrage croisé + génération PM** : toute montée de version → AVANT certification : recalibrage des outils dépendants (arbitres, pre-checks, skills-meta, run-order, SYNC_MAP, miroir, archive) + génération mécanique du PM (`scripts/generer-pm-skill.py`, substitutions verrouillées, R2).
- **KO-L007 — Matérialisation d'abord** : `git sparse-checkout list` + test d'existence AVANT toute écriture et tout verdict naïf ; « non matérialisé » ≠ « échec ».

> Saut §1.8 → §1.14 intentionnel (Task 21 A7).
### §1.16 Routage de découverte des skills + garde d'installation (résumé — intégral : `references/protocoles-detailles.md`)

- **É1-INSTALL — garde avec PRÉEMPTION** : AVANT E1 : `ensure-installed.py --check` (shim racine → repli bootstrap si `skills/gen-plan/` absent, PM-INSTALL §3.2-d). rc=0 → no-op ; rc≠0 → suspension + réinstallation INDISPENSABLES ADAPTÉS au plan (fermeture MINIMALE + skills routés É5-ROUTAGE, verdict INSTALLE-POUR-PLAN ; SEEDS-FIRST §2bis) ; **v3.49.0** : garde à TOUTE invocation ; **v3.50.0** : `--quiet` (rc + verdict ~30 tokens) et `--marqueur` (« à jour ? » en une lecture quand les SHAs concordent — raccourci, preuve = certification ×2). **P8 (v3.50.0)** : toute demande d'installation passe par la garde — le pipeline PM-INSTALL ne s'exécute JAMAIS en direct sans verdict rc≠0. Idempotente ; SKILL.md d'entrées KB manquants → AUTO-RÉPARÉS miroir (INSTALLE-REPARÉ) ; voie COMPLÈTE n°9 réservée à l'écosystème ABSENT/ENDOMMAGÉ (R4 — intégral : `references/protocoles-detailles.md`).
- **É1-PROMPT-GATEWAY — pré-traitement de la demande (v3.46.0)** : après É1-INSTALL et AVANT E1 : si le prompt n'a pas déjà été normalisé par le PROMPT-GATEWAY de agent-prompt-engineering (v1.2.0), l'agent l'invoque pour réécrire la demande ; la version normalisée alimente E1 et l'answer key. **By-pass « déjà-normalisé » (v3.50.0)** : un prompt conforme à la grammaire §A (`gen-plan (<mode>) : "{…}"`) passe direct, journalisé « déjà-normalisé » (phases C-D by-passées) ; les demandes courtes/simples passent également direct (passage journalisé).
- **É5-ROUTAGE — décision mécanique de routage (v3.47.0, Task 114)** : à E5 et E7, exécuter `routage-skills-agents.py --tache "<demande normalisée>" --format json` : lecture des frontmatters INSTALLÉS (source unique R4, zéro lag KO-L004) → recommandation (skills scorés + verdict complexité 5 critères) ; skills → E5 (croisement KB + poids-chargement) ; AGENTS seulement si COMPLEXE (>= 2/5 — porte §1.17) ; sortie download/routage-dernier.json ; idempotent, < 1 s.
- **Routage (E5)** : skills-inventory en PRIORITÉ (`generate_skills_md.py --json`/`--search`, comparaison KB) ; skill-finder-cn en FALLBACK — contrôle `audit-provenance` AVANT adoption ; bascule unidirectionnelle.
### §1.17 Décision d'agents — porte de complexité et matrice dynamique (v3.47.0, Task 114)

La délégation à un agent (contexte plein — coût élevé) est JUSTIFIÉE uniquement en cas COMPLEXE : verdict >= 2/5 critères du script de routage (multi_livrables, multi_domaines >= 3 skills, horizon_long, parallele, integration_externe). En dessous : skills directs, aucun agent (motif journalisé — portegardes_agents). **Matrice DYNAMIQUE** (objectifs .agent lus à l'exécution — R4) : verdict COMPLEXE = PORTE, score = MOTEUR, décision finale E5/E7 avec poids-chargement ; recommandation par `routage-skills-agents.py` (sous-tâches multi-phases d'un cas complexe).

### §1.18 Règle FAIL-CLOSE — correction obligatoire des FAILS à la fermeture d'étape (v3.48.0 — créée v3.41.0, directive propriétaire trace 1a1bb8a4a78f2bfd, citation verbatim archivée @historique/worklog)

- **Invariant (anti-report)** : une étape (et tout groupe qui la contient) ne peut PAS passer `[TERMINÉ]` avec au moins un FAIL ouvert — y compris NON BLOQUANT ; correction IMMÉDIATE avant fermeture de l'étape, aucun report, aucune liste « connu/non gênant ».
- **Journal obligatoire** : chaque FAIL journalisé append-only dans `journal-fails.md` (8 champs : découverte → correctif → horodatage de correction) ; entrée FERMÉE à la correction ; une étape ne se ferme que si TOUTES ses entrées sont fermées ; jamais écrasé ni élagué (R4/R5).
- **Boucle de correction** : FAIL → JOURNALISER → corriger → RE-VÉRIFIER par l'arbitre producteur (KO-L003 — jamais ajuster la réalité) → JOURNALISER la correction → fermer ; 2 échecs consécutifs → `[BLOQUÉ]` + diagnostic worklog.
- **Portée** : tous verdicts FAIL d'arbitres mécaniques et contrôles manuels équivalents ; sous-tâches incluses (FAIL remonté sous le Task ID parent).

## §2 — Spécification technique

### §2.1 Stack

Python (scripts) · Markdown (documentation) · YAML (frontmatter) ; environnement `skills/gen-plan/` ; aucune dépendance externe (sauf intégration KB).

### §2.2 Structure

```
skills/gen-plan/
├── SKILL.md                          # < 30 Kio — progressive disclosure
├── scripts/
│   ├── ensure-installed.py           # É1-INSTALL — garde/préemption + réinjection plateforme
│   ├── routage-skills-agents.py      # É5-ROUTAGE — décision skills + agents
│   └── check_plan_protocol.py        # Arbitre E7-DISP — P1-P5
├── references/
│   # etapes-detaillees · grille-token · classification-types · profils-ressource · guide-selection-agent-skill ·
│   # prompt-engineering-kit.md · patterns-avances-qwen · answer-key-b12/template · graph-diamond-pattern ·
│   # observation-patterns · regles-or · disciplines-mobilisation · protocoles-detailles · journal-versions
└── evals/
    ├── evals.json                    # 9 evals
    └── trigger_evals.json            # 16 cas
```

### §2.3 Auto-calibration E15

Écart estimé vs réel : 0-20 % → aucune action · 20-35 % → ajustement grille · > 35 % → recalibration complète. Historique : `references/grille-token.md`.

### §2.4 Profils ressource

**NORMAL** (défaut : 15 étapes, tous les skills, surveillance complète) · **ECO** (< 5 sessions, #token < 3500 : étapes réduites, 1 checkpoint, pas de matrice KB) · **VIEUX PC** (matériel limité : règles ECO + scripts < 100 lignes, pas de graphiques).

**Signaux de pression** (E2) : disque < 5 Go (critique < 3) · 2+ timeouts (critique 4+) · budget > 80 % (critique > 95) — 1 signal → ECO, 2+ ou 1 critique → VIEUX PC. **Filtrage** : NORMAL aucun · ECO > 8000 · VIEUX PC > 5000.

> Détail complet : `references/profils-ressource.md`

### §2.5 Intégration KB

Si activé : consultation de `{{KB_PATH}}` (Protocole de Découverte SHARED §2.3, enrichissement E15) ; registre minimal `skills/KNOWLEDGE.md`, extensible à chaque matérialisation.

---

## §3 — Relations

| Avec | Nature (source unique : frontmatter `dependencies` + registre KB — R4) |
|------|--------|
| correct-work | E1 + hook E8 + contrôle par phase + CIBLE par étape (v3.44.0) |
| clone-chat | E4/E15, optionnel |
| skills-inventory | Routage prioritaire découverte (§1.16) + E5 |
| skill-finder-cn | Fallback découverte (§1.16) — audit-provenance obligatoire |
| prompt-engineering | Délégation (§1.6) |
| agent-prompt-engineering | É1-PROMPT-GATEWAY (§1.16) + délégation |
| agents écosystème (.agent) | Délégation porte-gardée (§1.17) — matrice dynamique R4 |
| context/loop/graph/harness-engineering | Mobilisation (§1.6) — automatique (SHARED §7) |
| spec-driven/memory/fleet-engineering | Détention orchestrée (SHARED §7, registre §8) |
| refactoring-engineering · refactoring-test · refactor-guard | n°55 exécutant/outil/garde-fous (SHARED §7) |
| agent-engineering | Mobilisation n°56 (SHARED §7) |
| knowledge-observer | E15 (M1-M2) — M3-M4 exigent verdict correct-work |
| resource-monitor · answer-key · knowledge.md | E1-RES/E6/E9-E14 · arbitrage E7/E8 (answer-key-checker.py) · enrichissement E15 |
| orchestration-disciplines | É5-DISCIPLINES + protocole d'évolution (v3.49.0) |

---

## §4 — Grille #token

Résumé des plages clés (grille complète : `references/grille-token.md`) :

- **Plages** : planification 800-1500 · exécution simple 2000-5000 · complexe 10000-20000 #token ; coefficients 0.8x → 1.5x (ECO 0.7x, VIEUX PC 0.5x).
- **Contingences (preuves : `references/grille-token.md`)** : **profil frais local ×3-4** (v3.28.1) ; **appels API en masse ×2-3** (429/backoff, v3.28.1) ; **récupération externe bloquée ×3-4** (WAF/SPA, v3.28.2) ; **reprise de session (garde rc=0) : 300-800 #token** et **réinstallation dirigée : ≈ 50 000 #token** (v3.50.0 — jamais de réinstallation planifiée sans verdict rc≠0, P8) ; **É5-ROUTAGE** : ~300 #token par plan (R4 + poids sous le seuil CRITIQUE).

---

## §5 — Conventions

### §5.1 Nommage

Répertoires/fichiers : kebab-case · Versions : semver · Tags : préfixe `#` · Variables : `{{VAR}}`.

### §5.2 Python uniquement (N3) · §5.3 Tagging #token (N1)

Tous les scripts générés en Python — aucun script shell, portabilité cross-platform ; chaque étape et chaque skill reçoit un tag `#token` (grille auto-calibrée à E15).

### §5.4 Hook correct-work par phase ET par étape

**Hook phase + étape (mode NULL, granularité étape v3.44.0)** : PHASE terminée → `correct-work(livrables, mode=CIBLE)` avant la suivante (PASS → suivante ; RÉSERVES → worklog, exécution continue ; FAIL → pause, correction, re-vérification) ; ÉTAPE terminée → même contrôle avant la suivante — statut `verified` de l'answer key subordonné au verdict CIBLE (KO-L003). Le hook E8 reste la vérification finale.
**Complément FAIL-CLOSE (v3.48.0, §1.18)** : jamais de clôture d'étape avec FAIL ouvert — même non bloquant — sans correction immédiate + entrée fermée dans `journal-fails.md`.

### §5.5 Mode step — structure hiérarchique et état d'avancement (résumé — intégral : `references/protocoles-detailles.md`)

**Couche d'organisation transverse (v3.25.0, tous modes — portes de confirmation EXCLUSIVES au mode step-ok, v3.45.0 : step et NULL n'en demandent JAMAIS)** : **groupe `G<k>`** (correct-work(groupe)) → **sous-groupes `SG<k>.<j>`** (lot 2-5 tâches) → **tâches `T<k>.<j>.<i>`** (tag #token) ; statuts dérivés du disque (KO-L003) : `[À FAIRE]`/`[EN COURS]`/`[TERMINÉ]`/`[BLOQUÉ]`/`[REPORTÉ]`, compteurs n/m ; **garde d'entrée v3.51.0 : sans plan courant valide, E1-E8 complet + E7-DISP intégral AVANT l'ouverture du premier groupe — jamais d'exécution d'un plan non affiché dans la session courante (intégral : protocoles-detailles.md Extension v3.51.0)** ; cadence : fenêtre native au début, PLAN-AFFICHE + tableau à l'ouverture de groupe, mise à jour à chaque fin de groupe, tableau final + verdict à la clôture ; couche de LECTURE orthogonale, Graph Diamond dès preuve d'indépendance, groupes plats normalisés à l'ouverture (R6/R2).
### §5.6 Journal des versions (entrée courante — archive intégrale et mécanique de migration : `references/journal-versions.md`)

- **v3.51.0 (2026-12-18, web-220878ed — suite 231, trace 1a2858844aba21c1 : « gen-plan (step) ne génère ou n'affiche pas son plan d'actions, trouve pourquoi et corrige ce problème »)** : **garde d'entrée du mode step** — sans plan courant valide ⇒ E1-E8 complet D'ABORD + E7-DISP intégral AFFICHÉ AVANT l'ouverture du premier groupe (jamais d'exécution d'un plan non affiché) ; variante espace « gen-plan (step) » reconnue (§A + §5.5 + description + read_when + Extension v3.51.0 + regles-or + evals 16 cas ; constat/RC1-RC2 : intégral protocoles-detailles.md ; v3.50.0 migrée R4 byte-identité references/journal-versions.md, résumé v3.49.0 retiré (alignement « entrée courante »). MINOR, additions pures (P2 respecté). Cascade KO-L004 : PM v3.51.0 + KB + @historique.
