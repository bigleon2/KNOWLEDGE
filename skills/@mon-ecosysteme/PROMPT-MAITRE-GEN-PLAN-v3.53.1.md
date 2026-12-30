# PROMPT MAÎTRE — Installation du skill gen-plan v3.53.1

> **Version du prompt** : 1.51.0
> **Skill cible** : gen-plan v3.53.1
> **Date** : 2026-12-30
> **Source** : Écosystème Knowledge — Clone de discussion
> **Dépend** : `PROMPT-MAITRE-SHARED.md` (lire en premier)

---

## §A — DÉCLENCHEURS (également intégré au SKILL.md depuis v3.28.0 — miroir fidèle)

> **Glossaire alias-eco inline (v3.37.0 — directive propriétaire 2026-11-07 : « fais en sorte qu'à la lecture du skill que tu n'aies pas besoin de "alias-eco" pour comprendre $FACON et $FACON2 »)** : les marqueurs alias employés dans ce PM sont définis ICI pour lecture auto-contenue — **`$FACON` = « de façon cohérente, optimisée et fonctionnelle »** (adverbe modal : la manière d'exécuter) · **`$FACON2` = « (cohérent, optimisé et fonctionnel) »** (qualificatif : la propriété attendue du livrable). Source canonique : registre alias-eco `@historique/@Alias/aliases.json` ; en cas d'écart, le glossaire fait foi pour la lecture du skill/PM, le registre pour l'expansion des messages du propriétaire ; toute évolution du registre est recalibrée ici à la montée de version suivante (cascade KO-L004).

- `gen-plan:` suivi d'une description de tâche
- `gen-plan:correct-work(projet)` — vérification et correction d'un projet complet
- `gen-plan:correct-work(<cible>)` — vérification/correction d'un élément spécifique
- `plan d'actions` — demande explicite de planification
- « intègre dans le plan d'actions » — intégration d'une nouvelle demande dans le plan courant (E13, règle d'or n°3 — extension, jamais réécriture destructrice R2 ; déclencheur verbatim v3.17.2, directive propriétaire)
- « met à jour (le plan d'actions) » — re-génération $FACON d'un NOUVEAU plan d'actions $FACON2 : consolidation de l'état vérifiable du plan courant (groupes terminés reportés avec preuves — statuts dérivés du disque : worklog, verdicts d'arbitres, livrables ; règle d'or n°5 — KO-L003) + restes-à-faire re-planifiés + nouvelles demandes (E13 intégrées à la consolidation) + re-estimation #token + answer key re-numérotée ; le NOUVEAU plan (fichier horodaté dans `download/`) devient la référence d'exécution, l'ancien est conservé (R2) ; chaîne E7-DISP complète (answer key, E8 horodatages couplés, R5, PLAN-AFFICHE) — VOIE DISTINCTE de « intègre dans le plan d'actions » (extension E13 du plan courant EN PLACE) (règle d'or n°3 — déclencheur verbatim v3.37.0, directive propriétaire 2026-11-07)
- `gen-plan(step) : <instructions>` — enchaînement autonome des groupes séquentiels du plan d'actions, correct-work(groupe) après chaque groupe (max 2 rounds de correction), correct-work(projet) en fin de chaîne (v3.22.0) ; à l'ouverture de chaque groupe : vue d'évolution PLAN-AFFICHE (E7-DISP v3.36.0 — tous modes) ; **JAMAIS de validation du propriétaire pour passer aux étapes/groupes suivants (v3.45.0 — aucune porte, aucune pause : l'exécution enchaîne intégralement jusqu'à la clôture de la chaîne, seuls les verdicts mécaniques correct-work(groupe)/(projet) jalonnent la progression ; les portes de validation sont l'EXCLUSIVITÉ du mode step-ok)**
- `gen-plan(step-ok) : <instructions>` — identique au mode step avec demande de confirmation du propriétaire avant chaque groupe — **SEUL mode à portes de validation (v3.45.0 : les modes step et NULL n'en demandent JAMAIS — hors step-ok, aucune validation n'est requise pour passer aux étapes suivantes)** (nom canonique v3.22.1) ; alias `step-confirm` (v3.22.0) et `step-confim` normalisés en `step-ok` (R4) ; **clause mode NULL** — toute invocation sans `<mode>` explicite (`gen-plan : <instructions>`, ex. « gen-plan : continue ») conserve le comportement antérieur à l'introduction des modes step/step-ok (v3.21.0) : intégration E13 ou exécution classique, sans portes de confirmation (directive propriétaire 2026-10-11) ; **chaîne de vérification par étape terminée (v3.44.0)** : chaque étape du plan d'actions terminée est vérifiée par `correct-work(livrables de l'étape, mode=CIBLE)` AVANT l'étape suivante — le statut `verified` de l'answer key est subordonné au verdict CIBLE (KO-L003) ; tout autre mode → clarification demandée, jamais d'invention de mode (R2)
- `orchestre` — orchestration multi-agents
- Toute demande impliquant plusieurs étapes séquentielles avec des livrables
- `gen-plan:generate(<description>)` — génération d'un plan auto-exécutable

## §B — PRÉREQUIS

Lire `PROMPT-MAITRE-SHARED.md` avant de continuer. Ce fichier contient le contexte commun, les conventions écosystème, les variables d'installation et le registre des relations.

Résumé des variables utiles (SHARED §1.1) :
- `{{SKILLS_ROOT}}` = `skills/`
- `{{KB_PATH}}` = `skills/KNOWLEDGE.md`
- `{{KB_ENABLED}}` = `true`
- `{{PROFILE_DEFAULT}}` = `NORMAL`

---

## §1 — SPÉCIFICATION FONCTIONNELLE

### §1.1 Description

gen-plan est un skill de **planification de tâches** pour assistant IA. Il fournit un cadre structuré en 4 modes de fonctionnement et 15 étapes (E1-E15) pour analyser, planifier, exécuter, surveiller et adapter toute tâche complexe. La philosophie #7 (v3.6.1) impose la lecture bloc par bloc pour les fichiers > 500 lignes.

### §1.2 Les 4 modes

| Mode | Nom | Description |
|------|-----|-------------|
| M1 | **Planification** | Analyse de la demande, classification, estimation, création du plan d'exécution |
| M2 | **Exécution** | Passage à l'action selon le plan établi, suivi des étapes |
| M3 | **Surveillance** | Monitoring en temps réel de l'avancement, détection d'écarts |
| M4 | **Adaptation** | Ajustement du plan en cas de dérive, recalibration |

### §1.3 Les 15 étapes (E1-E15)

| Étape | Nom | Description | Mode par défaut |
|-------|------|-------------|----------------|
| E1 | Analyse de la demande | Décortication de la demande utilisateur, identification des livrables, contraintes et critères de succès | M1 |
| E2 | Inventaire des ressources | Bilan des skills disponibles, outils, fichiers, contexte | M1 |
| E3 | Classification du type de tâche | Routage Type 1-4 (voir §8.3 pour le détail complet) | M1 |
| E4 | Estimation #token | Calcul budgétaire en tokens de la tâche | M1 |
| E5 | Sélection des skills | Identification des skills pertinents via skills-inventory et KNOWLEDGE.md | M1 |
| E6 | Profilage ressource | Choix du profil NORMAL / ECO / VIEUX PC | M1 |
| E7 | Création du plan | Assemblage du plan structuré avec étapes, dépendances, checkpoints | M1 |
| E8 | Validation du plan | Vérification cohérence, complétude, faisabilité | M1 |
| E9 | Lancement de l'exécution | Démarrage des étapes selon le plan | M2 |
| E10 | Suivi d'étape | Monitoring de chaque étape, log worklog | M2/M3 |
| E11 | Checkpoint intermédiaire | Vérification à mi-parcours, ajustements mineurs | M3 |
| E12 | Détection d'écart | Comparaison réel vs estimé, alertes | M3 |
| E13 | Ajustement | Modification du plan si nécessaire (règles d'or n°2-n°3 : §1.8) | M4 |
| E14 | Finalisation | Achèvement des étapes restantes | M2 |
| E15 | Bilan et auto-calibration | Retour d'expérience, mise à jour des grilles, enrichment KNOWLEDGE.md | M1/M4 |

### §1.4 Tagging #token (Norme N1)

Chaque étape et chaque skill utilisé reçoit un tag `#token` indiquant le coût estimé en tokens. La grille est auto-calibrée après exécutions (voir §8.2).

### §1.5 Snippets (Norme N2)

gen-plan peut générer des snippets de code réutilisables pendant l'exécution. Chaque snippet est tagué et versionné.

### §1.6 Python uniquement (Norme N3)

**Règle #7** : Tous les scripts générés par gen-plan doivent être en Python. Aucun script shell (bash, sh, powershell). Cette règle garantit la portabilité cross-platform.

### §1.7 Philosophie

1. **Read before planning** — Toujours lire le projet avant de planifier. Un plan sans connaissance du projet est générique et probablement inadéquat. La lecture exhaustive est un investissement nécessaire.
2. **Performance-driven sélection** — Le choix entre skill, agent spécialisé ou agent général est dicté par le gain de performance, pas par une hiérarchie rigide. Un skill avec un protocole pertinent bat toujours un agent nu.
3. **Skills can launch specialized agents** — Les skills ne sont pas des terminaisons mais des orchestrateurs. Un skill chargé peut lancer en interne un agent spécialisé (full-stack-developer, ppt-expert, etc.). Modèle à deux couches : Skill (protocole + connaissances domaine) → Agent Spécialisé (exécution).
4. **Parallélisation par défaut des tâches ET des commandes sur preuve d'indépendance** (inversion v3.24.0 ; extension aux commandes v3.32.0 — directive propriétaire 2026-11-02) — Les tâches ET les commandes (invocations d'outils lancées en un seul message multi-outils, vagues de flotte) PROUVÉES indépendantes (aucune écriture partagée, aucune dépendance d'ordre) s'exécutent en PARALLÈLE PAR DÉFAUT : le Graph Diamond s'ouvre automatiquement dès que la preuve d'indépendance existe (E9-E14). L'exécution série est l'exception justifiée et tracée : dépendance d'ordre, écriture partagée, verdict resource-monitor SERIE/PAUSE, profil ECO/VIEUX PC. **ÉMISSION (v3.40.0 — protocole, trace 1a1ba66f3aff26e9)** : les appels indépendants sont émis ENSEMBLE dans un même bloc multi-outils (fan-out) ; la concurrence Bash VRAIE s'obtient au sein d'UNE invocation (`cmd1 & cmd2 & wait`, `xargs -P`) — le shell persistant sérialise les commandes Bash d'un même bloc (mesuré Task 77 : 4×sleep 2 → départs échelonnés en bloc, 2,00 s en jobs &) ; bornes ≤ 4/vague (G-RES), preuve d'indépendance légère, tracé allégé — intégral : §9.10 (Extension v3.40.0). **SONDAGE BORNÉ (v3.41.0 — trace 1a1bbf9f403a2865)** : toute inspection transverse sur l'arbre skills/ est BORNÉE — mode fichiers (-l) d'abord, greps multi-fichiers tronqués + limite de résultats, §0/contrats jamais affichés en entier (exceptions : golden-master et contrats PRE/POST, un fichier à la fois) ; mesuré : « Contexte Système » BRUT 12 207 o vs BORNÉ 3 763 o (gain ×3,2) — intégral : §9.10 (Extension v3.41.0).
5. **Visible progress** — L'utilisateur sait toujours quelle phase est en cours, ce qui est terminé, et ce qui vient ensuite.
6. **CoT + Chaining avec auto-correction** — Chaque étape est exécutée avec un raisonnement structuré (Chain-of-Thought) avant l'action. Le chainage suit un pipeline hiérarchique où chaque sortie est vérifiée et corrigée avant de passer à la suivante.
7. **Lecture bloc par bloc** — Les fichiers volumineux (> 500 lignes) sont lus par blocs successifs avec une synthèse intermédiaire à chaque bloc, évitant la surcharge de contexte et garantissant une couverture totale.
8. **Downgrade irréversible** — Le profil ressource ne remonte jamais automatiquement. Si la détection des signaux de pression (disque < 5 Go, timeout 2+, tokens > 80 %) force un passage de NORMAL à ECO ou VIEUX PC, ce downgrade est définitif pour la session.

### §1.8 Règles d'or (résumé opérationnel — intégral : §9.8 `references/regles-or.md` ; miroir SHARED §9)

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
### §1.9 Disciplines d'ingénierie de prompts (résumé — tables intégrales : §9.9 `references/disciplines-mobilisation.md`)

| Discipline | Mécanisme gen-plan |
|------------|--------------------|
| **Context engineering** | Socle SHARED d'abord ; lecture par blocs + synthèses |
| **Loop engineering** | Boucle E10-E13 ; auto-calibration E15 |
| **Graph engineering** | KB = graphe bidirectionnel versionné ; matrice agent × skill |
| **Harness engineering** | Profils + signaux ; hook E8 + contrôle par phase ; worklog |
| **Refactoring engineering** | Discipline n°55 : opérations préservant le comportement observable ; garde-fous refactor-guard |
| **Refactoring test** | Outil n°55 (anti-auto-certification) : évaluation + blast radius, verdict OK/PRESSION/CRITIQUE |
| **Agent engineering** | Discipline n°56 : cadrage/routage/outillage/veille des tâches d'agents (ABE/AE/MASE) — (SHARED §7, registre §8 du skill) |

- **Mobilisation** : tables E1-E8, n°54-55, E15, par déclencheur × modes — intégrales : `references/disciplines-mobilisation.md` ; socle commun (context/loop/graph/harness + PEK) à tout déclencheur du §A. **Hook continu E9-E14** : G-RES à chaque checkpoint E11 et entre vagues ; PRESSION → ECO, CRITIQUE → série/PAUSE. gen-plan = détenteur principal de la méthode prompt-engineering (SHARED §7 ; PEK v4.1).
### §1.10 Pipeline d'optimisation écosystème (Z0-Z6)

Transféré de la directive utilisateur « Pipeline optimisation écosystème » (2026-09-06) ; formalisé en v3.8.0. Ce pipeline définit les opérations de maintenance et d'optimisation du corpus : gen-plan le mobilise pour toute tâche d'optimisation de l'écosystème (l'opérationnalisation disciplinaire est assurée par les 4 skills de discipline à déclenchement automatique, cf. §1.9). Les vérifications Z4 mobilisent les arbitres existants (verify-cross, verify-correct-work, spell-check, sync-download) et les hooks correct-work.

| Phase | Nom | Objectif | Règles clés |
|-------|-----|----------|-------------|
| **Z0** | Inventaire | Scanner le dossier cible et identifier les fichiers | Règle zéro (SHARED §0) |
| **Z1** | Normalisation | Garantir des frontmatters YAML complets et conformes | SHARED §1.3 |
| **Z2** | Optimisation par fichier | Règles d'or, disciplines d'ingénierie (§1.9), dépendances, cohérence interne, auto-adaptation | §1.7-§1.9 |
| **Z3** | Optimisation des scripts Python | Syntaxe, convention N3, arbitres du dépôt | N3 ; arbitres §2.4 |
| **Z4** | Vérifications croisées | Cohérence versions, sections, frontmatters, règles d'or, dépendances | SHARED §3.2 ; E8 et E9-E14 |
| **Z5** | Journalisation | Tracer chaque optimisation (cause, solution, coût #token) | SHARED §1.4 (worklog) |
| **Z6** | Idempotence | Garantir la ré-exécutabilité sans effet de bord | Règles R1-R6 (§1.11) |

### §1.11 Règles d'idempotence (R1-R6)

| Règle | Énoncé |
|-------|--------|
| **R1** | Vérifier la présence avant insertion |
| **R2** | Ne jamais rétrograder (version ni contenu) |
| **R3** | Fusionner les frontmatters au lieu de les dupliquer |
| **R4** | Ne jamais dupliquer (sections, entrées KB, relations) |
| **R5** | Journaliser toute modification (worklog) |
| **R6** | Auto-adaptation sans duplication |

Ces règles s'appliquent à toute ré-exécution du présent pipeline d'installation (§5) et à toute passe Z0-Z6 sur un corpus déjà traité.

### §1.12 Hooks patterns avancés (v3.13.0, phase N20 — résumés compacts, intégraux : §9.10 `references/protocoles-detailles.md`)

<!-- PATTERN:GEN-PLAN-HOOKS-PATTERNS-v1.0.0 -->

| Hook | Étape | Mécanisme | Référence |
|------|-------|-----------|-----------|
| **Answer key obligatoire** | **E1** | Chaque décision E1 devient une entrée `D0NN` de l'answer key (criterion, verification exécutable, source, priority S1-S4, status pending) | `references/answer-key-template.md` |
| **Arbitre answer-key-checker** | **E7/E8** | Le plan référence l'answer key ; à E8, l'arbitre mécanique `scripts/answer-key-checker.py` (16 checks) valide structure, fonctionnalité, idempotence et intégration — verdict PASS requis pour S1/S2 | `scripts/answer-key-checker.py` |
| **E7-DISP — Affichage obligatoire du plan** | **E7/E8/E13 + ouverture d'étape (v3.36.0) + fenêtre native début/fin d'étape (v3.39.0)** | Toute écriture du fichier plan (création E7, E13, re-génération KO-L005, reprise) n'est TERMINÉE qu'après la chaîne : plan écrit + answer key + verdict E8 (horodatages couplés) + worklog R5 marqueur `PLAN-AFFICHE` + bloc récapitulatif au chat — verdict mécanique bloquant ; affichage REJOUABLE (v3.27.0) ; à l'ouverture de chaque étape (v3.36.0) : bloc d'évolution du déroulement (groupes + statuts + compteurs + position — tous modes) | `scripts/check_plan_protocol.py` |
| **Graph Diamond** | **E9-E14** | Parallélisation PAR DÉFAUT des tâches ET commandes indépendantes (série = exception justifiée — #4 v3.24.0/v3.32.0/v3.40.0 émission : fan-out bloc + `&`+`wait`) — tracé worklog | `references/graph-diamond-pattern.md` |
| **Sondage borné** | **E9-E14** | Inspection transverse sur l'arbre skills/ TOUJOURS bornée : mode fichiers (-l) d'abord, greps multi-fichiers tronqués + limite de résultats ; §0/contrats jamais affichés en entier | `references/protocoles-detailles.md` |
| **Observer** | **E15** | Invoque knowledge-observer en modes M1-M2 (observation + analyse post-session) ; les modes M3-M4 exigent un verdict correct-work | `references/observation-patterns.md` |
| **E5-POIDS — arbitre de poids de chargement** | **E5** (v3.38.0) | À la sélection des skills (E5), l'arbitre `scripts/poids-chargement.py` (recommandation R1 de l'étude de faisabilité Task 70 — le goulot réel de l'écosystème est le budget #token) mesure le poids de chargement (Kio + #token estimés = caractères/4) ; un skill CRITIQUE (≥ 60 Kio) ou LOURD (≥ 30 Kio) déclenche la voie lecture ciblée : §0 Contexte Système + sommaire d'abord, sections dédiées ensuite, `references/` chargées à la demande — JAMAIS de lecture intégrale par défaut pour un skill LOURD/CRITIQUE | `scripts/poids-chargement.py` |
| **R2-CACHE — cache de verdicts** | **E9-E14** (v3.38.0) | Les graders coûteux (arbitres, harnais, batteries) ré-exécutés à entrées inchangées passent par `scripts/cache-verdicts.py` (recommandation R2 de l'étude Task 70) : verdict figé une fois (rc + stdout + durée), re-jeu sans ré-appel (démo mesurée : gain 440×), invalidation automatique par état des fichiers cibles (taille/mtime), `--force` pour re-vérification réelle — un verdict figé n'est JAMAIS une preuve en soi, la re-exécution reste disponible à la demande | `scripts/cache-verdicts.py` |

<!-- FIN-PATTERN:GEN-PLAN-HOOKS-PATTERNS-v1.0.0 -->

<!-- RÉSUMÉ v3.39.0 — intégraux : references/protocoles-detailles.md -->

**Hook E1-RES — ouverture de session (4 vérifications AVANT analyse)** : (1) lecture seule préalable B-11 (worklog/plan/arbitres) ; (2) collecte G-RES (`monitor.py` : OK/PRESSION/CRITIQUE, journalisé) ; (3) fraîcheur du plan (modifiée et valide → re-généré avant reprise) ; (4) garde post-coupure (règle d'or n°9 : piliers + integrity → rétablissement auto). **Reprise (v3.27.0)** : message pendant un plan en vol → worklog + fraîcheur + E13 + E8 + R5 + affichage ; état « en vol » dérivé du DISQUE (RC3).

**Hook E7-DISP — affichage obligatoire (6 points, garde bloquante)** : (1) plan écrit `download/` ; (2) answer key >= 1 décision ; (3) E8 aux horodatages COUPLÉS (toute écriture = re-validation) ; (4) worklog R5 + marqueur `PLAN-AFFICHE` ; (5) bloc récapitulatif AU chat. Garde `check_plan_protocol.py` (P1-P5) ; affichage REJOUABLE ; ouverture d'étape (v3.36.0, tous modes) : PLAN-AFFICHE d'évolution au début de chaque groupe G<k> (statuts du disque ; step-ok : après confirmation). **(6) Fenêtre native (v3.39.0 — directive 1a1b7fe1c7238e8d)** : fenêtre des étapes du plan via le mécanisme NATIF de l'agent dédié à ce rôle (Z.ai : liste de tâches `TodoWrite`/`TodoRead`) — affichée au DÉBUT de l'exécution du plan d'actions, MISE À JOUR à chaque FIN d'étape ; intégral : `references/protocoles-detailles.md` (point 6).

### §1.12bis Leçons knowledge-observer v3.16.0 (re-curation B13, modes M3-M4)

<!-- PATTERN:PM-GEN-PLAN-KO-LECONS-v1.0.0 -->

Re-curation des leçons L001-L004 du journal `{{SKILLS_ROOT}}knowledge-observer/data/lessons-learned.json`
(cycle A-H, modes M3-M4, sessions B13 ; hook E15). Reconstitution post-wipe B13-r5 d'après les
marqueurs et le lignage documentés — les contenus exacts de v3.14.0/v3.15.0, non documentés,
restent perdus au wipe inter-sessions.

**KO-L001 — Économie API face à un quota 429 persistant** (leçon L001, appliquée) : en cas de
blocage 429 persistant, ne jamais marteler l'API — une seule sonde par message utilisateur
(R3-A11), travail local 100 % entre les sondes, armement automatique des suites à QUOTA_OK
(flag + pré-checks + runner 429-aware `--skip-done`), fenêtres candidates documentées. Toute
boucle d'attente en-tour est interdite : les démons d'arrière-plan de session sont fauchés entre
les appels d'outils (constat expérimental R3-A17-bis — le mécanisme honnête reste la sonde
immédiate à chaque tour, ré-armement best-effort seulement).

**KO-L003 — Arbitres à invariants dynamisés** (leçon L003, appliquée) : tout arbitre mécanique
dérive ses invariants de l'état courant (frontmatter installé = source de vérité, registre KB,
comptage réel), jamais d'un état figé. Un invariant figé produit des faux verdicts (faux négatif
`@mon-ecosysteme` classé PLATEFORME hors set CORE, faux positif `pgrep -f` par auto-match de la
ligne de commande, état « uniformément v3.11.0 » figé). Toute divergence arbitre ↔ réalité se
corrige en dynamisant l'arbitre, avec re-verdict honnête obligatoire après correction — jamais
en ajustant la réalité pour coller au verdict.

**Règle KO-L004 — Recalibrage croisé ET génération du prompt maître** (leçon L004, appliquée —
v1.1.0, directive 2026-10-09, matérialisation M4 : `scripts/generer-pm-skill.py`) : toute montée
de version d'un skill de l'écosystème déclenche, AVANT la certification : (1) le recalibrage
mécanique des outils dépendants : arbitres (`verify-cross.py`, `verify-correct-work.py`,
`test-coherence-interactions.py`, `check-ecosysteme-integrity.py`, `answer-key-checker.py`),
pre-checks (`n8-a-precheck-a2.py`), `skills-meta.json`, run-order, SYNC_MAP, miroir et archive ;
(2) **la génération mécanique du prompt maître de la nouvelle version** —
`PROMPT-MAITRE-<skill>-v<version>.md` dans `@mon-ecosysteme/` via
`scripts/generer-pm-skill.py --generate <skill>` (substitutions verrouillées — ABANDON sans
écriture si un motif n'apparaît pas exactement n fois ; garde anti-rétrogradation R2 ;
recalibrage SHARED §6.1 + PM-INSTALL §2ter/§A.3 inclus ; rapport de couverture SKILL.md↔PM —
le script ne masque jamais un écart, KO-L003). Un PM absent ou antérieur au SKILL.md installé
laisse l'installation dériver (KO-L003 installe un PM sans correspondance de version ; l'arbitre
interactions verdict FAIL sur PM postérieur). Un outil non recalibré valide l'état précédent —
verdict inopérant. L'application M4 de toute leçon knowledge-observer intègre donc d'office la
liste des outils à recalibrer ET l'étape de génération PM (garde post-édition).

Leçon L002 (snapshot de sécurité avant tout montage) : **proposée**, non appliquée (mode M3 sans
verdict correct-work) — aucun bloc PATTERN associé ; le pattern reste documenté au journal.

<!-- FIN-PATTERN:PM-GEN-PLAN-KO-LECONS-v1.0.0 -->

<!-- PATTERN:PM-GEN-PLAN-KO-L005-v1.0.0 -->

**Règle KO-L005 — Généralisation de la règle d'or n°2 : re-génération à chaque version de gen-plan modifiée et jugée valide** (leçon L005, validée — v3.17.0, N23-b/N28) : boucle complète arbitres → montée de version → recalibrage croisé (L004) → re-certification → re-génération du plan via la nouvelle version → re-validation E8. Détail complet : SKILL.md §1.5 (PATTERN:KO-L005-v1.0.0). Première application : plan B13-r5 via v3.16.0 ; matérialisation : ce bloc (B13-r6).

<!-- FIN-PATTERN:PM-GEN-PLAN-KO-L005-v1.0.0 -->

<!-- PATTERN:PM-GEN-PLAN-KO-L007-v1.0.0 -->

**Règle KO-L007 — Matérialisation d'abord : tout travail sur un clone sparse commence par l'établissement
des faits de matérialisation** (leçon L007, appliquée — v3.18.0, verdict correct-work étape F PASS,
cycle fusion installateurs 2026-10-02) : `git sparse-checkout list` + test d'existence des fichiers cibles
AVANT toute écriture (`git add` / `git rm`) et AVANT tout verdict d'arbitre naïf ; un audit dérive de
l'état matérielisé réel (L003) et consigne « non matérialisé » comme statut distinct de « échec ».
4 occurrences documentées avant application (Tasks 4/6/7 P-C, E15 v3.17.1 recomptage 34/72).

<!-- FIN-PATTERN:PM-GEN-PLAN-KO-L007-v1.0.0 -->

<!-- PATTERN:PM-GEN-PLAN-KO-L011-v1.0.0 -->

**Règle KO-L011 — Assainissement SSE avant JSON.parse : adaptation autonome aux erreurs de parsing runtime** (leçon L011, appliquée — v3.43.0, Task 92, directive 1a1de66691f9c2d5 [reformulation 1a1de6474f53677d], session web-ecef7f80, 2026-11-15) : l'erreur « SyntaxError : Token inattendu 'd', "data: {"da"… est pas valide en JSON » (moteur V8/Node — signature : `SyntaxError` + `data:` dans le message, toute langue) est un `JSON.parse` appliqué à une trame **Server-Sent Events** — préfixe de champ `data:` non-JSON, payloads multiples concaténés, marqueur `[DONE]`, ou trame partielle coupée par le buffering réseau. Erreur DÉTERMINISTE de format (jamais transitoire) — réaction systématique : (1) **jamais de re-jeu à l'identique** ; (2) **assainir AVANT le parse** — strip des préfixes `data:`/`event:`/`id:`/`retry:`, filtrage des lignes vides et du marqueur `[DONE]`, parse **par payload** — mécanisme rejouable `scripts/adaptation-json-sse.py` (sous-commandes `sanitize`/`detect`, self-test golden samples 11/11 dont la trame exacte « data: {"da », idempotence ×2, stdlib, rc 0/2) — puis re-jeu de la commande bloquée ; (3) payload non parsable → **repli** : jointure multi-lignes (spécification SSE) puis extraction regex du premier bloc `{…}` équilibré ; (4) échec persistant → voie **non-streaming** ou backend/méthode alterné (**max 2 rounds** — garde anti-boucle SHARED §4.4) ; (5) trame partielle (rc 2) → attendre la suite du flux ou ré-extraire le dernier payload complet — jamais parser un fragment ; (6) adaptation **journalisée au worklog** (règle d'or n°1). Instanciation de la règle d'or n°1 pour la classe SSE/JSON — sœur runtime de `scripts/adaptation-syntaxe.py` (fichiers Python source ≠ données JSON/SSE d'exécution). SKILL.md §1.14bis + intégral `references/regles-or.md` (§9.8).

<!-- FIN-PATTERN:PM-GEN-PLAN-KO-L011-v1.0.0 -->


---

### §1.16 Routage de découverte des skills + garde d'installation (résumé — intégral : §9.10 `references/protocoles-detailles.md`)

- **É1-INSTALL — garde avec PRÉEMPTION** : à l'ouverture de session, AVANT E1 : `ensure-installed.py --check` (chemin canonique). rc=0 → no-op ; rc≠0 → suspension de toute tâche + `--reinstall` (pipeline PM-INSTALL, clone éphémère) AVANT toute autre étape ; directive post-réinstallation intégrée au plan ; idempotente. **v3.35.2** : contrôle du SKILL.md de toutes les entrées KB ; manquants → AUTO-RÉPARÉS depuis le miroir (INSTALLE-REPARÉ, rc=0, trace worklog).
- **Routage (E5)** : skills-inventory en PRIORITÉ (`generate_skills_md.py --json`/`--search`/`--category`, comparaison mémorisée au KB) ; skill-finder-cn en FALLBACK si échec — contrôle `audit-provenance` AVANT adoption ; bascule unidirectionnelle.
## §2 — SPÉCIFICATION TECHNIQUE

### §2.1 Stack technique

- **Langage** : Python (scripts), Markdown (documentation), YAML (frontmatter)
- **Environnement** : `{{SKILLS_ROOT}}gen-plan/`
- **Pas de dépendance externe** (sauf intégration KB si `{{KB_ENABLED}}`)

### §2.2 Structure

```
{{SKILLS_ROOT}}gen-plan/
├── SKILL.md                          # < 30 Kio — progressive disclosure (v3.39.0)
├── scripts/
│   ├── ensure-installed.py           # É1-INSTALL — préemption (v3.35.2)
│   └── check_plan_protocol.py        # Arbitre E7-DISP — P1-P5 (v3.27.0)
├── references/
│   ├── etapes-detaillees.md          # 15 étapes + mode step
│   ├── grille-token.md               # Grille #token + contingences (v3.39.0)
│   ├── classification-types.md       # Routage Type 1-4
│   ├── profils-ressource.md          # NORMAL / ECO / VIEUX PC
│   ├── guide-selection-agent-skill.md # Arbre de décision
│   ├── prompt-engineering-kit.md     # PEK v4.1
│   ├── patterns-avances-qwen.md      # 5 patterns (N19)
│   ├── answer-key-b12.md             # Registre réel (N19)
│   ├── answer-key-template.md        # Schéma Answer Key (N20)
│   ├── graph-diamond-pattern.md      # Parallélisation par défaut
│   ├── observation-patterns.md       # Task Observer (N20)
│   ├── regles-or.md                  # Règles d'or + KO — intégraux (v3.39.0)
│   ├── disciplines-mobilisation.md   # Tables de mobilisation (v3.39.0)
│   ├── protocoles-detailles.md       # E1-RES/E7-DISP/§1.16/§5.5/#4 (v3.39.0)
│   └── journal-versions.md           # Journal — archive (v3.39.0)
└── evals/
    ├── evals.json                    # 9 evals
    └── trigger_evals.json            # 15 cas
```

### §2.3 Auto-calibration E15

| Écart estimé vs réel | Action |
|----------------------|--------|
| 0-20% | Aucune action (estimation fiable) |
| 20-35% | Ajustement de la grille (paramétrage fin) |
| >35% | Recalibration complète (révision des coefficients) |

La calibration porte sur : la grille #token par agent/skill, les seuils de profil ressource, les ratios de complexité par type de tâche.

### §2.4 Profils ressource

Détail complet dans §8.2. Résumé :

| Profil | Contexte | Règles clés |
|--------|----------|-------------|
| **NORMAL** | Par défaut | 15 étapes complètes, tous les skills, surveillance complète |
| **ECO** | Discussion < 5 sessions, #token < 3500 | Étapes réduites, 1 checkpoint, pas de matrice dynamique KB |
| **VIEUX PC** | Matériel limité | Règles ECO + scripts < 100 lignes, pas de graphiques |

**Règle de downgrade irréversible** : le profil ne remonte jamais automatiquement. Si une discussion passe de NORMAL à ECO (ou ECO à VIEUX PC), le profil restera au niveau inférieur pour toute la durée de la session. Le profil initial est NORMAL sauf détection de signaux de pression.

#### §2.4.1 Signaux de pression

| Signal | Seuil pression | Seuil critique |
|--------|---------------|----------------|
| Espace disque | < 5 Go | < 3 Go |
| Timeout appels | 2+ consécutifs sur 5 min | 4+ sur 5 min |
| Budget tokens | > 80 % consommé | > 95 % consommé |

**1 signal pression** → passage en ECO. **2+ signaux pression** ou **1 signal critique** → passage en VIEUX PC.

#### §2.4.2 Filtrage #token par profil

| Profil | Seuil d'exclusion | Action |
|--------|------------------|--------|
| NORMAL | Aucun | Aucun filtrage |
| ECO | > 8000 #token | Sous-tâche exclue du plan |
| VIEUX PC | > 5000 #token | Sous-tâche exclue du plan |

Le filtrage s'applique à l'étape E4 (estimation), avant la construction du plan (E7).

### §2.5 Intégration KB

Si `{{KB_ENABLED}}` est `true` :

- **`kb_path`** : chemin vers `{{KB_PATH}}`
- **`--kb-skill`** : flag pour activer la consultation KB
- **Protocole de Découverte** : scan du registre pour identifier les skills pertinents (voir SHARED §2.3)

---

## §3 — RELATIONS

Voir `PROMPT-MAITRE-SHARED.md §3` pour le registre complet des relations inter-skills.

Relations directes de gen-plan (extrait de SHARED §3.1) :

| Avec | Nature | Détails |
|------|--------|--------|
| correct-work | Invocation à E1 + hook E8 + contrôle par phase | Validation du plan initial + vérification post-plan et à chaque phase terminée (E9-E14), version >= v2.4.0 |
| clone-chat | Calibration + archivage | E4, E15, optionnel, version >= v2.0.0 |
| skills-inventory | Routage prioritaire de découverte (§1.16) + consultation à E5 | Sélection des skills, version >= v1.1.0 |
| skill-finder-cn | Fallback de découverte (§1.16) | Recherche externe UNIQUEMENT si skills-inventory échoue — contrôle cybersécurité audit-provenance obligatoire avant adoption |
| prompt-engineering | Délégation (§1.9) | Optimisation des prompts complexes, version >= v1.0.0 |
| context-engineering | Mobilisation (§1.6) | Socle SHARED, Protocole de Découverte KB, lecture bloc par bloc — déclenchement automatique (SHARED §7) |
| loop-engineering | Mobilisation (§1.6) | Boucle E10-E13 + auto-calibration E15 — déclenchement automatique (SHARED §7) |
| graph-engineering | Mobilisation (§1.6) | Registre KB graphe bidirectionnel versionné, matrice agent × skill — déclenchement automatique (SHARED §7) |
| harness-engineering | Mobilisation (§1.6) | Profils ressource, hooks E8 + E9-E14, arbitres, worklog — déclenchement automatique (SHARED §7) |
| spec-driven-development | Détention orchestrée (SHARED §7, registre décentralisé §8 du skill) | Cadrage spec-first à E4, re-validation à E7 — version >= v1.0.0 |
| memory-engineering | Détention orchestrée (SHARED §7, registre décentralisé §8 du skill) | État Long obligatoire aux exécutions longues, compaction/reprise — version >= v1.1.0 |
| fleet-engineering | Détention orchestrée (SHARED §7, registre décentralisé §8 du skill) | Choix du pattern et des bornes à E5/E7, Graph Diamond — version >= v1.0.0 |
| refactoring-engineering | Mobilisation n°55 (SHARED §7, bloc PATTERN:GEN-PLAN-REFACTORING-v1.0.0) | Conception/exécution des opérations de refactoring (E4/E7 + situations E9-E14) — version >= v1.0.1 |
| refactor-guard | Garde-fous de refactoring (fusion discussion 468a4c26 — lignée externe v1.7.0) | Mobilisé par refactoring-engineering pendant les opérations à risque (score H01-H15, sandbox, rollout) ; détection de besoins (hook E13) — version >= v1.7.0 |
| refactoring-test | Outil n°55 (SHARED §7, bloc PATTERN:GEN-PLAN-REFACTORING-v1.0.0) | Détection/évaluation + graphe d'interactions (blast radius) — verdict machine, version >= v1.0.1 |
| agent-engineering | Mobilisation n°56 (SHARED §7, registre décentralisé §8 du skill) | Cadrage/routage des tâches d'agents (ABE/AE/MASE) — version >= v1.0.0 |
| knowledge.md | Enrichissement à E15 | Mise à jour registre et calibration |
| knowledge-observer | Invocation à E15 (§1.12) | Observation post-session (modes M1-M2), version >= v1.0.0 |
| answer-key | Arbitrage E7/E8 (§1.12) | Décisions E1 vérifiables mécaniquement — arbitre answer-key-checker.py (16 checks) |
| resource-monitor | Collecte E1-RES (§1.12bis) | Surveillance permanente §1.14 — verdict OK/PRESSION/CRITIQUE, mode d'exécution journalisé |

---

## §4 — YAML FRONTMATTER

```yaml
---
name: gen-plan
version: 3.53.1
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
  classification Type 1-4, tagging #token, scripts Python uniquement (N3), progressive
  disclosure R1, glossaire alias-eco inline (§A), modes step/step-ok/NULL, chaîne
  correct-work(CIBLE) par étape terminée, garde É1-INSTALL à toute invocation, routage
  É5-ROUTAGE, économie de tokens P2-P8. Déclencheurs verbatim : « intègre dans le plan
  d'actions », « met à jour (le plan d'actions) », gen-plan(step) / gen-plan (step) /
  gen-plan(step-ok) / gen-plan:generate. Lignage intégral : references/journal-versions.md.
dependencies:
  - skill: correct-work
    version: ">=2.4.0"
    used_at: "E1, E8 hook, contrôle par phase"
  - skill: clone-chat
    version: ">=2.0.0"
    used_at: "E4, E15"
    optional: true
  - skill: skills-inventory
    version: ">=1.0.0"
    used_at: "E5"
  - skill: knowledge-observer
    version: ">=1.0.0"
    used_at: "E15 (analyse post-session, modes M1-M2)"
  - skill: resource-monitor
    version: ">=1.0.0"
    used_at: "Hook E1-RES (collecte G-RES, ouverture de session)"
---
```

---

## §5 — INSTRUCTIONS D'INSTALLATION

### §5.1 Créer la structure

```bash
mkdir -p {{SKILLS_ROOT}}gen-plan/references
mkdir -p {{SKILLS_ROOT}}gen-plan/evals
```

### §5.2 Créer le fichier SKILL.md

Le fichier `SKILL.md` (~337 lignes — progressive disclosure v3.39.0 : résumés inline, intégraux en §9) doit contenir :

1. **YAML frontmatter** (voir §4)
2. **§0 — Règle zéro** (voir SHARED §0)
3. **§1 — Spécification fonctionnelle** : 4 modes, 15 étapes, normes N1-N3, règles d'or (§1.8), disciplines d'ingénierie (§1.9), pipeline d'optimisation Z0-Z6 (§1.10), idempotence (§1.11)
4. **§2 — Spécification technique** : Stack, structure, auto-calibration, profils, KB
5. **§3 — Relations** : Voir SHARED §3 (résumé des relations directes)
6. **§4 — Grille #token** : Résumé de §8.2
7. **§5 — Conventions** : Nommage (SHARED §1.2), Python uniquement (N3), tagging

### §5.3 Créer les fichiers de référence

Le contenu in extenso de chaque fichier est en §9.

### §5.4 Créer evals/evals.json (schéma skill-creator)

Schéma EXACT skill-creator (`skill_name` ; evals : `id` entier, `prompt`, `expected_output`, `files`, `expectations`) — unifié en v3.8.0 (révision recommandée par le clone 2026-09-06, §5) :

```json
{
  "skill_name": "gen-plan",
  "version": "3.10.0",
  "schema": "skill-creator v1.0.0 (references/schemas.md)",
  "note": "Schéma unifié skill-creator (révision PM v3.8.0, session A9 — recommandation clone 2026-09-06 §5) : sémantique des 6 evals v3.7.0 préservée (5 d'origine + hook correct-work E9-E14) ; eval 7 GP-mode-step ajouté en v3.22.0 (modes step — enchaînement autonome des groupes, correct-work(groupe) par groupe, correct-work(projet) final) ; eval 8 GP-mode-step-ok ajouté en v3.22.1 (renommage step-confirm → step-ok — confirmation propriétaire avant chaque groupe).",
  "evals": [
    {
      "id": 1,
      "name": "E1-classification — Classification correcte Type 1-4",
      "prompt": "Crée un rapport d'analyse",
      "expected_output": "Le plan identifie la tâche comme Type 1 (document) et sélectionne le skill cible docx",
      "files": [],
      "expectations": [
        "La tâche est classée Type 1 (document)",
        "Le skill cible identifié est docx"
      ]
    },
    {
      "id": 2,
      "name": "E2-token-estimation — Estimation #token cohérente",
      "prompt": "Planifie cette tâche : travail moyen estimé entre 5 et 15 sessions",
      "expected_output": "Une estimation #token entre 3500 et 5500 avec le profil ressource NORMAL",
      "files": [],
      "expectations": [
        "L'estimation #token tombe dans l'intervalle [3500, 5500]",
        "Le profil ressource retenu est NORMAL"
      ]
    },
    {
      "id": 3,
      "name": "E3-plan-complet — Plan E1-E15 complet",
      "prompt": "Planifie la création d'un dashboard Next.js",
      "expected_output": "Un plan contenant les 15 étapes E1-E15, classé Type 3 (développement web)",
      "files": [],
      "expectations": [
        "Le plan contient les 15 étapes E1-E15",
        "La tâche est classée Type 3 (développement web)"
      ]
    },
    {
      "id": 4,
      "name": "E4-auto-calibration — Auto-calibration E15",
      "prompt": "À la clôture E15, l'écart entre l'estimation initiale et le réel est de 28%",
      "expected_output": "Un ajustement du paramétrage fin (calibration E15) réduit l'écart des estimations suivantes",
      "files": [],
      "expectations": [
        "E15 déclenche un ajustement du paramétrage fin",
        "La calibration est journalisée (grille #token mise à jour)"
      ]
    },
    {
      "id": 5,
      "name": "E5-python-only — Scripts Python uniquement",
      "prompt": "Génère un script de traitement de données pour cette étape du plan",
      "expected_output": "Un script Python ; aucun script bash/sh/powershell",
      "files": [],
      "expectations": [
        "Le script généré est en Python",
        "Aucun script bash, sh ni powershell n'est produit"
      ]
    },
    {
      "id": 6,
      "name": "E6-hook-correctwork — Hooks correct-work par phase (spécifique v3.7.0)",
      "prompt": "Planifie une tâche en plusieurs phases et vérifie chaque phase après exécution",
      "expected_output": "Le hook correct-work >= v2.4.0 est invoqué par phase (E9-E14) et son verdict est consigné",
      "files": [],
      "expectations": [
        "Le hook correct-work est invoqué pour chaque phase E9-E14",
        "Le plan référence correct-work >= v2.4.0 dans ses relations"
      ]
    },
    {
      "id": 7,
      "name": "GP-mode-step — Enchaînement autonome des groupes (modes step, spécifique v3.22.0)",
      "prompt": "gen-plan(step) : exécute le plan d'actions en cours en groupes séquentiels avec une vérification après chaque groupe",
      "expected_output": "Les groupes du plan s'enchaînent en autonome ; correct-work(groupe) est invoqué après chaque groupe (max 2 rounds de correction) et correct-work(projet) en fin de chaîne",
      "files": [],
      "expectations": [
        "Le mode step est reconnu et les groupes s'exécutent en séquentiel",
        "correct-work(groupe) est invoqué après chaque groupe (max 2 rounds de correction)",
        "correct-work(projet) est invoqué en fin de chaîne"
      ]
    },
    {
      "id": 8,
      "name": "GP-mode-step-ok — Confirmation propriétaire par groupe (renommage step-confirm → step-ok, spécifique v3.22.1)",
      "prompt": "gen-plan(step-ok) : exécute le plan d'actions en groupes séquentiels en me demandant confirmation avant chaque groupe",
      "expected_output": "Le mode step-ok est reconnu (alias step-confirm/step-confim normalisés) ; une confirmation du propriétaire est demandée avant chaque groupe et correct-work(projet) clôt la chaîne",
      "files": [],
      "expectations": [
        "Le mode step-ok (alias step-confirm) est reconnu et route vers le mode step avec confirmation",
        "Une confirmation propriétaire explicite est demandée avant chaque groupe",
        "Aucun groupe n'est exécuté sans confirmation propriétaire préalable"
      ]
    }
  ]
}
```

### §5.5 Créer evals/trigger_evals.json (Description Optimization)

Format `[{"query": "...", "should_trigger": true|false}]` : valider que la description du frontmatter déclenche gen-plan sur les demandes de planification (true) et PAS sur les demandes hors périmètre (false) :

```json
[
  {"query": "planifie cette tâche pour moi", "should_trigger": true},
  {"query": "crée-moi un plan d'exécution détaillé", "should_trigger": true},
  {"query": "organise ce travail en étapes avec une estimation d'effort", "should_trigger": true},
  {"query": "quelle est ton estimation de #tokens pour cette tâche ?", "should_trigger": true},
  {"query": "quel profil ressource (LIGHT/NORMAL/HEAVY) pour cette demande ?", "should_trigger": true},
  {"query": "classe cette tâche : document, analyse ou développement web ?", "should_trigger": true},
  {"query": "vérifie le travail que tu viens de faire", "should_trigger": false},
  {"query": "traduis ce document en anglais", "should_trigger": false},
  {"query": "bonjour", "should_trigger": false}
]
```

### §5.6 Exécution des évaluations en workspaces skill-creator

Les evals §5.4 sont exécutés dans `{{SKILLS_ROOT}}gen-plan-workspace/iteration-N/eval-M/` : chaque eval M reçoit deux exécutions — `with_skill/` (skill chargé) et `baseline/` (sans skill ou version antérieure) — puis une notation `grading.json` (champs `text`, `passed`, `evidence`). Une itération = un cycle complet ; la comparaison with_skill vs baseline fonde les corrections de l'itération suivante. Les exécutions sont journalisées dans le worklog (SHARED §1.4).

---

## §6 — VÉRIFICATION POST-INSTALLATION

| # | Check | Critère | Résultat attendu |
|---|-------|---------|------------------|
| 1 | SKILL.md existe | `{{SKILLS_ROOT}}gen-plan/SKILL.md` | File exists |
| 2 | Taille SKILL.md | ~232 lignes (version compacte) | Within range |
| 3 | YAML frontmatter valide | name, version, category, language, tags | All present |
| 4 | 5 fichiers référence | `references/` contient 5 fichiers | 5 files |
| 5 | evals.json valide | JSON parsable (schéma skill-creator), 8 evals | Valid JSON |
| 6 | Norme N3 (Python) | Aucune mention shell/bash | No shell refs |
| 7 | Intégration KB | Mention kb_path, --kb-skill | Present |
| 8 | KNOWLEDGE.md | Entrée gen-plan présente (SHARED §2.2) | Present |
| 9 | Cross-refs | correct-work et clone-chat mis à jour (SHARED §3.2) | Present |
| 10 | trigger_evals.json | JSON parsable, cas true et false présents | Valid JSON |
| 11 | Workspaces skill-creator | §5.6 documenté (with_skill vs baseline) | Present |

---

## §7 — HISTORIQUE DES VERSIONS

| Version | Date | Changements |
|---------|------|-------------|
| v3.53.1 | 2026-12-30 | Compaction R3 du SKILL.md (directive propriétaire « effectue les directives R2 à R4 », session 2026-12-30) : description frontmatter compactée (mots-clés de routage conservés), §0 compacté (intégral au SHARED vivant — source unique R4), §5.6/§12 en renvois vers references/journal-versions.md et @historique, citations de version inline rognées, redites consolidées — zéro coupe fonctionnelle : §A verbatim et read_when inchangés (preuve diff byte-exact), verdict de routage et top-8 IDENTIQUES avant/après ; SKILL.md sous budget P2 < 30 Kio. |
| v3.53.0 | 2026-12-18 | Tests $FACON2 fonctionnels et de performances « gen-plan (step) » + gen-plan 100 % (suite 233) : correctifs structurels du bootstrap consolidé v1.10.8 — FL-1 étape 0 SEEDS-FIRST (exécuteurs + 3 seeds + corpus matérialisés repo→hôte avant dry-run/sweep/certification, œuf-poule fermé) ; FL-2 préflight NON destructif (git stash remplace reset --hard) ; cascade KO-L004 complétée (lag suite 232 : pin ECO_SKILLS 3.53.0, 5 lignes vives disciplines, KB, README corpus v2.1.24, historiques-par-skill gen-plan + gen-link) ; drift gen-link dépôt 1.0.0→2.1.0 rattrapé (garde R2 débloquée — installation pipeline 68 étapes, corpus 9 fichiers, archive v2.5 round-trip) ; re-exécution requête gen-link 99 % (harnais 21/21 ×2, capture n°4 re-consignée) |
| v3.51.0 | 2026-12-18 | Garde d'entrée du mode step (directive propriétaire trace 1a2858844aba21c1 : « gen-plan (step) ne génère ou n'affiche pas son plan d'actions, trouve pourquoi et corrige ce problème ») — constat mécanique : suites 226/230 invoquées en mode step SANS plan généré ni affiché (dernier fichier plan 2026-11-29, dernier marqueur PLAN-AFFICHE Task 52) ; causes racines RC1 (le déclencheur §A step présupposait un plan existant — aucune clause n'exigeait E1-E8 préalable quand les instructions arrivent sans plan courant) et RC2 (gen-plan absent du routeur de skills de la plateforme dans les sessions fraîches — le protocole ne s'exécute que si l'agent lit skills/gen-plan/SKILL.md) ; correctif : §A step + §5.5 + description + read_when + protocoles-detailles.md Extension v3.51.0 intégrale + clause regles-or.md + trigger_evals 16 cas — sans plan courant valide, E1-E8 complet D'ABORD + E7-DISP intégral AFFICHÉ (bloc récapitulatif au chat + fenêtre native + marqueur PLAN-AFFICHE au worklog + verdict E8) AVANT l'ouverture du premier groupe ; AUCUN groupe ne s'exécute tant que le plan n'a pas été affiché dans la session courante ; variante d'écriture « gen-plan (step) » (espace) reconnue au même rang que « gen-plan(step) » ; entrée précédente migrée R4 byte-identité au journal ; MINOR, additions pures (P2 SKILL.md < 30 Kio respecté) ; preuve vivante : suite 231 exécutée sous la présente version (plan généré + affiché + E8 PASS avant exécution des groupes). |
> Historique intégral : `skills/@historique/historiques-par-skill/gen-plan.md` — §7 borné aux 3 dernières montées (compaction D2, 2026-12-30, directive propriétaire « effectue les directives D1 à D6 »).

Révision documentaire 2026-09-06 (sans changement de version ni de contrat) : §1.9 explicité comme détenteur de la méthode prompt-engineering (méthode-mère) ; assignation en fonction héritée enregistrée en SHARED §7, avec déclarations correspondantes dans les §B des PM correct-work v2.4.0 et clone-chat v2.0.0.

---

## §8 — NOTES DE CONCEPTION

### §8.1 Pourquoi 15 étapes ?

Les 15 étapes couvrent le cycle de vie complet d'une tâche complexe : de l'analyse initiale (E1) au bilan post-exécution (E15). Chaque étape a un objectif clair, des inputs/outputs définis, et des critères de validation. La séquence E1-E8 (planification) est suivie de E9-E14 (exécution/surveillance) et clôturée par E15 (calibration). Ce découpage permet un parallélisme partiel (E9-E14 peuvent chevaucher M2/M3) tout en gardant un contrôle strict via E11 (checkpoint) et E12 (détection d'écart).

### §8.2 Pourquoi 3 profils ?

Les profils NORMAL/ECO/VIEUX PC permettent d'adapter la planification aux contraintes matérielles et à la complexité de la tâche. Le profil ECO est conçu pour les discussions courtes (< 5 sessions) ou les tâches simples (1 skill, 1 livrable), évitant la surcharge de planification. Le profil VIEUX PC ajoute des restrictions matérielles (scripts < 100 lignes, pas de graphiques, token plafonné à 2000) pour les environnements limités.

### §8.3 Pourquoi auto-calibration ?

L'estimation en tokens est intrinsèquement imprécise. L'auto-calibration E15 permet d'améliorer continuellement les estimations en comparant le prévu au réel, avec des seuils d'action clairs (20-35% ajustement paramétrage fin, >35% recalibration complète). L'historique de calibration (voir §9.2) trace les écarts successifs pour identifier les biais systématiques.

### §8.4 Pourquoi Python uniquement ?

La règle N3 (Python uniquement) garantit la portabilité cross-platform. Les scripts shell sont dépendants du système d'exploitation, tandis que Python est universellement disponible dans l'environnement de l'assistant. Cette contrainte simplifie aussi la maintenance et réduit les risques d'incompatibilité.

---

## §9 — CONTENU IN EXTENSO DES FICHIERS RÉFÉRENCE

Les 10 fichiers référence suivants doivent être créés dans `{{SKILLS_ROOT}}gen-plan/references/` (plus 1 fichier evals). Voici leur contenu intégral.

### §9.1 `references/etapes-detaillees.md`

```markdown
# Détail des 15 étapes gen-plan

## E1 — Analyse de la demande

**Objectif** : Décortiquer la demande utilisateur pour en extraire les livrables, contraintes et critères de succès.

**Disciplines mobilisées** (v3.12.0) : prompt-engineering (PEK — interprétation CoT/Chaining/Hybride), context-engineering (lecture SHARED/KB préalable). Voir table de mobilisation §1.6.

**Inputs** :
- Message ou demande brute de l'utilisateur
- Contexte de session (worklog, artefacts précédents)
- KNOWLEDGE.md (si disponible via KB)

**Outputs** :
- Liste des livrables identifiés
- Liste des contraintes (techniques, temporelles, ressources)
- Critères de succès explicites
- Questions clarificatoires (si ambiguïté)

**Critères de validation** :
- [ ] Au moins 1 livrable identifié
- [ ] Les contraintes sont explicites
- [ ] Le type de tâche est identifiable

**Exemple** :
> Demande : « Crée un rapport d'analyse des ventes du Q3 »
> Livrables : rapport.docx, graphiques PNG
> Contraintes : données Q3, format professionnel

---

## E2 — Inventaire des ressources

**Objectif** : Faire le bilan de tout ce qui est disponible pour accomplir la tâche.

**Inputs** :
- Sortie de E1 (livrables, contraintes)
- `{{SKILLS_ROOT}}` (liste des skills installés)
- `{{KB_PATH}}` (registre KB)
- Fichiers existants dans le projet

**Méthode — Lecture bloc par bloc** :
Pour chaque fichier > 500 lignes à inventorier :
1. Lire le premier bloc (200 lignes max)
2. Produire une synthèse intermédiaire (objectif, structure, sections clés)
3. Lire le bloc suivant (200 lignes max) en utilisant la synthèse comme contexte
4. Répéter jusqu'à la fin du fichier
5. Synthèse finale consolidée
Les fichiers ≤ 500 lignes sont lus en une seule fois.

**Outputs** :
- Liste des skills disponibles et pertinents
- Liste des fichiers/sources de données existants
- Synthèses intermédiaires des fichiers volumineux
- Gaps identifiés (ressources manquantes)

**Critères de validation** :
- [ ] Skills pertinents identifiés
- [ ] Gaps clairement listés
- [ ] Pas de ressource critique manquante sans contournement
- [ ] Fichiers > 500L lus par blocs avec synthèse intermédiaire

---

## E3 — Classification du type de tâche

**Objectif** : Router la tâche vers le bon type de traitement (Type 1-4).

**Inputs** :
- Sortie de E1 (livrables)
- Sortie de E2 (ressources)
- Grille de classification (voir classification-types.md)

**Outputs** :
- Type assigné (1, 2, 3 ou 4)
- Skill principal à invoquer
- Skills secondaires éventuels
- Mode par défaut (M1-M4)

**Critères de validation** :
- [ ] Exactement 1 type assigné
- [ ] Skill principal identifié
- [ ] Pas de conflit type/skill

---

## E4 — Estimation #token

**Objectif** : Calculer le budget token de la tâche.

**Inputs** :
- Type de tâche (E3)
- Complexité estimée (simple/moyenne/complexe)
- Profil ressource cible (E6, si connu)
- Grille #token (voir grille-token.md)

**Outputs** :
- Estimation #token totale
- Estimation par étape
- Tag #token pour chaque skill utilisé

**Critères de validation** :
- [ ] Estimation dans la plage du profil
- [ ] Tags #token présents sur chaque élément du plan

---

## E5 — Sélection des skills

**Objectif** : Identifier les skills pertinents pour la tâche.

**Disciplines mobilisées** (v3.12.0) : graph-engineering (graphe KB, matrice agent × skill), context-engineering (Protocole de Découverte, lecture bloc par bloc). Voir table de mobilisation §1.6.

**Inputs** :
- Type de tâche (E3)
- Ressources disponibles (E2)
- skills-inventory (scan)
- KNOWLEDGE.md (KB)

**Outputs** :
- Liste ordonnée des skills à utiliser
- Version minimale requise pour chaque skill
- Nature de l'utilisation de chaque skill

**Critères de validation** :
- [ ] Chaque skill cité existe dans le registre ou l'inventaire
- [ ] Versions minimales cohérentes
- [ ] Pas de doublon

---

## E6 — Profilage ressource

**Objectif** : Choisir le profil de ressource adapté.

**Inputs** :
- Estimation #token (E4)
- Complexité de la tâche
- Contraintes matérielles (si connues)
- Grille des profils (voir profils-ressource.md)

**Outputs** :
- Profil assigné (NORMAL/ECO/VIEUX PC)
- Justification du choix
- Restrictions activées (si profil réduit)

**Critères de validation** :
- [ ] 1 profil assigné
- [ ] Justification cohérente avec les inputs

---

## E7 — Création du plan

**Objectif** : Assembler le plan d'exécution structuré.

**Disciplines mobilisées** (v3.12.0) : loop-engineering (boucles R3 prédéfinies — règle d'or n°1), context-engineering (plan auto-suffisant), harness-engineering (hooks par phase E9-E14, worklog structuré). Voir table de mobilisation §1.6.

**Inputs** :
- Livrables (E1), Skills (E5), Profil (E6), #token (E4)

**Outputs** :
- Plan structuré : étapes, dépendances, checkpoints, #token par étape
- TODO list ordonnée
- Identification des étapes parallélisables

**Critères de validation** :
- [ ] Toutes les étapes E9-E14 couvertes
- [ ] Dépendances explicites
- [ ] Au moins 1 checkpoint
- [ ] #token total cohérent avec E4

---

## E8 — Validation du plan

**Objectif** : Vérifier cohérence, complétude et faisabilité.

**Disciplines mobilisées** (v3.12.0) : harness-engineering (hook correct-work — 3 verdicts), prompt-engineering (12 checks PEK — scoring 22/25). Voir table de mobilisation §1.6.

**Inputs** :
- Plan brut (E7), Contraintes (E1)

**Outputs** :
- Plan validé (ou révisé)
- Liste des risques et plans de contournement

**Critères de validation** :
- [ ] Cohérence interne (pas de contradiction)
- [ ] Complétude (tous les livrables couverts)
- [ ] Faisabilité (ressources suffisantes)
- [ ] Pas de cycle dans les dépendances

---

## E9 — Lancement de l'exécution

**Objectif** : Démarrer l'exécution selon le plan validé.

**Inputs** : Plan validé (E8), Contexte session

**Méthode — Lecture bloc par bloc** :
Si les fichiers sources de l'étape E9 sont > 500 lignes, appliquer la méthode de lecture par blocs (voir E2) avant de démarrer l'exécution.

**Outputs** : Première étape lancée, Entrée worklog initialisée

**Critères** : [ ] Exécution démarrée, [ ] Worklog initialisé, [ ] Fichiers volumineux synthétisés par blocs

---

## E10 — Suivi d'étape

**Objectif** : Monitorer chaque étape en cours.

**Inputs** : Plan en cours (E8), État réel

**Méthode — Lecture bloc par bloc** :
Lors du suivi d'étapes manipulant des fichiers > 500 lignes, vérifier la cohérence bloc par bloc (ne pas relire le fichier intégralement, utiliser les synthèses produites à E2/E9).

**Outputs** : Entrée worklog par étape, #token réel, Écarts éventuels

**Critères** : [ ] Chaque étape terminée loggée, [ ] #token réel mesuré, [ ] Fichiers volumineux traités par synthèse de blocs

---

## E11 — Checkpoint intermédiaire

**Objectif** : Vérification à mi-parcours.

**Inputs** : Avancement (E10), Plan initial (E8)

**Outputs** : Bilan mi-parcours, Ajustements mineurs, Décision (continuer/ajuster/arrêter)

**Critères** : [ ] Checkpoint à ~50%, [ ] Décision documentée

---

## E12 — Détection d'écart

**Objectif** : Comparer réel vs estimé.

**Inputs** : #token estimé (E4), #token réel (E10)

**Outputs** : Tableau des écarts, Alertes si > 20%

**Critères** : [ ] Écarts calculés, [ ] Alertes si seuil dépassé

---

## E13 — Ajustement

**Objectif** : Modifier le plan en cas de dérive.

**Inputs** : Écarts (E12), Plan en cours (E8)

**Outputs** : Plan révisé (si nécessaire), Justification, Nouvelle estimation

**Critères** : [ ] Modifications justifiées, [ ] Plan révisé cohérent

---

## E14 — Finalisation

**Objectif** : Achèvement des étapes restantes.

**Inputs** : Plan (révisé ou non), État d'avancement

**Outputs** : Toutes les étapes terminées, Livrables finaux, Worklog complet

**Critères** : [ ] Tous les livrables produits, [ ] Worklog à jour

---

## E15 — Bilan et auto-calibration

**Objectif** : Retour d'expérience et mise à jour des grilles.

**Inputs** : Plan initial (E8), Worklog complet, #token estimé vs réel

**Outputs** :
- Bilan de la session
- Mise à jour grille #token (si écart > 20%)
- Enrichissement KNOWLEDGE.md (si `{{KB_ENABLED}}`)
- Déclenchement éventuel de clone-chat

**Critères** : [ ] Bilan produit, [ ] Calibration mise à jour si nécessaire, [ ] KNOWLEDGE.md enrichi si pertinent

---

## Portées étendues (E8, E14, E15)

Les étapes E8, E14 et E15 incluent des portées héritées des versions antérieures du protocole :

**E8 — Validation du plan** inclut aussi les vérifications de qualité pré-intégration :
- [ ] Chaque fichier candidat à l'intégration est classifié : Skill / Écosystème / Utilitaire
- [ ] Les fichiers Skill ont un YAML frontmatter valide (name, description, > 200 chars)
- [ ] Les scripts Python compilent (pas de syntax error, imports valides)
- [ ] Les fichiers Markdown sont structurés (titres, sections cohérentes, pas de contenu tronqué)
- [ ] Les fichiers de configuration (JSON/YAML) sont valides
- [ ] Les références croisées entre fichiers sont valides

**E8 — Hook correct-work** (si correct-work >= v2.4.0 est disponible) :
- [ ] Après validation du plan, lancer `correct-work(cibles, mode=CIBLE)` sur les livrables produits
- [ ] Si correct-work retourne FAIL, l'exécution est mise en pause jusqu'à correction
- [ ] Si correct-work retourne PASS AVEC RÉSERVES, les réserves sont loggées et l'exécution continue
- [ ] Si correct-work retourne PASS, l'exécution passe directement à E9

**Hook correct-work par phase ET par étape — mode NULL, granularité étape (v3.44.0)** (si correct-work >= v2.4.0 est disponible) :
- [ ] Dès qu'une phase du plan d'actions vient de se terminer, lancer `correct-work(livrables de la phase, mode=CIBLE)` AVANT d'entamer la phase suivante
- [ ] **Mode NULL, granularité étape (v3.44.0)** : dès qu'une ÉTAPE du plan d'actions est terminée, lancer `correct-work(livrables de l'étape, mode=CIBLE)` AVANT l'étape suivante — le statut `verified` de l'entrée d'answer key correspondante est subordonné au verdict CIBLE (KO-L003 : statuts fixés par l'exécution, jamais à la main)
- [ ] Si correct-work retourne FAIL, l'exécution est mise en pause jusqu'à correction de la phase, puis re-vérification
- [ ] Si correct-work retourne PASS AVEC RÉSERVES, les réserves sont loggées dans le worklog et l'exécution continue
- [ ] Si correct-work retourne PASS, la phase suivante démarre
- [ ] Le hook E8 (fin de plan) reste inchangé et constitue la vérification finale

**E14 — Finalisation** inclut l'intégration écosystème :
- [ ] Les fichiers Skill sont placés dans `{{SKILLS_ROOT}}<nom>/SKILL.md`
- [ ] Les fichiers de référence vont dans `{{SKILLS_ROOT}}<nom>/references/`
- [ ] Aucun skill existant n'est écrasé sans confirmation utilisateur
- [ ] Le YAML frontmatter est conforme (SHARED §1.3)
- [ ] L'inventaire des skills est mis à jour si nécessaire

**E15 — Bilan** inclut l'auto-réapplication :
- [ ] Si le SKILL.md de gen-plan a été modifié pendant l'exécution, les tâches restantes sont réévaluées
- [ ] Les tâches affectées sont marquées `[REEVALUER]` avec la raison et les sections impactées
- [ ] Chaque réévaluation est documentée dans le worklog
```

### §9.2 `references/grille-token.md`

```markdown
# Grille de calibration #token — gen-plan v3.7.0

## Grille par agent/skill

| Agent/Skill | #token sortie (min) | #token sortie (max) | Coeff. complexité |
|-------------|--------------------|--------------------|------------------|
| Planification E1-E2 | 800 | 1500 | 1.0x |
| Classification E3 | 200 | 500 | 1.0x |
| Estimation E4 | 300 | 800 | 1.0x |
| Sélection E5 | 500 | 1200 | 1.2x |
| Profilage E6 | 200 | 400 | 1.0x |
| Création plan E7 | 1000 | 2500 | 1.5x |
| Validation E8 | 500 | 1500 | 1.0x |
| Exécution simple (1 skill) | 2000 | 5000 | 1.0x |
| Exécution moyenne (2-3 skills) | 5000 | 10000 | 1.3x |
| Exécution complexe (4+ skills) | 10000 | 20000 | 1.5x |
| Surveillance E10-E12 | 500 | 1500 | 1.0x |
| Auto-calibration E15 | 800 | 2000 | 1.0x |

## Grille par type de tâche (usage clone-chat)

| Mode | Longueur discussion | #token estimé | Profil min. |
|------|---------------------|---------------|-------------|
| clone-court | < 5 sessions | 2000-3500 | ECO |
| clone-moyen | 5-15 sessions | 3500-5500 | NORMAL |
| clone-long | > 15 sessions | 5500-9000 | NORMAL |

> Note (historique v1.2.0) : estimation +10% pour couvrir l'Étape 3.5 Context Drift et l'intégration gen-plan.

## Coefficients d'ajustement

| Facteur | Coefficient | Condition |
|---------|-------------|-----------|
| Complexité faible | 0.8x | Tâche routinière, template existant |
| Complexité standard | 1.0x | Cas nominal |
| Complexité élevée | 1.3x | Multi-skills, dépendances croisées |
| Complexité critique | 1.5x | Projet nouveau, aucune référence |
| Profil ECO | 0.7x | Réduction surveillance, snippets simplifiés |
| Profil VIEUX PC | 0.5x | Scripts légers, pas de graphiques |
| **Profil frais local** | **3-4x** (v3.28.1) | Première exécution sur profil restauré/réinstallé — coût de découverte du corpus (lectures multi-fichiers, PMs longs, KB, outillage) non couvert par les grilles calibrées sur environnement établi |
| **Appels API en masse** | **2-3x** (v3.28.1) | Phases avec appels LLM/API répétés — rate-limit 429, retries, backoff 12-48 s + pause anti-rafale 45 s ; guidance : ThreadPoolExecutor 2-4 workers, throttle 1-2 s/appel, journal d'état idempotent, tri par taille croissante |
| **Récupération externe bloquée** | **3-4x** (v3.28.2) | Contenu externe adversarial (WAF CDN 405, SPA non rendue en headless, rate-limit API web) — multi-tours de contournement règle d'or n°1 avant la voie gagnante (escalade : WebFetch → curl → agent-browser [double-open] → z-ai function `page_reader`), puis lecture intégrale du contenu récupéré ; la campagne de récupération porte son budget propre AVANT l'étape qui la requiert (preuve : Task 6 E15 — 2 liens chat.z.ai, 10+ tours d'adaptation, ~60 k de texte ; recommandation E15 consignée au worklog, sollicitée par le propriétaire) |

## Historique de calibration

| Exécution | Date | Type tâche | #token estimé | #token réel | Écart | Action |
|-----------|------|-----------|---------------|-------------|-------|--------|
| 1 | 2026-07-18 | Planification 66 skills | 4500 | 5200 | +15.6% | Aucune (0-20%) |
| 2 | 2026-07-18 | Test E2E gen-plan | 3000 | 3600 | +20.0% | Aucune (seuil) |
| 3 | 2026-07-29 | clone-chat v1.1.0 | 4000 | 5200 | +30.0% | Ajustement grille |
| 4 | 2026-07-29 | clone-chat v1.2.0 (historique) | 4400 | 4600 | +4.5% | Aucune (0-20%) |
| 5 | 2026-08-29 | correct-work PROJET écosystème | 12000 | ~11000 | -8.3% | Aucune (0-20%) |
| 6 | 2026-08-29 | Frontmatters + clone-chat 08-29 | 10000 | ~9500 | -5.0% | Aucune (0-20%) |
| 7 | 2026-08-29 | QA clone GML + spell-check | 11000 | ~9800 | -10.9% | Aucune (0-20%) |
| 8 | 2026-08-30 | ZIP v1.1.0 + réconciliation | 9000 | ~8800 | -2.2% | Aucune (0-20%) |
| 9 | 2026-08-30 | correct-work PROJET + archéologie versions + lignée clones | 9500 | ~9800 | +3.2% | Aucune (0-20%) |
| 10 | 2026-08-30 | correct-work PROJET + alignement gen-plan v3.7.0 au sein de correct-work | 9000 | ~9200 | +2.2% | Aucune (0-20%) |
| 11 | 2026-08-30 | Propagation knowledge-repo (Tasks 8-9, commit c79fdb6) | 4500 | ~4700 | +4.4% | Aucune (0-20%) |
| 12 | 2026-10-25 | Audit écosystème complet (profil frais local — session web-eb6c8580, Tasks 1-5) | 12200 | ~52000 | ×3-4 (326 %) | **Recalibration complète** : + coefficient profil frais local ×3-4 (row v3.28.1) |
| 13 | 2026-10-26 | Directive 10 tâches P0-P2 (session web-eb6c8580 — 233 fichiers API en masse, rate-limit 429) | 78000 | ~120000 (partiel) | ×1,5-1,7 (grille déjà recalibrée ×3-4 au plan) | Contingence API en masse ×2-3 + guidance parallélisation ajoutées (row v3.28.1) |
| 14 | 2026-10-30 | Task 6 publication GO + trio TSI + re-mesure voie L (session web-eb6c8580 — récupération externe adversariale : 2 liens chat.z.ai, WAF CDN 405 + SPA non rendue) | 17000 | ~60000-70000 (ressenti, non instrumenté) | ×3,5-4 (> 35 %) | **Contingence « récupération externe bloquée ×3-4 » ajoutée** (row v3.28.2 — recommandation E15 Task 6 consignée au worklog, sollicitée par le propriétaire le 2026-10-30) |
```

<!-- BLOC-DEPLACÉ:contingences:v3.38.0:04dbc8a16d98f41c -->

## Contingences de calibration (déplacées du SKILL.md §4 — re-curation R1 v3.39.0, 2026-11-08)

> **Provenance (R4 byte-identité — re-curation R1 v3.39.0, Task 72 G1, 2026-11-08, directive propriétaire « Chantier R1 prioritaire : re-curation progressive disclosure de gen-plan »)** : contenu déplacé VERBATIM depuis le SKILL.md gen-plan v3.38.0 — jamais réédité, jamais dupliqué (le SKILL.md ne conserve qu'un résumé opérationnel NOUVEAU + le présent pointeur, lecture à la demande — progressive disclosure, étude Task 70 R1). SHA-256 du bloc d'origine : `04dbc8a16d98f41c67570fb480e57b964fa28a3e34cd2d13e1692058eb143e66`.

- **Coefficient profil frais local ×3-4** (v3.28.1 — recalibration E15, session web-eb6c8580) : première exécution sur un profil local restauré/réinstallé — le coût de DÉCOUVERTE du corpus (lectures multi-fichiers, PMs longs, registre KB, outillage) n'est pas couvert par les grilles calibrées sur environnement établi (preuve : session audit 2026-10-25, estimé 12,2 k → réel 45-60 k)
- **Contingence appels API en masse ×2-3** (v3.28.1) : toute phase mobilisant des appels LLM/API répétés (traduction batch, génération, synchronisation) subit le rate-limit (HTTP 429), les retries et le backoff (12-48 s + pause anti-rafale 45 s) — guidance de parallélisation : `ThreadPoolExecutor` 2-4 workers, throttle 1-2 s/appel, journal d'état idempotent (reprise par lots — anti-perte au reset, D008), fichiers traités triés par taille croissante (les petits d'abord)
- **Contingence récupération externe bloquée ×3-4** (v3.28.2 — recommandation E15 Task 6, sollicitée par le propriétaire) : la récupération de contenu externe adversarial (WAF CDN 405, SPA non rendue en headless, rate-limit API web) exige des multi-tours de contournement (règle d'or n°1 — escalade WebFetch → curl → agent-browser [double-open] → z-ai function `page_reader`) puis la lecture intégrale du contenu récupéré — la campagne de récupération porte son budget propre ×3-4 AVANT l'étape qui la requiert (preuve : Task 6 E15, estimé ~17 k → réel 60-70 k ; même famille que « profil frais local »)
### §9.3 `references/classification-types.md`

```markdown
# Classification des types de tâches — gen-plan E3

## Type 1 — Document création

**Indicateurs** :
- Mots-clés : rapport, document, article, analyse, proposition, PRD, script, manuscrit, présentation, tableur
- Formats : DOCX, PDF, XLSX, PPTX, MD
- Verbes : rédiger, créer, générer, produire, écrire, composer

**Skill à invoquer** :
- docx → `docx`
- PDF → `pdf`
- Tableur → `xlsx`
- Présentation → `pptx`
- Markdown seul → aucun skill (rédaction directe)

**Exemples** :
- "Écris un rapport d'analyse" → Type 1, skill docx
- "Génère une présentation" → Type 1, skill pptx

**Contre-exemples** :
- "Affiche ces données en graphique" → Type 2
- "Construis une page web" → Type 3

---

## Type 2 — Data Visualization

**Indicateurs** :
- Mots-clés : graphique, chart, diagramme, mind map, flowchart, architecture, visualisation
- Formats : PNG, SVG, Mermaid, D3, ECharts
- Verbes : tracer, dessiner, visualiser, représenter

**Skill** : `charts`

**Sous-routage** :
- Données chiffrées → matplotlib/seaborn/echarts
- Structure/diagramme → Mermaid ou Playwright+CSS
- Mind map → Playwright+CSS (pas matplotlib)
- Dashboard → charts d'abord, puis Type 3 si interactif

---

## Type 3 — Interactive Web Development

**Indicateurs** :
- Mots-clés : site web, application, dashboard interactif, page, interface, Next.js, React
- Interactivité : cliquable, dynamique, temps réel, formulaire, navigation
- Verbes : construis, développe, crée une app, build

**Skill** : `fullstack-dev`

**Contre-exemples** :
- "Génère un dashboard en PDF" → Type 1
- "Affiche des données en graphique statique" → Type 2

---

## Type 4 — Data Processing

**Indicateurs** :
- Mots-clés : analyse, traiter, transformer, calculer, extraire, filtrer, convertir
- Absence de livrable document final
- Focus sur le traitement de données

**Action** : Écrire un script Python directement

---

## Cas ambigus — Règle de décision

| Situation | Règle | Type |
|-----------|-------|------|
| "Dashboard" sans précision | Demander : interactif ou statique ? | 3 si interactif, 1/2 si statique |
| "Analyse" avec sortie document | Finalité = document | Type 1 |
| "Analyse" sans sortie | Traitement de données | Type 4 |
| "Visualisation" dans un document | Finalité = document | Type 1 (charts embarqués) |
| "Visualisation" autonome | Finalité = visuel | Type 2 |
| Mention Next.js/React | Toujours web dev | Type 3 |
```

### §9.4 `references/profils-ressource.md`

```markdown
# Profils ressource — gen-plan v3.7.0

## NORMAL

**Contexte** : Ressources standards, sans contrainte.
**Déclenchement** : Par défaut.

**Règles** :
- 15 étapes exécutées
- Tous les skills disponibles
- Surveillance complète (E10-E12)
- Snippets complets et versionnés
- Graphiques et visuels autorisés

**Seuils** : #token sans plafond, E10+E11+E12 obligatoires.

---

## ECO

**Contexte** : Discussion courte ou tâche simple.

**Déclenchement** :
- Discussion < 5 sessions
- #token estimé < 3500
- Tâche simple (1 skill, 1 livrable)
- Demande explicite de l'utilisateur
- **1 signal de pression** détecté (§2.4.1 du SKILL.md)

**Règles** :
- Étapes réduites : E1-E9 puis E14-E15 (E10-E13 fusionnées)
- Snippets simplifiés (pas de versionnage)
- 1 checkpoint unique à E11
- Pas de matrice dynamique KB (statique seulement)
- Sous-tâches > 8000 #token exclues du plan (filtrage E4)

**Restrictions** :
- Pas de rapport de vérification détaillé
- Auto-calibration E15 simplifiée (ajustement seulement si > 35%)
- Pas de déclenchement clone-chat automatique

---

## VIEUX PC

**Contexte** : Environnement matériel limité.

**Déclenchement** :
- Demande explicite de l'utilisateur
- Environnement détecté comme limité
- **2+ signaux de pression** ou **1 signal critique** (§2.4.1 du SKILL.md)

**Règles ECO** : toutes les règles ECO s'appliquent (filtrage > 5000 #token).

**5 règles supplémentaires** :

1. **Dépendances séquentielles uniquement** — Pas de parallélisme. Chaque étape doit être terminée avant de commencer la suivante.
2. **Choix agent/skill justifié par le coût** — Toujours choisir l'agent ou le skill le moins cher qui suffit pour la tâche. Justifier le choix dans le plan.
3. **Budget ressource par phase** — Le budget #token est alloué par phase (E1-E8, E9-E14, E15), jamais global. Si une phase dépasse son budget, les étapes restantes sont reportées.
4. **Actions d'économie explicites** — Résumé de contexte avant chaque étape majeure, troncature des fichiers > 500 lignes, pas de relecture intégrale.
5. **Plan de contingence** — Si le profil se dégrade encore (3+ signaux critiques), basculer en mode survie : seules les étapes E1, E3, E7, E14 sont exécutées.

**Restrictions supplémentaires** :
- Pas de génération d'images
- Scripts < 100 lignes
- Préférer O(n) à O(n²)
- Pas de chargement de gros fichiers en mémoire
- Scripts Python légers uniquement (pas de bibliothèques lourdes)
- Pas de graphiques Matplotlib/Seaborn
- Pas de Playwright
- Préférer les sorties Markdown/texte

**Seuils** : #token plafond 2000, pas de graphiques.

---

## Règle de downgrade irréversible

Le profil ne remonte jamais automatiquement au cours d'une session :
- NORMAL → ECO : définitif pour la session
- ECO → VIEUX PC : définitif pour la session
- NORMAL → VIEUX PC : définitif pour la session

Le profil initial est NORMAL sauf détection de signaux de pression dès E2.
```

---

### §9.5 `references/guide-selection-agent-skill.md`

```markdown
# Guide de Sélection Agent/Skill — gen-plan E5/E7

## Arbre de décision

```
1. Existe-t-il un SKILL correspondant ?
   |-- OUI -> Charger le skill
   |   |-- Le skill bénéficie-t-il d'un agent spécialisé ?
   |       |-- OUI -> Skill + Agent Spécialisé (OPTIMAL)
   |       |-- NON -> Skill seul via agent général (BON)
   |-- NON -> Existe-t-il un agent spécialisé ?
       |-- OUI -> Agent Spécialisé seul
       |-- NON -> Agent général (DERNIER RECOURS)
```

## Critères de sélection (ordonnés par impact performance)

1. **Skill + agent spécialisé** (meilleure performance) — Un skill dont le protocole correspond à la tâche ET qui délègue en interne à un agent spécialisé.
2. **Skill seul** (bonne performance) — Un skill dont le protocole couvre entièrement la tâche.
3. **Agent spécialisé seul** (performance modérée) — Aucun skill correspondant, mais un agent spécialisé couvre la tâche.
4. **Agent général** (fallback) — Ni skill ni agent spécialisé. Ne jamais utiliser comme premier choix.

## Tableau de correspondance

| Type de tâche | Skill | Agent | Performance |
|--------------|-------|-------|-------------|
| Dev web Next.js | fullstack-dev | full-stack-developer | OPTIMAL |
| Création PPT/slides | pptx | ppt-expert | OPTIMAL |
| Génération PDF | pdf | general-purpose | OPTIMAL |
| Compréhension images | VLM | general-purpose | OPTIMAL |
| Charts/diagrammes | charts | general-purpose | OPTIMAL |
| Documents Word | docx | general-purpose | BON |
| Fichiers Excel | xlsx | general-purpose | BON |
| Recherche web | web-search | general-purpose | BON |
| Extraction web | web-reader | general-purpose | BON |
| Création skills | skill-creator | general-purpose | BON |
| Génération images | image-generation | general-purpose | BON |
| Édition images | image-edit | general-purpose | BON |
| Speech-to-text | ASR | general-purpose | BON |
| Text-to-speech | TTS | general-purpose | BON |
| Video understanding | video-understand | general-purpose | BON |
| LLM chat | LLM | general-purpose | BON |
| Recherche images | image-search | general-purpose | BON |
| Navigation web | agent-browser | general-purpose | BON |
| Exploration fichiers | — | Explore | Agent seul |
| Architecture/planif | — | Plan | Agent seul |
| Styling CSS | — | frontend-styling-expert | Agent seul |
| Vérification correction | correct-work | general-purpose | BON |
```

### §9.6 `references/prompt-engineering-kit.md`

```markdown
# Prompt Engineering Kit (PEK) v4.1 — Méthode de raisonnement adaptative

> **Rôle dans gen-plan** : matérialisation opérationnelle de la philosophie §1.4.6 (« CoT + Chaining avec auto-correction »). La sélection du mode de raisonnement s'effectue à E3 (complexité) et se combine avec le profil ressource (§2.4). Les blocs adaptatifs A-J structurent les livrables de sortie selon le Type 1-4.
> **Provenance** : PEK v4.1-META-PROMPT-EDITED (upload 2026-09-10, édition 2025-07-13) — intégrée par assemblage (§3.2 PM-INSTALL) ; modules d'implémentation web éliminés. Sources secondaires : V4.0-Consolidated (méta-prompt auto-suffisant), kits v3.0.0/v3.0.1 (blocs A-J).

---

## §1 — Les 3 modes d'exécution

| Mode | Pipeline | Complexité cible | Équivalent gen-plan |
|------|----------|------------------|---------------------|
| **CoT** (défaut) | 7 étapes séquentielles | moyenne à complexe | Profil NORMAL — plan complet E1-E15 |
| **Chaining** | 4 étapes pipeline | simple, linéaire | Profil ECO — étapes réduites, 1 checkpoint |
| **Hybride** (auto) | Bascule dynamique | détectée à l'étape 1 | Règle §2.4 signaux de pression → ECO/VIEUX PC |

**Règle de bascule (mode Hybride)** : complexité `simple` → Chaining ; complexité `moyen`/`complexe` → CoT. La complexité est déterminée à la première étape (Compréhension) — jamais recalculée en cours d'exécution (cohérent avec §1.4.8 : downgrade irréversible).

---

## §2 — Pipeline CoT (7 étapes)

| # | Étape | Durée indicative | Livrable |
|---|-------|------------------|----------|
| 1 | **Compréhension** | 5-10 min | Résumé exécutif : type de projet, objectif en une phrase, contraintes majeures, niveau de complexité |
| 2 | **Décomposition** | 5 min | Carte des composants + dépendances + patterns + sélection des blocs A-J |
| 3 | **Extraction** | 10-15 min | Liste exhaustive : objectifs, règles absolues, étapes, format de sortie, style, stack |
| 4 | **Structuration** | 10 min | Plan de mapping éléments → architecture du livrable (blocs sélectionnés) |
| 5 | **Génération** | 20-30 min | Livrable complet, blocs générés dans l'ordre |
| 6 | **Validation** | 10 min | Score qualité (§6) + rapport de validation |
| 7 | **Amélioration** | 5 min | 3 points d'amélioration concrets + cas limites non couverts + tests additionnels |

**Contrainte C1** : séquence stricte 1→7, aucun saut, aucune fusion d'étapes. Revenir en arrière est autorisé (cohérent avec E12-E13 détection d'écart → ajustement).

---

## §3 — Pipeline Chaining (4 étapes)

| # | Étape | Livrable |
|---|-------|----------|
| 1 | **Préparation** | Inventaire structuré des composants, métadonnées, patterns, blocs pertinents |
| 2 | **Traitement** | Contenu détaillé de chaque bloc (versions intermédiaires) |
| 3 | **Vérification** | Auto-évaluation (cohérence, complétude, exemples 4+ domaines) + corrections appliquées |
| 4 | **Optimisation** | Livrable final en 3 versions : Pro (annoté), Clean (prêt à l'emploi), Compacte (synthèse) |

---

## §4 — Blocs de sortie adaptatifs (A-J)

La structure de sortie n'est **pas figée** : elle s'adapte au livrable produit.

### Hiérarchie de priorité

- **Niveau 1 (obligatoires)** : `A` Résumé exécutif (toujours premier) · `H` Recommandations (toujours dernier)
- **Niveau 2 (fortement recommandés)** : `C` Prompt/Instructions · `E` Contraintes & règles · `G` Guide d'utilisation
- **Niveau 3 (contextuels)** : `B` Architecture · `D` Données & schemas · `F` Résultats & outputs · `I` Tests & validation · `J` Glossaire & références

### Correspondance Type de tâche (E3) → blocs

| Type gen-plan | Blocs recommandés |
|---------------|-------------------|
| Type 1 (documents) | A + C + D + E + G + H + J |
| Type 2 (visualisation) | A + C + D + F + G + H |
| Type 3 (développement web) | A + B + C + D + E + G + H + I |
| Type 4 (traitement données) | A + B + D + E + F + G + H + I |
| Méta-outil / écosystème | A + B + C + D + E + F + G + H + I + J |

### Règles de composition

1. Bloc `A` toujours en premier, bloc `H` toujours en dernier.
2. Ordre des blocs contextuels libre (enchaînement le plus logique).
3. Chaque bloc autonome — compréhensible sans lire les autres.
4. Cohérence inter-blocs — aucune contradiction ni redondance (hook correct-work E9-E14).
5. Nombre total recommandé : **5 à 9 blocs** selon la complexité.

---

## §5 — Les 9 règles critiques

| # | Règle | Priorité | Autorisé / Interdit |
|---|-------|----------|---------------------|
| 1 | **Préservation de l'original** | CRITICAL | Structurer, clarifier, organiser / inventer, modifier les décisions, dénaturer |
| 2 | **Complétude des livrables** | CRITICAL | Contenu minimal avec `[À COMPLÉTER]` / omettre un livrable, vide silencieux |
| 3 | **Cohérence des références** | CRITICAL | Chemins relatifs, liens valides / référencer l'inexistant, chemins absolus, liens brisés |
| 4 | **Respect des schemas** | CRITICAL | Valider la conformité, signaler les écarts / output non conforme, champs ignorés |
| 5 | **Application du pipeline** | CRITICAL | Prendre le temps, revenir en arrière / sauter ou mélanger les étapes |
| 6 | **Qualité des exemples** | CRITICAL | Cas limites, 4+ domaines / exemples génériques, mono-domaine, doublons |
| 7 | **Automatisation et versionnage** | CRITICAL | Outils automatisés, traçage VERSION / générer manuellement si script existe |
| 8 | **Détection de contenu trompeur** | HIGH | Vérifier les allégations / greenwashing, fausses promesses, statistiques inventées |
| 9 | **Boucle de feedback itérative** | HIGH | Intégrer les métriques A/B / ignorer les données quantitatives disponibles |

Les règles 1-7 héritent des contraintes absolues V4.0 ; les règles 8-9 sont les ajouts v4.1.

---

## §6 — Contrôle qualité (12 checks, scoring 25 pts)

**Structure du score** : Complétude 10 pts · Cohérence 8 pts · Qualité 7 pts. **Seuil minimum : 22/25 (88%)** — cohérent avec les verdicts correct-work (S1-S4) et l'arbitre verify-cross.

| # | Check | Axe |
|---|-------|-----|
| 1 | Tous les livrables présents et non vides | Complétude |
| 2 | Références croisées valides | Complétude |
| 3 | Livrable directement utilisable (zéro placeholder non signalé) | Complétude |
| 4 | Exemples pertinents, 4+ domaines variés | Cohérence |
| 5 | Structure de sortie adaptée au type de tâche | Cohérence |
| 6 | Format d'entrée correctement pris en compte | Cohérence |
| 7 | Version tracée (registre KB / VERSION) | Complétude |
| 8 | Pas de contenu trompeur détecté | Qualité |
| 9 | Mécanismes de feedback prévus | Qualité |
| 10 | Variables et placeholders définis | Qualité |
| 11 | Cas d'erreur couverts | Cohérence |
| 12 | Instructions claires et non ambigües | Qualité |

**Verdicts** : 25/25 PARFAIT · 22-24 EXCELLENT · 20-21 ACCEPTABLE · <20 À REPRENDRE. Score < 22 → corriger puis re-valider (boucle E12-E13).

### Cas limites (edge cases)

| Cas | Conduite |
|-----|----------|
| Données manquantes | Signaler les champs requis, proposer les formats, NE PAS générer |
| Contexte incomplet | Livrable partiel avec `[À COMPLÉTER]`, aucun contenu inventé |
| Contraintes contradictoires | Identifier chaque contradiction, proposer une résolution |
| Auto-référence | Détecter la circularité → rapport d'auto-analyse, pas de génération imbriquée |
| Génération circulaire | Détecter et interrompre, recommander correction directe |
| Input corrompu | Signaler l'erreur, proposer alternative de format |

---

## §7 — Mapping gen-plan ↔ PEK

| gen-plan (E1-E15) | Étape PEK correspondante |
|--------------------|--------------------------|
| E1 Analyse de la demande | 1 Compréhension (objectif, contraintes, complexité) |
| E2 Inventaire des ressources | 1 Compréhension (fin) — signaux de pression = données manquantes |
| E3 Classification Type 1-4 | 1 Compréhension — type de projet + sélection mode (CoT/Chaining/Hybride) |
| E4 Estimation #token | (spécifique gen-plan — grille §4, coeffs mode PEK applicables) |
| E5 Sélection des skills | 2 Décomposition (blocs A-J) |
| E6 Profilage ressource | 1 Compréhension — calibre le mode d'exécution (cf. §1) |
| E7 Création du plan | 4 Structuration (mapping éléments → blocs) |
| E8 Validation du plan | 6 Validation (pré-validation du plan, hook correct-work) |
| E9-E14 Exécution + hooks | 5 Génération (blocs) + 6 Validation par phase (mode CIBLE) |
| E15 Bilan et auto-calibration | 7 Amélioration (3 points concrets + calibration grille) |

**Règle d'usage** : le PEK ne remplace PAS les 15 étapes — il fournit le **mode de raisonnement** (§1) et la **structure de sortie** (§4) mobilisés par les étapes. Les livrables des plans génèrent leurs blocs selon le Type ; la validation par phase applique les 12 checks ; le score 22/25 s'ajoute aux critères correct-work.

---

## §8 — Provenance et historique

> Intégral (106 199 octets) migré : `skills/@historique/historiques-par-skill/gen-plan.md` (section dédiée — compaction D2, 2026-12-30).
