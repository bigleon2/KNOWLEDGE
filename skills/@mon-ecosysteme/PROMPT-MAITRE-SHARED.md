# PROMPT MAÎTRE SHARED — Socle commun écosystème Knowledge

> **Version** : 1.7.53
> **Révision** : 2026-12-30 (Task 95 — refresh-ctx S4-2, finding R3 Task 91 G2 résorbé, propositions S4 validées trace 1a1ded2a59319bb9) — **v1.7.53** : §6.1 — ligne PM-INSTALL portée à v1.10.14 ; bloc CONTEXTE SYSTÈME de PM-INSTALL désormais DÉRIVÉ du SHARED vivant (`--refresh-ctx` + recalibrage étendu aux montées).  Intégral du lignage des révisions : `skills/@historique/historiques-par-skill/prompt-maitre-shared.md` (D3, 2026-12-30). 
> **Date** : 2026-08-30
> **Source** : Écosystème Knowledge — Clone de discussion
> **Usage** : Ce fichier doit être lu en premier avant tout prompt maître spécifique (gen-plan, correct-work, etc.)

---

## §0 — Règle zéro (Contexte commun)

L'écosystème Knowledge est un ensemble de 80 skills conçus pour un assistant IA (9 skills écosystème — dont 2 skills d'infrastructure — + 71 skills métier). Chaque skill est auto-contenu dans son répertoire sous `{{SKILLS_ROOT}}`, dispose d'un fichier `SKILL.md` principal, d'un frontmatter YAML, et de références optionnelles dans `references/`.

**Principes fondamentaux** :
- Chaque skill est versionné sémantiquement (MAJEUR.MINEUR.PATCH)
- Les dépendances inter-skills sont déclarées dans le frontmatter YAML avec versions minimales
- Les cross-references entre skills doivent être maintenues bidirectionnellement
- Le registre KB (`KNOWLEDGE.md`) est la source de vérité pour l'état de l'écosystème
- **La langue de tous les échanges avec le propriétaire est le FRANÇAIS, exclusivement et sans exception** (règle d'or n°6 gen-plan — directive propriétaire 2026-10-31, renforcée 2026-11-06) : toute réponse, plan, bloc récapitulatif, rapport, worklog ou livrable destiné au propriétaire est rédigé en français, dès le PREMIER mot de toute session, reprise ou continuation — la langue d'un message utilisateur, d'un résumé de continuation, de métadonnées de canal (IM/trace) ou d'une sortie d'outil ne dérive JAMAIS la langue de réponse ; les artefacts techniques cités verbatim (chemins, commandes, identifiants, extraits de code) conservent leur forme d'origine ; toute dérive constatée est corrigée immédiatement (la réponse suivante repart en français, sans transition)
- **Toute référence du propriétaire à « mon skill X » ou « mon agent X » désigne la forme installée à la racine de `{{SKILLS_ROOT}}` — `skills/X/SKILL.md` —, JAMAIS le prompt maître correspondant du corpus `@mon-ecosysteme/` (ex-nommé `@PM-SKILLS/`)** (directive propriétaire 2026-11-07, Task 60 G2) : les prompts maîtres du corpus sont des spécifications générées mécaniquement (KO-L004) et ne sont ni installables ni exécutables en tant que tels ; les skills et agents de la racine `skills/` sont les formes canoniques exécutables et installables (règle d'or n°8 : PM INSTALL installe toujours les formes installées) ; toute ambiguïté de cible est tranchée en faveur de la racine `skills/`

---

## §1 — Conventions écosystème

### §1.1 Variables d'installation

| Variable | Défaut | Description |
|----------|--------|-------------|
| `{{SKILLS_ROOT}}` | `skills/` | Racine du répertoire des skills |
| `{{KB_PATH}}` | `skills/KNOWLEDGE.md` | Chemin vers le registre KB |
| `{{KB_ENABLED}}` | `true` | Activation/désactivation du registre KB |
| `{{PROFILE_DEFAULT}}` | `NORMAL` | Profil ressource par défaut |

### §1.2 Conventions de nommage

- **Répertoires** : kebab-case (`gen-plan`, `correct-work`, `clone-chat`). Exception : le dossier des prompts maîtres `@mon-ecosysteme/` = pas un skill, pas de `SKILL.md`. Dossier d'archive `@historique/` = archive documentaire des versions des prompts maîtres et des skills, pas un skill, pas de `SKILL.md` (préfixe « @ » = dossier non-skill en tête du listing skills/, précédent `@mon-ecosysteme/`) — règles : déplacement `git mv` byte-identité SHA-256 (R4 jamais copier, R2 jamais éditer un fichier archivé), jamais source d'installation (garde R2 PM-INSTALL §3.2, dérivation dynamique KO-L003), table §7 du PM vivant = source de vérité de l'historique de sa famille, re-scellement KO-L004 à chaque montée de version. Note Task 17 : l'ancien miroir d'archive `@mon-ecosysteme/_archive/` (stale depuis la dédup Task 16) est retiré — son rôle est porté par `@historique/prompts-maitres/` (résorption codifiée). Note session A21 : préfixe « @ » appliqué (session A20, commit 1519bbe) — « @ » (ASCII 64) précède les lettres au tri alphabétique, dossier en tête du listing skills/ du dépôt ; le canonique local et le miroir GitHub portent le même nom. Note session A18 : renommé depuis `_prompts-maitres/` (session A17, dépôt GitHub) ; le préfixe `_` reste réservé aux dossiers d'infrastructure (miroir d'installation local `skills/_prompts-maitres/` — supprimé 2026-10-02, décision d'architecture v2.0 exécutée, fusion installateurs v1.1.0). Note session A12 : les matérialisations agent `_disciplines/` (session A11) sont retirées — les 4 disciplines d'exécution sont désormais des skills actifs à part entière (voir §7).
- **Fichiers** : kebab-case avec extension (`SKILL.md`, `etapes-detaillees.md`, `evals.json`)
- **Versions** : format semver (`3.6.1`, `2.4.0`)
- **Référence canonique skill/agent** (règle de désambiguïsation, Task 60 G2 — directive propriétaire 2026-11-07) : toute référence du propriétaire à « mon skill X »/« mon agent X » pointe la forme installée à la racine `skills/X/`, jamais le PM du corpus `@mon-ecosysteme/` (ex-nommé `@PM-SKILLS/` — renommage tracé task52/task53, garde PM-INSTALL §3.5 v1.9.0 « 0 déploiement @PM-SKILLS/ ») ; les PMs sont des spécifications, les skills installés sont les formes exécutables
- **Règle d'installation via la garde (P8, v1.7.49 — validation propriétaire P2-P8)** : toute demande d'installation de l'écosystème passe par la garde É1-INSTALL (`ensure-installed.py --check`, gen-plan §1.16) — le pipeline PM-INSTALL ne s'exécute JAMAIS en direct sans verdict de garde rc≠0 ; rc=0 → no-op (jamais de réinstallation) ; rc≠0 → réinstallation de fermeture MINIMALE adaptée au plan (verdict INSTALLE-POUR-PLAN) ; la voie COMPLÈTE du pipeline demeure pour un écosystème ABSENT ou ENDOMMAGÉ (règle d'or n°9, précision trace 1a21e38435b96641).
- **Tags** : préfixe `#` pour les tokens (`#token 3500`)
- **Variables** : double accolades (`{{SKILLS_ROOT}}`)

### §1.3 Conventions YAML frontmatter

> 📎 **Décentralisé** (Architecture v2.0) : voir `skills/skill-creator/SKILL.md` §2 pour la spécification complète.

### §1.4 Format worklog

> 📎 **Décentralisé** (Architecture v2.0) : voir `skills/agent-creator/SKILL.md` §6.1.

---

## §2 — Registre KB (KNOWLEDGE.md)

### §2.1 Rôle

`KNOWLEDGE.md` est le registre central de l'écosystème. Il contient :
- La liste de tous les skills installés avec leurs versions
- Les relations inter-skills
- Les métadonnées de calibration
- L'historique des interactions

### §2.2 Format d'une entrée (template)

> 📎 **Décentralisé** (Architecture v2.0) : voir `skills/skills-inventory/SKILL.md` §2.1.

### §2.3 Protocole de Découverte

> 📎 **Décentralisé** (Architecture v2.0) : voir `skills/skills-inventory/SKILL.md` §2.2.

---

## §3 — Registre des relations inter-skills

### §3.1 Tableau complet

| Skill A | Relation | Skill B | Nature | Détails |
|---------|----------|---------|--------|--------|
| gen-plan | invoque | correct-work | Étape 1 + E8 hook + contrôle par phase | Validation plan + vérification post-plan et par phase, >= v2.4.0 |
| gen-plan | utilise | clone-chat | Calibration + archivage | E4, E15, optionnel, >= v2.0.0 |
| gen-plan | consulte | skills-inventory | Sélection skills | E5, >= v1.0.0 |
| gen-plan | enrichit | KNOWLEDGE.md | Calibration | E15, mise à jour registre |
| correct-work | utilise | gen-plan | Plan de vérification | Étape 1, >= v3.7.0 |
| correct-work | vérifie | clone-chat | Mode CIBLE | §3.5 Context Drift, >= v2.0.0 |
| correct-work | vérifie | fullstack-dev | Projets web | Structure et dépendances |
| clone-chat | archivé par | gen-plan | Sessions longues | Optionnel, >= v3.6.1 |
| clone-chat | vérifié par | correct-work | Validation croisée | §3.5 drift, >= v2.0.0 |
| clone-chat | conventions par | skill-creator | Conventions structurelles | >= v1.0.0 |
| agent-creator | utilise | gen-plan | Planification | Tâches complexes, >= v3.6.0 |
| agent-creator | persist via | clone-chat | État Long | Inter-sessions, optionnel, >= v2.0.0 |
| agent-creator | vérifié par | correct-work | Validation | Cohérence agent, >= v2.4.0 |
| agent-creator | consulte | skills-inventory | Découverte agents | Sélection, >= v1.0.0 |
| clone-chat | enrichit | KNOWLEDGE.md | Enrichissement KB | Lecture + enrichissement, descriptions §2, >= v2.0.0 |
| clone-chat | consulte | skills-inventory | Descriptions skills | Enrichissement §2 du clone, >= v1.0.0 |
| skills-inventory | scanne | KNOWLEDGE.md | Registre source | Inventaire et calibration, >= v1.0.0 |
| skill-creator | validé par | correct-work | Conformité | Check 8 frontmatter métier, >= v2.4.0 |
| correct-work | vérifie | gen-plan | Mode PROJET | SKILL.md, refs, evals, >= v3.7.0 |
| install-ecosystem | utilise | script-mon-ecosysteme-infrastructure | Déploiement | P6-P7, bootstrap v1.1.0, >= v1.0.0 |
| gen-plan | délègue | prompt-engineering | Optimisation prompts | §1.9, prompts complexes, >= v1.0.0 |
| prompt-engineering | consulte | gen-plan | Contexte écosystème | Planification E1-E8, >= v3.7.0 |
| gen-plan | invoque | knowledge-observer | Observation post-session | E15 (modes M1-M2), >= v1.0.0 |
| knowledge-observer | valide par | correct-work | Étape F du cycle A-H | Validation des lessons, >= v2.6.0 |

### §3.2 Règles de cross-references

**Règle d'installation via la garde (P8, v1.7.49)** : toute demande d'installation de l'écosystème passe par la garde É1-INSTALL — le pipeline PM-INSTALL ne s'exécute JAMAIS en direct sans verdict de garde rc≠0 (voir §1.2, détail gen-plan §1.16 + PM-INSTALL tête).
> 📎 **Décentralisé** (Architecture v2.0) : voir `skills/correct-work/SKILL.md` §3.2.

---

## §4 — Matrice agent × skill (statique)

Cette matrice définit quels agents peuvent utiliser quels skills et dans quel contexte.

### §4.1 Matrice principale

> 📎 **Décentralisée** (Architecture v2.0) : matrice complète + légende des droits dans `skills/agent-creator/SKILL.md` §6.2.

### §4.3 Droits spécifiques de agent-creator

| Agent | Droits | Détails |
|-------|--------|---------|
| **agent-creator** | Exécution autonome + création d'agents (règles AG-1..AG-3, `agent-creator` §6.3) | utilise gen-plan >= v3.6.0 · persist via clone-chat >= v2.0.0 · consulte skills-inventory >= v1.0.0 · vérifié par correct-work >= v2.4.0 |
| **4 disciplines** (context/loop/graph/harness-engineering) | Déclenchement automatique — application dédiée de leur discipline | Matérialisations skills (SHARED §7) ; invoquées sans commande manuelle dès que la demande touche leur périmètre |

### §4.4 Règles de création d'agents et gardes anti-boucle

1. Toute création d'agent suit **AG-1/AG-2/AG-3** (`skills/agent-creator/SKILL.md` §6.3) : Contexte Système N2 obligatoire, enregistrement KB, gardes déclarées.
2. **Garde anti-boucle** : max **2 rounds** de correction par artefact (correct-work) — au-delà, escalade Mode PROJET + journalisation worklog (cause, coût #token, décision).
3. Tout agent généré est vérifié par correct-work Mode CIBLE avant enregistrement définitif ; non-régression contrôlée par `verify-cross.py --check-context`.

---

## §5 — Format du fichier SKILL.md (conventions structurelles)

> 📎 **Décentralisé** (Architecture v2.0) : voir `skills/skill-creator/SKILL.md` §3 (structure type + tailles cibles) et §3.0 (règle impérative Contexte Système).

---

## §6 — Prompt maîtres : architecture et workflow

### §6.1 Fichiers

| Fichier | Rôle | Version skill |
|---------|------|---------------|
| `PROMPT-MAITRE-SHARED.md` | Socle commun (ce fichier) | — |
| `PROMPT-MAITRE-GEN-PLAN-v3.53.0.md` | Spécification gen-plan (PM le plus récent du corpus — dérivation dynamique KO-L003 ; instantané explicite §2ter PM-INSTALL v1.6.0 ; règle d'or n°4 : récupération du dépôt par clone) | v3.35.2 |
| `PROMPT-MAITRE-CORRECT-WORK-v2.12.1.md` | Spécification correct-work (PM le plus récent du corpus — v2.6.0/v2.7.0 matérialisés Task 16, reconstitution méthode B1 documentée §7 du PM) | v2.11.0 |
| `PROMPT-MAITRE-CLONE-CHAT-v2.3.2.md` | Spécification clone-chat | v2.0.2 |
| `PROMPT-MAITRE-REFACTOR-GUARD-v1.8.2.md` | Spécification refactor-guard (4e famille — décision D009 : PMs de la lignée externe ACCEPTÉS non portés, bootstrap canonique v1.7.0) | v1.8.1 |
| `PROMPT-MAITRE-INSTALL-ECOSYSTEME.md` | Pipeline d'installation — SOURCE UNIQUE (périmètre §A + ordre optimal 11 étapes ; fusion v1.1.0 ; dérivation dynamique 4 familles + garde anti-rétrogradation v1.2.0 ; déduplication download/ — canal de fichiers supprimé, v1.3.0 ; cas d'espèce R2 correct-work résorbé, v1.3.1 ; §2ter instantané explicite des dernières versions des PMs + socle indispensable, v1.5.0 ; instantané rafraîchi gen-plan v3.21.0 — règle d'or n°4 clone, v1.5.1 ; §2quater génération automatique du PM — KO-L004 v1.1.0, v1.6.0 ; 4e famille refactor-guard — décision D009 (PM v1.7.0 bootstrap au corpus), v1.6.5 ; étape 6 refactor-guard au pipeline + périmètre COMPLET explicite (toutes les entrées KB — 8 disciplines + trio refactoring) + fermeture MINIMALE étendue + §A.3 extensions +6, v1.7.0 ; instantané rafraîchi clone-chat v2.0.1 — Task 12 corrections (directive propriétaire « appliquer les corrections » : 9 findings résorbés, cascade KO-L004), v1.7.1 ; mécanisme dual d'installation — installation directe des formes certifiées par défaut (exécutant canonique eco_install_pipeline.py) + assemblage bootstrap, périmètre += alias-eco, v1.8.0 ; entrée consolidée canonique du bootstrap de session — point d'entrée unique `scripts/bootstrap-ecosysteme.py`, GO-1 Task 107, v1.10.0) | v1.10.14 |
| `PROMPT-ULTRA-MAITRE-ORCHESTRATION.md` | Orchestration à l'usage — routeur dérivé dynamiquement (généré idempotent gen-ultra-maitre.py) | v1.0.0 |

### §6.2 Workflow d'utilisation

1. **Les prompts maîtres sont auto-porteurs** (Architecture v2.0) : le Contexte Système est embarqué dans chaque prompt maître — aucune lecture externe n'est requise
2. **Lire le prompt maître spécifique** (gen-plan, correct-work ou clone-chat)
3. Suivre les instructions d'installation du fichier spécifique
4. Utiliser les références vers SHARED pour éviter la duplication
5. Mettre à jour KNOWLEDGE.md et les cross-references (SHARED §2.2 et §3.2)

### §6.3 Maintenance

- Toute modification d'une info commune (convention, relation, variable) se fait **une seule fois** dans SHARED
- Les prompts spécifiques contiennent uniquement la logique propre à leur skill
- La vérification croisée régulière garantit la cohérence (relations bidirectionnelles, versions)

## §7 — Disciplines d'ingénierie de prompts (source de vérité)

Implantation (session A11, 2026-09-06 — directive utilisateur) : les cinq disciplines de l'ingénierie de prompts sont des **informations communes** à tous les skills (règle §6.3) ; leurs définitions sont implantées dans le présent §7, qui en est la **source de vérité**. Le PM gen-plan (§1.9) enregistre uniquement l'**orchestration gen-plan** des disciplines (mécanismes appliqués à E1-E15) ; les autres skills les détiennent en **fonction héritée** (registre d'assignation ci-dessous), sans les redéfinir. **Matérialisations (session A12, 2026-09-07 — levée de la réserve A11)** : les 4 disciplines d'exécution sont matérialisées en **skills complets** (`{{SKILLS_ROOT}}context-engineering/`, `loop-engineering/`, `graph-engineering/`, `harness-engineering/` — SKILL.md + evals/evals.json + evals/trigger_evals.json) dotés d'un **déclenchement automatique** : chaque skill embarque ses trigger_evals (Description Optimization, heuristique v2 — mots-clés = nom du skill normalisé découpé sur « - » + mots de la description ; radicalisation légère : stemmer français déterministe (suffixes nominaux/adjectivaux) appliqué aux mots-clés et aux tokens de requête, sous garde de collision avec les cas négatifs officiels du même skill — la distinction de forme qui porte la calibration est préservée ; session A14) calibrés en workspaces skill-creator pour se déclencher sans invocation manuelle. La matérialisation intermédiaire en agents (`{{SKILLS_ROOT}}_disciplines/*.agent`, session A11) est **retirée** (SHA prouvés avant retrait — contenu normatif repris dans les SKILL.md). La discipline prompt-engineering demeure matérialisée en skill spécialisé (`prompt-engineering`).

| Discipline | Définition (ancrage état de l'art 2025-2026) | Implantation écosystème | Matérialisation |
|------------|-----------------------------------------------|--------------------------|-----------------|
| **Prompt engineering** (méthode-mère) | Méthodes de rédaction et d'organisation des instructions d'un LLM ; en 2026, les prompts sont des artefacts **versionnés, testés et conscients de leur environnement** — le corpus PM (versionné, scellé, evals, workspaces) en est l'incarnation. Insuffisante seule, elle se compose avec les 4 disciplines ci-dessous. | PM gen-plan §1.9 (orchestration) ; corpus PM scellé ; opérations fines : prompt-engineering | Skill `prompt-engineering` v1.0.1 |
| **Context engineering** | Décider ce que le système lit avant de répondre : curation de la fenêtre de contexte (budget d'attention), compaction, clairage juste-à-temps, mémoire externe. | SHARED §0-§2 (socle lu en premier ; Protocole de Découverte = clairage juste-à-temps) ; gen-plan §1.7 #7 (lecture bloc par bloc = compaction) ; mémoire EC/EL (agent-creator) | Skill `context-engineering` (déclenchement automatique — version fait foi : frontmatter + registre KB, KO-L003) |
| **Loop engineering** | Structurer les actions en cycles itératifs à feedback : boucle d'exécution, boucle de vérification (graders déterministes ou agentiques, feedback exploitable), boucle externe (chaque cycle rend les boucles internes plus efficaces). | gen-plan E10-E13 (exécution) ; hooks correct-work E8 + E9-E14 (vérification, graders déterministes S1-S4) ; E15 auto-calibration + workspaces skill-creator (boucle externe) | Skill `loop-engineering` (déclenchement automatique — version fait foi : frontmatter + registre KB, KO-L003) |
| **Graph engineering** | Construire et maintenir des graphes de connaissances (nœuds, arêtes, schéma) pour ancrer les décisions dans des faits enregistrés (anti-hallucination). | SHARED §2 (KB = graphe : nœuds skills, schéma template §2.2) ; §3.1-§3.2 (arêtes = relations bidirectionnelles versionnées, planchers) ; §4 (matrice agent × skill) ; Protocole de Découverte = requête graphe | Skill `graph-engineering` (déclenchement automatique — version fait foi : frontmatter + registre KB, KO-L003) |
| **Harness engineering** | Le harnais est un **artefact réel** : outillage, gardes-fous, boucles de feedback qui transforment un modèle en agent — versionné et **resserré à chaque dérive constatée**. | Arbitres (verify-cross, verify-correct-work, spell-check, certification-complete, check-ecosysteme-integrity, verify-by-sha) ; profils ressource + signaux de pression (gen-plan §2.4) ; worklog SHARED §1.4 ; règle d'or n°1 ; idempotence R1-R6 | Skill `harness-engineering` (déclenchement automatique — version fait foi : frontmatter + registre KB, KO-L003) |
| **Spec-driven development** (n°54) | La spécification comme **contrat exécutable** : spec AVANT code (workflow inversé), décomposition plan→tâches atomiques avec preuves attendues, critères d'acceptation mécaniques (un critère non exécutable n'est pas exigible), constitution (invariants non amendables par tâche), re-spécification explicitement versionnée à la dérive prouvée. Ancrage 2026 : arXiv « From Code to Contract in the Age of AI Coding Assistants » (janv. 2026), spec-first AI-native engineering (Microsoft), GitHub Spec Kit. | gen-plan PM §1.9 (orchestration : cadrage spec-first E4, re-validation E7) ; answer key (décisions D0NN = amendements de spec ratifiés) ; plan d'actions = spec de session ; arbitres mécaniques = critères d'acceptation exécutés ; hooks correct-work S1-S4 | Skill `spec-driven-development` (matérialisation n°54, déclenchement automatique — registre ci-dessous) |
| **Memory engineering** (n°54) | Gouverner la mémoire des agents plutôt que la subir : écriture sélective (État Long versionné vs État Court volatile), budget d'attention FINI, compaction paramétrable long-horizon avec ancres de reprise mécanique, isolation des contextes par tâche (pas de fuite inter-tâches), retrieval ancré anti-hallucination (toute mémoire citée pointe une entrée versionnée). Ancrage 2026 : AgeMem (arXiv, 110+ citations), Memory in the Age of AI Agents (survey), checkpointing LangGraph/Redis. | gen-plan PM §1.9 (orchestration : État Long obligatoire aux exécutions longues) ; worklog append-only + KB + answer key = architecture mémoire de l'écosystème ; reprise post-wipe depuis la lignée documentée (règle zéro correct-work) ; ancres B-11/B-14/SHA | Skill `memory-engineering` (matérialisation n°54, déclenchement automatique — registre ci-dessous) |
| **Fleet engineering** (n°54) | Orchestrer plusieurs agents/instances comme une **flotte ingénierée** — pas un essai spontané : choix du pattern documenté AVANT le lancement (M1 supervisor — défaut, M2 fan-out, M3 pipeline, M4 debate, M5 swarm — exception motivée), assignation par Task IDs avec bornes de coût, verrous mono-writer sur fichiers partagés, agrégation arbitrée avec re-vérification mécanique. Ancrage 2026 : Agent Teams (Claude Code), Managed Agents (Anthropic), multi-agent research system (Anthropic), State of Agent Engineering (LangChain). | gen-plan PM §1.9 (orchestration : choix du pattern et des bornes à E5/E7) ; Graph Diamond E9-E14 (parallélisation par défaut sur preuve d'indépendance — tâches et commandes, v3.32.0) ; hooks correct-work par phase ; worklog sections par Task ID (lignée de flotte) | Skill `fleet-engineering` (matérialisation n°54, déclenchement automatique — registre ci-dessous) |
| **Refactoring engineering** (n°55) | Déclarer, planifier et exécuter les opérations de refactoring de l'écosystème par petites transformations préservant le comportement observable (verdicts d'arbitres, semver, invariants R2/R4, idempotence ×2) ; pré-checks verrouillés = golden master ; évaluation indépendante obligatoire (anti-auto-certification). Ancrage 2026 : Fowler (refactoring.com, preparatory), Feathers (characterization tests/golden master), Humble/Fowler (branch by abstraction), ThoughtWorks (strangler fig, fitness functions), Janea Systems 2026 (revues insuffisantes). Se sert de refactoring-test comme d'un outil d'évaluation indépendant ; garde-fous : refactor-guard (fusion 468a4c26). | gen-plan PM §1.9 (orchestration : E4/E7 + situations E9-E14) ; système effectif déclaré : correct-work modes CIBLE/DIRECT + procédures cascade PM + arbitres + @historique R4 ; correct-work(groupe/projet) post-opératoire | Skill `refactoring-engineering` (matérialisation n°55, déclenchement automatique — registre ci-dessous) |
| **Refactoring test** (outil de la discipline n°55) | Détecter les situations où un refactoring est nécessaire, les évaluer (risque/urgence/portée — scoring principal/intérêt) et produire le graphe d'interactions (blast radius) des modifications futures ; verdict machine OK/PRESSION/CRITIQUE ; producteur d'information — ne modifie rien. Ancrage 2026 : SQALE (principal/intérêt), Tornhill (hotspots), change impact analysis (program dependency graphs), blast radius avant action d'agent. | gen-plan PM §1.9 (détection/évaluation E4/E7 + situations) ; consommateurs : refactoring-engineering (pré-vol/post-vol obligatoires), tout élément (agents, disciplines, scripts) ; bras mécanique : scripts/refactoring-test-graph.py | Skill `refactoring-test` (outil de la matérialisation n°55 — non discipline, Task 8 ; déclenchement automatique — registre ci-dessous) |
| **Agent engineering** (n°56) | Orchestration cohérente, optimisée et fonctionnelle — et autonome — des tâches des trois domaines : **Agent-Based Engineering** (agents comme blocs de construction — méthodologies ABSE/Tropos), **Agent Engineering** (processus itératif de transformation de LLMs en systèmes fiables — la fiabilité est le premier frein, LangChain 2026) et **Multi-Agent Systems Engineering** (conception/évaluation de systèmes multi-agents : patterns documentés, coordination, gardes anti-flotte, traçabilité par agent). Discipline ENGBLANTE : CADRE/ROUTE/OUTILLE/VEILLE — ne détient la méthode d'aucun détenteur (zéro duplication — règle §6.3). Ancrage 2026 : State of Agent Engineering (LangChain), Building Effective Agents (Anthropic 12/2024), multi-agent research system (Anthropic 06/2025), Don't Build Multi-Agents (Cognition 2025), Patterns and problems in emerging multiagent systems (Anthropic 08/2026). | gen-plan §1.6/§3 (mobilisation v3.42.0) ; agent-engineering SKILL.md §1 (mission + table 3 domaines + routage 8 détenteurs + cycle 6 étapes) ; fondements : `references/fondements-academiques.md` | Skill `agent-engineering` (matérialisation n°56, déclenchement automatique — registre ci-dessous) |

**Registre d'assignation** :

| Détenteur | Mode de détention | Usage |
|-----------|-------------------|-------|
| `gen-plan` | **Application principale** (méthode-mère, lignage historique) — orchestration : PM gen-plan v3.12.0 §1.9 | Applique les 5 disciplines à E1-E15 ; délègue l'optimisation fine à `prompt-engineering` (SHARED §3.1) |
| `correct-work` | **Fonction héritée** (déclaration : PM §B) | Lecture et validation d'artefacts de prompts (specs, SKILL.md, rapports de vérification) |
| `clone-chat` | **Fonction héritée** (déclaration : PM §B) | Assemblage de documents-clones, produits d'ingénierie de prompts |
| `prompt-engineering` | Compétence spécialisée (SHARED §3.1 ; matérialisé 2026-09-06 : SKILL.md + evals + trigger_evals) | Optimisation fine des prompts complexes (délégation gen-plan) |
| `agent-creator` | Fonction héritée (auto-définition : `references/agent-creator.agent` §2.3) | Contexte (mémoire EC/EL) et boucles (pipeline A-H) |
| `context-engineering` / `loop-engineering` / `graph-engineering` / `harness-engineering` | **Matérialisations skills des disciplines** (session A12 : SKILL.md + evals + trigger_evals — déclenchement automatique ; remplacement des agents `_disciplines/` A11) | Application dédiée de leur discipline respective dans les sessions d'ingénierie ; socle normatif : présent §7 |
| `fleet-engineering` / `spec-driven-development` / `memory-engineering` | **Matérialisations skills des disciplines n°54** (N34, Tasks 16-18 : SKILL.md + evals + trigger_evals — déclenchement automatique ; détention orchestrée : registre décentralisé §8 du skill + registre KB) | Application dédiée (orchestration de flottes d'agents ; développement piloté par specs ; mémoire longue de session) — orchestration gen-plan §1.9 |
| `refactoring-engineering` | **Matérialisation skill de la discipline n°55** (Task 7, 2026-10-12 : SKILL.md + evals + trigger_evals ; Task 8 v1.0.1 — correction directive propriétaire : seul refactoring-engineering est une discipline et se sert de refactoring-test comme d'un outil ; détention orchestrée : registre décentralisé §8 du skill + registre KB) | Application dédiée (opérations de refactoring zéro-régression) — orchestration gen-plan §1.9 |
| `refactoring-test` | **Outil de la matérialisation n°55** (Task 8 v1.0.1 — non discipline : « refactoring-test ne doit pas devenir une discipline, refactoring-engineering se sert de refactoring-test comme un outil ») | Détection/évaluation + graphe d'interactions — appelable par tout élément (gen-plan, agents, disciplines, scripts) |
| `refactor-guard` | **Skill de garde-fous de refactoring** (Task 8, fusion discussion externe 468a4c26 : lignée externe v1.7.0 déclarée — base hôte v1.2.0 portée, provenance R4) | Score de risque H01-H15, sandbox, échelle rollout — mobilisé par refactoring-engineering et gen-plan |
| `agent-engineering` | **Matérialisation skill de la discipline n°56** (Task 83, 2026-11-09 : SKILL.md + fondements + evals ; inscription socle §7 + gen-plan §1.6/§3 : Task 84 — pendance P1 éteinte ; détention orchestrée : registre décentralisé §8 du skill + registre KB) | Cadrage/routage/outillage/veille des tâches ABE/AE/MASE — application dédiée (orchestration autonome des 3 domaines) — orchestration gen-plan §1.6 |

Toute évolution d'une discipline se fait dans le présent §7 (source de vérité) ; le PM gen-plan §1.9 enregistre uniquement l'orchestration. Déclenchement automatique (session A12) : les 4 skills de discipline sont invoqués sans commande manuelle dès qu'une demande touche leur périmètre — la calibration des triggers (heuristique v2, session A14) est rejouée à chaque itération de workspaces (non-régression : gen-plan 9/9, correct-work 8/8, prompt-engineering 7/7, 4 disciplines 4/4 ×4). Les fichiers documentaires (README.md, INSTALL-ECOSYSTEME.md) décrivent les disciplines sans les détenir ; le corpus figé (`PROMPT-MAITRE-GEN-PLAN-v3.6.1.md`, Annexe B du PDF) n'est pas modifiable. Ancrage externe (recherche web ciblée, session A11 — preuves : `data/audit/a11_disciplines/recherche/`) : Anthropic, « Effective context engineering for AI agents » (2025) ; LangChain, « The Art of Loop Engineering » (2026) ; M. Fowler, « Harness engineering for coding agent users » ; A. Osmani, « Agent Harness Engineering » (2026) ; Databricks, « What is an AI Agent Harness? » ; GraphRAG (InfoQ, 2026).

## §8 — Règles Fondamentales (source de vérité)

<!-- PATTERN:SHARED-8-FONDAMENTALES-v1.0.0 -->

> Ajouté phase N20 (session B12-r41, 2026-09-19) — intégration des propositions-qwen.md §2.2
> (« Ajouter §8 Règles Fondamentales — 4 règles Karpathy adaptées »). **Transparence** : le détail
> exact des 4 règles était élague par le composant de rendu Qwen (constat N19) ; le contenu
> ci-dessous est une adaptation cohérente avec les principes publics de Karpathy et avec
> l'écosystème (règle N1 auto-portance). Idempotent : ne jamais dupliquer ce marqueur.

Les 4 règles fondamentales s'appliquent à tous les skills, prompts maîtres et sessions —
elles sont la distillation transversale des mécanismes existants (philosophie gen-plan §1.4,
idempotence R1-R6, arbitres, B-11) :

| # | Règle | Définition | Ancrage écosystème |
|---|-------|------------|--------------------|
| **R-F1** | **Simplicité d'abord** | La solution la plus simple qui satisfait les critères vérifiables prévaut — pas de mécanisme additionnel sans bénéfice mesuré. | gen-plan §1.4 (économie), SHARED §6.3 (non-duplication) |
| **R-F2** | **Vérification mécanique > confiance** | La conformité se prouve par exécution (arbitres, answer key, evals), jamais par intuition ou auto-déclaration. | arbitres (verify-cross, integrity, interactions), answer-key-checker, evals |
| **R-F3** | **Lire avant d'écrire** | Tout artefact est lu intégralement avant modification ; le filesystem fait foi sur tout résumé de contexte hérité. | B-11 (lecture seule préalable), règle zéro §0 |
| **R-F4** | **Boucles courtes** | Itérer par cycles courts à feedback rapide ; chaque cycle resserre le harnais (dérive détectée → correction immédiate). | loop-engineering (SHARED §7), hooks E9-E14, boucles R3 |

Toute évolution des règles fondamentales se fait dans le présent §8 (source de vérité) —
les skills les citent sans les redéfinir (règle §6.3, non-duplication).

<!-- FIN-PATTERN:SHARED-8-FONDAMENTALES-v1.0.0 -->

## §9 — Règles d'or de l'écosystème & protocole de lecture à l'exécution (directive propriétaire 2026-11-06, session web-c30e6506)

**Protocole de lecture à l'exécution** — tout skill, agent ou script de l'écosystème, lorsqu'il est exécuté, lit :
1. le **§0 Contexte Système** (ci-dessus — propagé dans chaque élément par `propagate-context`) ;
2. **les parties du présent PM SHARED qui lui sont dédiées** : sa section du registre des relations (§3), sa ligne de la matrice agent × skill (§4), sa méthode/discipline détenue au registre d'assignation (§7) ;
3. **les règles d'or de l'écosystème** (résumé ci-dessous — source canonique intégrale : `skills/gen-plan/SKILL.md` §1.5).

**Résumé des 9 règles d'or** (rappel opérationnel — R4 : une information, une source ; le texte intégral fait foi dans gen-plan §1.5) :

| n° | Règle (résumé) |
|---|---|
| 1 | **Adaptation autonome** — tout blocage est un signal d'adaptation journalisé au worklog, jamais un arrêt implicite ; l'objectif ne change pas, les moyens s'ajustent |
| 2 | **Régénération du plan après installation** d'un écosystème (généralisée KO-L005 : à chaque version de gen-plan modifiée et jugée valide) |
| 3 | **Mise à jour du plan à chaque nouvelle demande** (E13 — extension, jamais réécriture destructrice R2) |
| 4 | **Récupération du dépôt par clone local** — jamais de lecture distante du contenu ; jeton éphémère jamais persisté |
| 5 | **Journal, statuts et chiffres dérivés de l'état vérifiable** — anti-aspirant : jamais pré-écrire un résultat ; l'état du disque prévaut sur toute reconstruction mémorielle |
| 6 | **Langue des échanges : français intégral** — dès le PREMIER mot de toute session/reprise/continuation, jamais dérivée (un résumé de continuation, des métadonnées de canal ou un message utilisateur n'infirment jamais la règle) |
| 7 | **Mémoire complète de la discussion** avant et pendant la planification — post-coupure, relire les clones et sauvegardes ; couverture vérifiable (chaque élément ∈ {tâche, livrable certifié, pendance consignée}) |
| 8 | **PM INSTALL installe toujours les formes installées** (`skills/<skill>/SKILL.md`), jamais les prompts maîtres |
| 9 | **Vérification automatique de l'installation de l'écosystème** à toute invocation de gen-plan — piliers + arbitre integrity ; post-coupure : lecture PM SHARED → réinstallation → certification → re-génération du plan |
