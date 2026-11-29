# PROMPT MAÎTRE — Pipeline d'installation de l'écosystème personnel

Version : 1.10.9
Date : 2026-11-28
Fusionne : INSTALL-ECOSYSTEME.md v1.0.0 (périmètre §A — supprimé, directive utilisateur « source d'installation unique »)
Répare : le bloc CONTEXTE SYSTÈME embarqué, corrompu depuis le sync b13-r7-c (table dupliquée cassée, résolu par git @1519bbe)
Dépend : CONTEXTE SYSTÈME (embarqué ci-dessous)
Complète : ce fichier est l'UNIQUE source d'installation de l'écosystème — périmètre (§A) + ordre d'exécution optimal (§2) + étendue d'installation COMPLET/MINIMALE (§2bis, v1.4.0) + références explicites des dernières versions des PMs et du socle indispensable (§2ter, v1.5.1) + génération automatique du PM à toute montée de version (§2quater, v1.6.0) + critères de passage (§3) + MÉCANISME DUAL d'installation (v1.8.0, §3.2 : installation directe des formes certifiées du dépôt par défaut — exécutant canonique `scripts/eco_install_pipeline.py` ; assemblage depuis les PMs = voie bootstrap corpus-seul) + intégration du registre d'alias `alias-eco` au périmètre (v1.8.0 : §2bis/§4/§A.3) + ENTRÉE CONSOLIDÉE CANONIQUE du bootstrap de session (v1.10.0, §3.2-c : `scripts/bootstrap-ecosysteme.py`, GO-1 Task 107). Couverture v1.7.0 (directive propriétaire « toutes les disciplines + tous les éléments du refactoring ») : étape 6 refactor-guard au pipeline (4e famille D009, 10→11 étapes) + périmètre COMPLET explicite (toutes les entrées du registre KB — 8 disciplines n°54/n°55 + trio refactoring incluses) + fermeture MINIMALE étendue + §A.3 extensions +6 entrées.
Référence : §2ter — instantané explicite des dernières versions des PMs sources (GEN-PLAN, CORRECT-WORK, CLONE-CHAT, REFACTOR-GUARD — 4e famille, décision D009) et des fichiers indispensables (directive utilisateur 2026-10-09) ; rafraîchi à chaque révision — la dérivation dynamique « PM le plus récent » (KO-L003) demeure la mécanique de référence ; §2quater (v1.6.0) — génération mécanique du PM à toute montée de version (KO-L004 v1.1.0, `scripts/generer-pm-skill.py`).
Fonction héritée (SHARED §7) : ce pipeline applique la méthode prompt-engineering (méthode-mère : gen-plan, PM v3.7.0 §1.9) en tant que fonction héritée — chaque étape est un artefact de prompt (entrée, instruction, arbitre, sortie).

---
## ⚙️ CONTEXTE SYSTÈME (Extrait SHARED v1.7.48)
> **INSTRUCTION** : Ce bloc remplace la dépendance de lecture externe.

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
- **Tags** : préfixe `#` pour les tokens (`#token 3500`)
- **Variables** : double accolades (`{{SKILLS_ROOT}}`)

---

---

## §0 — Objet et règle zéro

Ce fichier est la **source de vérité unique de l'installation** — périmètre et ordre — pour installer l'écosystème Knowledge de façon optimale, reproductible et vérifiable, à partir du seul contenu du répertoire `@mon-ecosysteme/`. Il synthétise le pipeline complet en une référence unique et fusionne le contenu du fichier `INSTALL-ECOSYSTEME.md` v1.0.0 (périmètre, §A ci-dessous), supprimé le 2026-10-02 pour mettre fin à la double source d'installation (R4 anti-duplication).

Règle zéro (SHARED §0) : skills auto-contenus sous `{{SKILLS_ROOT}}`, registre KB (`{{KB_PATH}}`) comme source de vérité, cross-references bidirectionnelles, conventions de nommage SHARED §1.2. Aucune étape ne produit d'effet public avant le passage des arbitres (§4).

Variables (SHARED §1.1) : `{{SKILLS_ROOT}}` = `skills/` · `{{KB_PATH}}` = `skills/KNOWLEDGE.md` · `{{KB_ENABLED}}` = `true` · `{{PROFILE_DEFAULT}}` = `NORMAL`.

## §1 — Pourquoi cet ordre (principe de dépendance)

L'ordre dérive du graphe d'interactions cartographié (README §8, SHARED §3.1) :

1. **Rien ne s'interprète sans le socle** — chaque fichier spécifique ouvre par « Lire SHARED en premier » (§B) → SHARED est l'étape 1.
2. **Rien ne s'installe depuis une source non authentifiée** — installation directe (v1.8.0, §3.2-a) : les formes certifiées du DÉPÔT (garde R2 + arbitres) ; bootstrap (§3.2-b) : les formes installées sont assemblées DEPUIS les PMs du corpus authentifié (archive scellée) ; si la source est corrompue, tout le reste l'est → intégrité en étape 2.
3. **L'archive garantit la byte-identité** — l'intégrité du corpus est vérifiée par le round-trip de `download/mon-ecosysteme_archive.zip` (véhicule d'intégrité v2.2 ; décisions d'architecture v2.0 et v2.2 : miroir local `skills/_prompts-maitres/` supprimé, puis canal de fichiers download/ supprimé — le corpus n'est publié que via l'archive) → étape 2.
4. **gen-plan avant les skills qu'il orchestre** — correct-work (Étape 1 : gen-plan obligatoire) et clone-chat (§2.6 : intégration optionnelle) s'enregistrent auprès d'un gen-plan présent → étape 4.
5. **correct-work et clone-chat après gen-plan** — l'ordre P4-b/P4-c respecte le précédent validé (worklog A2/A3) et la direction de dépendance dominante (gen-plan —invoque→ correct-work) → étapes 5-6.
6. **Le registre KB après les skills** — KNOWLEDGE.md décrit les skills installés ; une entrée sans skill installé est une référence morte → étape 7.
7. **L'outillage avant la certification** — les arbitres vérifient l'état installé, ils ne le précèdent pas → étape 8.
8. **Rien ne se publie sans certification** — archives et clones ne sont produits qu'après verdicts PASS (le canal de fichiers download/ est supprimé — décision d'architecture v2.2, déduplication Task 14 : le corpus n'est publié que via l'archive d'intégrité) → étapes 9-10.

## §2 — Le pipeline en 11 étapes (ordre d'exécution optimal)

| # | Étape | Source → Destination | Arbitre | Critère de passage |
|---|-------|----------------------|---------|--------------------|
| 0 | **Contexte** | Lire PROMPT-MAITRE-SHARED.md (§0-§7) | — | Conventions, variables, relations connues |
| 1 | **Corpus** | Vérifier `@mon-ecosysteme/` (corpus canonique, invariant `CORPUS_ATTENDU` du checker) | SHAs corpus vs archive scellée (check-ecosysteme-integrity.py) | N/N présents, byte-identité corpus OK |
| 2 | **Archive** | Round-trip `download/mon-ecosysteme_archive.zip` ↔ corpus (miroir supprimé, décision d'architecture v2.0 ; canal de fichiers download/ supprimé, décision v2.2) | check-ecosysteme-integrity.py §2 | corpus ⊆ archive byte-identique + extras homologues/ |
| 3 | **gen-plan** | PM gen-plan le plus récent §5 → `skills/gen-plan/` : SKILL.md + `references/` (extraction §9, fences incluses) + `evals/` | Checks §6 du PM | Lignes ±tolérance ; refs présentes ; JSON valide |
| 4 | **correct-work** | PM correct-work le plus récent §5 → `skills/correct-work/SKILL.md` (assemblage §4+§A+§1+§2+§3+§10) | Checks §6 du PM | ~200-400 L ; 3 modes ; 5 étapes |
| 5 | **clone-chat** | PM clone-chat le plus récent §5 → `skills/clone-chat/SKILL.md` (assemblage §4+§A+§1+§2+§3+§5) + `références/clone-template.md` (§9.1) | Checks §6 du PM | ~300-450 L ; 7+1 étapes ; template présent |
| 6 | **refactor-guard** | PM refactor-guard le plus récent §5 → `skills/refactor-guard/` (4e famille — décision D009 : SKILL.md + `scripts/` + `evals/` + `references/` ; installation en N0, `enabled: false`) | Checks §6 du PM | 11 scripts stdlib + 2 references + 2 evals ; self-tests 79/79 ; KB entrée présente |
| 7 | **Registre KB** | §A.3 (ce fichier) → `skills/KNOWLEDGE.md` (entrées écosystème cibles — §A.3 d'époque + extensions v1.7.0) | Compte d'entrées + formats §2.2 SHARED | ≥ 14 entrées, versions = règle §A.3 (instantané courant inclus) |
| 8 | **Outillage** | Déployer `scripts/` : verify-cross.py, check-ecosysteme-integrity.py, certification-complete.py, arbitres dédiés | python -c import (syntaxe) | scripts exécutables |
| 9 | **Certification** | Exécuter dans l'ordre : (a) verify-cross.py → (b) correct-work Mode PROJET → (c) check-ecosysteme-integrity.py | Les 3 arbitres eux-mêmes | 0 FAIL ; 0 S1-S2 ; N/N byte-identique |
| 10 | **Publication** | Archive zip (round-trip byte-identique) + worklog — canal de fichiers download/ supprimé (décision v2.2 : aucun fichier du corpus ne doit exister en double dans `download/`, garde `scripts/task14-scan-doublons.py`) | Vérif round-trip byte-identique + scan doublons 0 | N/N round-trip OK ; 0 doublon download/ |
| 11 | **Clôture** | clone-chat (archivage session) + mise à jour KNOWLEDGE.md si nouveau skill | 8 checks S1-S8 clone-chat | Clone scellé, idempotent |

Note (règle d'or n°8, v1.9.0 — Task 49, directive propriétaire session web-c30e6506) : le pipeline installe EXCLUSIVEMENT les formes installées certifiées `skills/<skill>/` (SKILL.md + ressources associées) — JAMAIS les prompts maîtres (corpus `@mon-ecosysteme/` ni miroirs autonomes `skills/@PM-SKILLS/`, ex-« PM skills/ », renommé Task 49 — usage hors écosystème, garde D010). `@PM-SKILLS/` n'est ni lu, ni déployé sur le profil local, ni indexé au registre KB ; la garantie est MÉCANIQUE (contrôle §3.5 + garde post-installation dans l'installateur — exit 1 à toute dérive).

Note (mécanisme dual, v1.8.0 — directive propriétaire « PM INSTALL assemble au lieu d'installer ») : les étapes 3-6 s'exécutent par **installation DIRECTE des formes certifiées du dépôt** (voie par défaut, §3.2-a) ; la colonne « Source → Destination » de la table décrit la **voie bootstrap** (§3.2-b, assemblage depuis les PMs — environnement nu, corpus/archive seul). Réponse à la question propriétaire : l'assemblage a historiquement garanti l'unique source de vérité (R4), l'authenticité (archive scellée) et la portabilité (le corpus suffit à tout reconstruire) ; depuis KO-L004 v1.1.0 la direction de génération est SKILL.md → PM (le PM est dérivé mécaniquement) et le dépôt porte les formes certifiées par les arbitres — l'installation directe est donc devenue la voie la plus judicieuse quand le dépôt est disponible, l'assemblage demeurant la voie bootstrap équivalente.

Note (correct-work CIBLE, 2026-09-06, S3 ; révisée session A9, 2026-09-06) : les skills sans prompt maître propre — `skills-inventory`, `skill-creator`, `agent-creator`, `fullstack-dev` — n'ont pas de forme installée locale : ils existent comme entrées du registre KB (étape 7) et sont mobilisés à l'exécution, pas à l'installation. Extension v1.7.0 : les 8 disciplines d'exécution (SHARED §7 — context/loop/graph/harness + n°54 fleet/memory/spec-driven + n°55 refactoring-engineering) ainsi que l'outil `refactoring-test` possèdent des formes installées matérielles (`<skill>/` — SKILL.md + evals + trigger_evals/references, déclenchement automatique) ; leur installation relève du périmètre COMPLET (§2bis) via le registre KB (étape 7), et `refactor-guard` est installé à l'étape 6 depuis son PM. `prompt-engineering` est désormais MATÉRIALISÉ (forme installée `prompt-engineering/` : SKILL.md + evals/evals.json + evals/trigger_evals.json + references/grille-evaluation-prompt.md ; recommandation clone 2026-09-06 §5.2 exécutée).

Note (recalibrage v1.1.0, 2026-10-02) : les comptes et versions d'époque (15 fichiers, 7 fichiers cœur, PM gen-plan v3.7.0, arbitres 60/60) sont remplacés par des invariants dynamiques (KO-L003) : l'invariant `CORPUS_ATTENDU` du checker fait foi pour la taille du corpus ; « PM le plus récent » se dérive du listing réel du corpus ; les critères numériques sont les verdicts des arbitres courants.

## §2bis — Étendue d'installation : profils COMPLET (défaut) et MINIMALE (v1.4.0, Task 23)

**Objet (directive propriétaire « gagner de la place sur le disque dur »)** : le profil MINIMALE n'installe que les éléments nécessaires au fonctionnement de `gen-plan`, `correct-work` et `skills-inventory` (et de leurs éléments liés), ainsi que des agents `PROMPT-ULTRA-MAITRE-ORCHESTRATION.md`, `PROMPT-MAITRE-SHARED.md` et `SYNC-CONTEXT.md`. **Vérification SEEDS-FIRST (v1.10.7, correctif C5)** : à toute exécution de la garde É1-INSTALL ou du bootstrap, les 3 seeds (`gen-plan/`, `correct-work/`, `skills-inventory/`) sont vérifiés EN PREMIER — une absence de seed (wipe inter-sessions ou réinjection plateforme, cas constaté Task 12 : gen-plan/correct-work absents du profil hôte) déclenche immédiatement la réinstallation canonique (§3.2) AVANT tout scan du registre KB — la garde ne peut pas dépendre uniquement du skill qu'elle garde (cf. §3.2-d).

**Fermeture MINIMALE (définition normative)** — l'union de :
- les 3 skills fonctionnelles : `gen-plan/`, `correct-work/`, `skills-inventory/` (formes installées complètes : SKILL.md + `references/` + `evals/` + `scripts/`) ;
- leurs éléments liés, dérivés MÉCANIQUEMENT au moment de l'installation (jamais figés — KO-L003) : dépendances déclarées (frontmatter YAML `dependencies` + registre KB « Dépend de ») et affectations SHARED §7 — à date (étendue v1.7.0 : 8 disciplines + trio refactoring) : `resource-monitor`, `prompt-engineering`, `context-engineering`, `loop-engineering`, `graph-engineering`, `harness-engineering`, `fleet-engineering`, `memory-engineering`, `spec-driven-development`, `refactoring-engineering`, `refactoring-test`, `refactor-guard`, `knowledge-observer`, `audit-provenance`, `skill-creator`, `agent-creator`, `script-creator`, `script-reviewer`, `script-mon-ecosysteme-infrastructure`, `skill-finder-cn` (fallback §1.16 gen-plan v3.21.0), `alias-eco` (registre des phrases récurrentes $<ALIAS> — délégation correct-work v2.8.0, registre `@historique/@Alias/`) ;
- les agents requis : `PROMPT-ULTRA-MAITRE-ORCHESTRATION.md`, `PROMPT-MAITRE-SHARED.md`, `SYNC-CONTEXT.md`, plus `PROMPT-MAITRE-INSTALL-ECOSYSTEME.md` (véhicule de la réinstallation D006) et `PROMPT-MAITRE-REFACTOR-GUARD-v<version>.md` (4e famille — source de l'étape 6, décision D009) ;
- l'outillage et le registre : `scripts/` (arbitres, certification-complete.py, G-RES, ensure-installed.py, task23-install-minimale.py, refactoring-test-graph.py) et `skills/KNOWLEDGE.md` (source de vérité).

**Propriétés** : le profil COMPLET demeure le DÉFAUT (pipeline §2 inchangé) et couvre les formes installées de TOUTES les entrées du registre KB courant (étape 7) — y compris les 8 disciplines (SHARED §7 : context/loop/graph/harness, n°54 fleet/memory/spec-driven, n°55 refactoring-engineering), l'outil `refactoring-test` et la 4e famille `refactor-guard` (étape 6) — plus le corpus, l'archive et l'outillage ; la fermeture du profil MINIMALE est calculée par `scripts/task23-install-minimale.py` qui matérialise `scripts/install-profile.json` (profil, fermeture, empreintes SHA-256, gain disque mesuré) ; les arbitres opèrent sur le périmètre déclaré par ce manifeste ; l'archive d'intégrité et le corpus canonique `@mon-ecosysteme/` restent TOUJOURS complets (véhicule d'intégrité v2.2) — l'élagage ne s'applique qu'à l'arbre installé, jamais au corpus source.

## §2ter — Références explicites des PMs les plus récents et du socle indispensable (instantané v1.7.0, 2026-10-12)

**Objet (directive utilisateur « faire appel à la dernière version des prompts maîtres »)** : ce tableau matérialise l'instantané explicite des PMs sources mobilisés aux étapes 3-6 pour installer `gen-plan`, `correct-work`, `clone-chat` et `refactor-guard` (4e famille — décision D009), ainsi que les fichiers du corpus et de l'outillage indispensables à l'installation et au bon fonctionnement de l'écosystème. Il complète sans les remplacer les mécanismes dynamiques : la dérivation « PM le plus récent » (KO-L003, §3.2) demeure la mécanique de référence et la garde anti-rétrogradation R2 s'applique ; cet instantané est rafraîchi à chaque révision du présent fichier.

### PMs sources des étapes 3-6 (dernières versions au 2026-11-29)

| Famille | PM source explicite (dernière version du corpus) | Version skill cible | Étape |
|---------|--------------------------------------------------|---------------------|-------|
| gen-plan | `PROMPT-MAITRE-GEN-PLAN-v3.49.0.md` | gen-plan v3.49.0 | 3 |
| correct-work | `PROMPT-MAITRE-CORRECT-WORK-v2.12.1.md` | correct-work v2.12.1 | 4 |
| clone-chat | `PROMPT-MAITRE-CLONE-CHAT-v2.3.2.md` | clone-chat v2.3.2 | 5 |
| refactor-guard | `PROMPT-MAITRE-REFACTOR-GUARD-v1.8.2.md` | refactor-guard v1.8.2 | 6 |
refactor-guard (4e famille — décision D009, bootstrap v1.7.0) : installé à l'étape 6 depuis le pipeline v1.7.0 (fin de l'exclusion « hors pipeline 3-5 » de la décision d'origine — le PM porte son §5 d'installation standard) ; l'instantané est tenu à jour au même titre.

### Fichiers de socle indispensables (corpus, archive, outillage, registre)

| Fichier | Rôle | Mobilisé à |
|---------|------|-----------|
| `PROMPT-MAITRE-SHARED.md` | Socle commun — Contexte Système, conventions, registre des relations | Étape 0 |
| `PROMPT-ULTRA-MAITRE-ORCHESTRATION.md` | Routeur d'orchestration à l'usage (généré idempotent) | Étape 0 / usage |
| `SYNC-CONTEXT.md` | Procédure de synchronisation du Contexte Système | Étape 0 / maintenance |
| `README.md` | Architecture et guide de référence (§9 installation, §13 canal R-1) | Étape 0 / documentation |
| `download/mon-ecosysteme_archive.zip` | Véhicule d'intégrité v2.2 — unique voie de diffusion du corpus | Étapes 1-2, 10 |
| `scripts/check-ecosysteme-integrity.py` | Arbitre intégrité — invariant `CORPUS_ATTENDU`, SHAs corpus ↔ archive | Étapes 1-2, 9(c) |
| `scripts/verify-cross.py` | Arbitre structure et cross-references | Étape 9(a) |
| `scripts/certification-complete.py` | Orchestrateur des arbitres | Étapes 8-9 |
| `scripts/task14-scan-doublons.py` | Garde anti-doublons `download/` (0 doublon attendu) | Étape 10 |
| `scripts/task21-f2-rebuild-archive.py` | Rescellage de l'archive d'intégrité (round-trip v2.2) | Étapes 2, 10 |
| `scripts/refactoring-test-graph.py` | Outil n°55 — graphe d'interactions (blast radius) des opérations de refactoring | Usage refactoring (pré-vol/post-vol) |
| `scripts/install-ecosystem.py` · `ensure-installed.py` · `task23-install-minimale.py` | Bootstrap, réinstallation garantie, profil MINIMALE | Étapes 3-8 |
| `scripts/bootstrap-ecosysteme.py` | ENTRÉE CONSOLIDÉE CANONIQUE du bootstrap de session (GO-1 Task 107 — 1 commande : préflight git → dry-run → installation → sweep §0 → certification → É1-INSTALL, verdict consolidé) | Toutes étapes (orchestration R4) |
| `scripts/sweep-entetes-shared.py` | Balayage §0 — alignement mécanique des en-têtes §0 des SKILL.md installés sur le SHARED vivant (v1.10.7 C2 — extinction classe « §0 STALE » réinjectée plateforme). **Frontière R4 (v1.10.8 — audit déduplication Task 12, trace 1a21e38435b96641)** : RÉPARATION des en-têtes §0 au bootstrap — rôle DISTINCT de `sync-context-block.py` (skill script-mon-ecosysteme-infrastructure : INJECTION du bloc §0 à la GÉNÉRATION de fichiers après évolution du SHARED) ; réparation installation ≠ injection génération — rôles complémentaires, aucune fusion | Étape installation (bootstrap 3-bis) |
| `skills/KNOWLEDGE.md` | Registre KB — source de vérité de l'état installé | Étape 7 |

**Versions historiques (jamais sources d'installation)** : les PMs antérieurs (`PROMPT-MAITRE-GEN-PLAN-v3.6.1` → `v3.19.0`, `PROMPT-MAITRE-CORRECT-WORK-v2.4.0` → `v2.6.0`) sont archivés depuis le 2026-10-11 (Task 16 — directive propriétaire « ne garder que la dernière version ») dans `skills/@historique/prompts-maitres/` (byte-identité SHA-256 scellée contre blobs b36f177 ; historique par skill dans `skills/@historique/historiques-par-skill/` (Task 17-B — distillation globale retirée après migration verbatim, R4 une information une source)) — les étapes 3-6 ne les mobilisent jamais (garde R2 ; byte-identité historique assumée, SYNC-CONTEXT v1.4.2 rétro-compatibilité R2).

## §2quater — Génération automatique du PM à toute montée de version (v1.6.0, 2026-10-09)

**Directive KO-L004 v1.1.0 (gen-plan §1.15, matérialisation M4 — session web-b93f42fa)** : chaque fois qu'un skill des 4 familles (gen-plan, correct-work, clone-chat, refactor-guard — décision D009 du 2026-10-12) monte en version, l'écosystème génère MÉCANIQUEMENT — avant toute certification — le prompt maître de la nouvelle version dans `@mon-ecosysteme/` sous le nom `PROMPT-MAITRE-<famille>-v<version>.md` (ex : `PROMPT-MAITRE-GEN-PLAN-v3.21.0.md` pour gen-plan v3.21.0). Aucun PM nouveau n'est rédigé à la main : la génération est l'affaire du script, l'agent ne complète que les deltas sémantiques.

**Mécanique** (`scripts/generer-pm-skill.py`, Python stdlib — `--check` et `--generate <famille|all> [--delta FILE] [--dry-run]`) :
- source de vérité : frontmatter `version:` de `skills/<famille>/SKILL.md` ; base : PM le plus récent du corpus (dérivation dynamique KO-L003) ;
- substitutions verrouillées : ABANDON SANS ÉCRITURE si un motif n'apparaît pas exactement n fois (méthode B1) ; garde anti-rétrogradation R2 (jamais de rétrogradation sous la forme installée) ;
- recalibrage croisé inclus : SHARED §6.1, PM-INSTALL §2ter/§A.3, historiques ; rapport de couverture SKILL.md↔PM (`scripts/generer-pm-report.json`) — le script ne masque jamais un écart (KO-L003) ; idempotent ×2 ;
- codes retour : 0 ok/no-op · 1 écart détecté (--check) · 2 ABANDON verrouillé · 3 usage invalide.

**Non-régression** : ce §2quater complète §2ter sans le remplacer (l'instantané explicite demeure rafraîchi à chaque révision) ; la dérivation dynamique KO-L003 (§3.2) demeure la mécanique de référence et la garde R2 s'applique ; l'ordre prescrit est : montée de version → génération PM (§2quater) → recalibrage des porteurs (KO-L004) → certification (étape 8 §3).

## §3 — Détail des points de contrôle critiques

### §3.1 Étape 1 — Intégrité du corpus
Comparer les SHAs SHA-256 des fichiers du corpus aux valeurs scellées dans l'archive de référence (méthode neutral-line, Annexe D du PDF source ; canal R-1 = README §13, référence historique). Toute divergence = STOP : restaurer depuis `download/mon-ecosysteme_archive.zip` ou le stockage versionné avant de reprendre au contrôle 1.

### §3.2 Étapes 3-6 — Mécanisme dual : installation directe (défaut) / assemblage (bootstrap)

**(a) Installation DIRECTE — voie PAR DÉFAUT (v1.8.0)** : lorsque le dépôt est disponible (clone git local, règle d'or n°4), les étapes 3-6 copient telles quelles les **formes installées certifiées** du dépôt (`skills/<famille>/` + `skills/<skill>/` du registre KB — SKILL.md, references/, evals/, scripts/), certifiées par les arbitres de l'étape 9 ; la **garde R2 anti-rétrogradation** s'applique (jamais de version inférieure à la forme installée existante) et la **garde d'authenticité** demeure (le dépôt est vérifié au pin descendant-tolérant, l'archive round-trip à l'étape 2). Exécutant canonique : `scripts/eco_install_pipeline.py` (sync union + garde R2 + rescellement archive), versionné au dépôt. **Pin descendant-tolérant (v1.10.7, correctif C4)** : le préflight du bootstrap effectue un fetch ANONYME systématique et RAPPORTE la divergence HEAD ↔ origin/main (ahead/behind) — une divergence n'est plus jamais silencieuse (fin des états « 8 commits devant » découverts manuellement, Task 11) ; lorsque origin/main DESCEND de la base courante (`git merge-base --is-ancestor`), le réalignement (`git pull --rebase`) est exécuté et TRACÉ au worklog ; une divergence non-descendante (historique réécrit) demeure un STOP.

**(b) Assemblage depuis les PMs — voie BOOTSTRAP (corpus/archive seul)** : les SKILL.md sont ASSEMBLÉS depuis les PMs (jamais copiés à l'aveugle) : YAML frontmatter (§4 du PM) + règle zéro + spécifications (§1-§2) + relations (§3) + sections spécifiques — les §5 des 4 PMs familles demeurent la SPÉCIFICATION de la forme installée (la voie (a) copie exactement ce que la voie (b) reconstruit ; les deux produisent des formes byte-identiques). Les fichiers de référence sont extraits des blocs ```` ```markdown ```` du §9 avec fences incluses (round-trip déterministe, leçon A2) — l'extraction doit être insensible aux titres internes des blocs (logique de balance des fences).

**(c) Entrée consolidée canonique — bootstrap de session en 1 commande (v1.10.0, GO-1 Task 107)** : la séquence complète préflight git dépôt (réparation dérive par `reset --hard` LOCAL + fetch anonyme — règle d'or n°4) → dry-run lecture seule → installation canonique (a) avec rescellement v2.3 + manifeste → certification 6 arbitres → garde É1-INSTALL est exécutée par un POINT D'ENTRÉE UNIQUE : `scripts/bootstrap-ecosysteme.py` (orchestration R4 : sous-processus des exécutants canoniques, aucune logique de verdict dupliquée, aucune modification du pipeline ni des arbitres — R2/zéro-régression). Gains mesurés (campagne Task 105, voie V3 vs V1 manuelle) : −83,3 % de tours agent et −97,6 % d'octets émis, sans aucune perte de garantie. Les voies (a) et (b) demeurent inchangées — la présente clause CONSOMME les exécutants existants dans l'ordre prescrit ; `scripts/auto-install-ecosysteme.py` (D727) demeure le véhicule de self-healing à couverture partielle (redondance de voie d'entrée, S2 Task 105). **v1.10.7** : la séquence intègre le préflight `core.fileMode false` (C3 — la dérive mode-only, 2874 fichiers Task 11, n'est pas du contenu et devient invisible) et l'étape 3-bis de balayage §0 (C2 — `scripts/sweep-entetes-shared.py` : alignement mécanique des en-têtes §0 des SKILL.md installés sur le SHARED vivant, extinction de la classe récidive « §0 STALE » réinjectée par la plateforme : Tasks 11-12 asr/llm/tts/vlm v1.7.44 + mise-en-page v1.7.40 → FAIL certification 59/60) ; les seeds du profil MINIMALE sont vérifiés en premier (C5, §2bis).

**(d) Garde AMORÇABLE — fin de l'œuf-et-la-poule (v1.10.7, correctif C1 — Task 12, session web-220878ed)** : le point d'entrée de la garde É1-INSTALL sur le profil est le SHIM `scripts/ensure-installed.py` (ou le bootstrap §3.2-c), JAMAIS le seul script du skill gen-plan — la garde ne peut pas vivre uniquement dans le skill qu'elle garde (constat Task 12 : shim hôte cassé en traceback quand `skills/gen-plan/` est absent, l'amnésie empêchait la garde elle-même). Si `skills/gen-plan/scripts/ensure-installed.py` est absent (wipe/réinjection plateforme), le shim ne crashe pas : il détecte l'**AMNÉSIE** et DÉLÈGUE au bootstrap canonique (§3.2-c) qui réinstalle les formes certifiées — puis la garde redevient opérationnelle. Garde anti-récursion : le repli pose `ECO_REPLI_ACTIF=1` (rappel dans cet état avec skill toujours absent → verdict AMNESIE-PERSISTANTE, rc 2, pipeline §3.2 manuel) ; `ECO_SIMULER=1` = mode test (annonce du repli sans exécution). NOTE FLUX (leçon Task 12) : toute évolution des exécuteurs se fait DANS LE DÉPÔT (éditer → committer) PUIS le bootstrap sync l'hôte — un exécuteur modifié seulement côté hôte est écrasé par le sync union à l'étape installation.

**Dérivation « PM le plus récent » (v1.2.0, KO-L003)** : le PM source de chaque famille (gen-plan, correct-work, clone-chat, refactor-guard — 4 familles, décision D009) est le plus récent du corpus, dérivé du listing réel de `@mon-ecosysteme/` par tri semver des suffixes `-vX.Y.Z.md` — jamais d'un numéro figé. **Garde anti-rétrogradation (R2)** : si la version du PM dérivé est inférieure à celle du SKILL.md installé (`skills/<famille>/`, frontmatter = source de vérité), la forme installée est conservée inchangée — l'assemblage ne rétrograde jamais — et l'écart est journalisé au worklog ; l'entrée KB (étape 7) porte la version installée. Cas d'espèce au jour de la v1.2.0 : correct-work — corpus v2.5.1, installé v2.7.0 → l'étape 4 conservait v2.7.0. **Ce cas d'espèce est RÉSORBÉ depuis la v1.3.1 (Task 16, 2026-10-02)** : les PMs CORRECT-WORK v2.6.0/v2.7.0 sont matérialisés au corpus (reconstitution par diffs chirurgicaux méthode B1, provenance tracée au §7 de chaque PM) — le corpus porte désormais la forme certifiée v2.7.0 et la garde R2 demeure pour tout état futur.

### §3.3 Étape 9 — Arbitres et sévérité
L'ordre (a)→(b)→(c) est contraint : verify-cross valide la structure (rapide, déterministe), correct-work valide le raisonnement (coûteux, ne s'exécute que si la structure est saine), check-ecosysteme-integrity valide l'authenticité (corpus ↔ archive ↔ registre). Toute sévérité S1 (critique) ou S2 (majeure) à l'étape 9 = retour à l'étape correspondante du pipeline ; S3/S4 = journalisation au worklog + reprise.

### §3.4 Incidents (règle d'or n°1, PM gen-plan §1.8)
Tout blocage (fichier absent, wipe inter-sessions, outil perdu) = signal d'adaptation, jamais un arrêt : contournement conforme aux conventions, journalisation au worklog (cause, solution, coût #token), reprise à l'étape en échec. Le wipe inter-sessions est un cas documenté : ré-exécuter ce pipeline depuis l'étape 2 (le corpus `@mon-ecosysteme/` est la source de vérité restaurable).

### §3.5 Étape 9-bis — Garde règle d'or n°8 : aucun prompt maître installé comme forme installée (v1.9.0, Task 49)
Le contrôle vérifie MÉCANIQUEMENT que l'installation n'a déployé aucune forme installée depuis les prompts maîtres : (a) 0 fichier `PROMPT-MAITRE-*` sous `skills/<skill>/` hors corpus autorisés (`@mon-ecosysteme/`, `@PM-SKILLS/`, `@historique/`, `@photos/`) ; (b) toute forme installée sous `skills/` (hors dossiers `@`) porte un `SKILL.md` — un dossier de forme installée sans `SKILL.md` signale une installation depuis les prompts maîtres (règle zéro) ; (c) garantie structurelle : les sources de déploiement du pipeline sont EXCLUSIVEMENT les formes certifiées du clone (`$REPO/skills/<skill>/`, corpus `@mon-ecosysteme/`, registre KB, outillage `scripts/`) — `@PM-SKILLS/` n'est jamais source d'installation ni déployé par le pipeline (sa présence sur un profil miroir plein-arbre du dépôt est du contenu du dépôt, jamais une installation PM INSTALL) ; la garde est portée par l'installateur (`install-ecosysteme-local.sh`) en fin d'exécution — exit 1 à toute dérive. Toute dérive = correction puis re-certification complète (§3.3) AVANT toute autre action — la source de vérité reste la forme installée `skills/<skill>/SKILL.md` (règle zéro, registre KB `skills/KNOWLEDGE.md`).

## §4 — Interactions mobilisées par le pipeline (cartographie T2)

| Interaction | Mobilisée aux étapes | Nature |
|-------------|----------------------|--------|
| gen-plan —invoque→ correct-work | 3, 9(b) | E1 + hook E8 + contrôle par phase |
| gen-plan —utilise→ clone-chat | 3, 11 | E4, E15 (optionnel) |
| gen-plan —garde-fous→ refactor-guard | 6 | Hook E13 — installation de la 4e famille (décision D009) |
| correct-work —utilise→ gen-plan | 4, 9(b) | Plan de vérification (obligatoire, dernière version) |
| correct-work —vérifie→ clone-chat | 5, 11 | Mode CIBLE (drifts) |
| clone-chat —enrichit→ KNOWLEDGE.md | 7, 11 | Descriptions §2 |
| skills-inventory —scanne→ KNOWLEDGE.md | 7 | Registre source |
| install-ecosystem —utilise→ infrastructure | 2-8 | Déploiement P6-P7 |
| gen-plan —délègue→ prompt-engineering | 0-11 | Optimisation fine des prompts |
| correct-work —délègue→ alias-eco | 4, 9(b) | Mode PROJET — tenue du registre des phrases récurrentes de la discussion analysée (v1.8.0) |

## §5 — Relations

| Avec | Nature | Détails |
|------|--------|---------|
| PROMPT-MAITRE-SHARED.md | Socle | Conventions, variables, registre relations (§3.1), méthode prompt-engineering (§7) |
| (fusion v1.1.0) | Périmètre absorbé | INSTALL-ECOSYSTEME.md v1.0.0 supprimé 2026-10-02 — son périmètre est porté par le §A de ce fichier ; recréer un second installateur est interdit (R4) |
| PM gen-plan le plus récent | Spécification | Étape 3 (méthode-mère prompt-engineering, §1.9) |
| PM correct-work le plus récent | Spécification | Étape 4 + arbitre étape 9(b) |
| PM clone-chat le plus récent | Spécification | Étape 5 + clôture étape 11 |
| PM refactor-guard le plus récent | Spécification | Étape 6 (4e famille — décision D009, installation N0) |
| PROMPT-ULTRA-MAITRE-ORCHESTRATION.md | Route à l'usage (généré idempotent) | Point d'entrée d'orchestration globale — route chaque demande vers les PMs/skills sans dupliquer leur contenu (v1.0.0, 2026-10-02) ; ce fichier reste la source d'INSTALLATION, l'orchestrateur ne remplace aucun PM |
| README.md | Documentation | §9 architecture, §10 workflows, §12 verify-cross, §13 canal R-1 |

## §6 — Maintenance

- Toute évolution du périmètre (nouveau PM, nouveau skill) se traduit par : mise à jour de la table §2 + du §A + entrée KNOWLEDGE.md + cross-references bidirectionnelles (SHARED §3.2).
- L'ordre des étapes 3-5 suit le précédent P4-a/P4-b/P4-c ; il ne doit être modifié qu'avec un changement de contrat documenté (SHARED §3.2 règle 5).
- Ce fichier est l'UNIQUE source d'installation (documentaire et orchestration) : il ne détient pas la méthode prompt-engineering (fonction héritée, SHARED §7), ne remplace pas les §5 des PMs, et la recréation d'un fichier d'installation parallèle est interdite (R4 anti-duplication — leçon de la fusion v1.1.0).

## §7 — Historique

| Version | Date | Changements |
|---------|------|-------------|
| v1.10.9 | 2026-11-29 | KO-L004 v1.1.0 — génération mécanique du PM à toute montée de version (`scripts/generer-pm-skill.py`) : clone-chat v2.0.2→v2.3.2 ; recalibrage croisé : SHARED v1.7.48 (§6.1), §2ter, §A.3 |
| v1.10.8 | 2026-11-28 | KO-L004 v1.1.0 — génération mécanique du PM à toute montée de version (`scripts/generer-pm-skill.py`) : gen-plan v3.48.0→v3.49.0 ; recalibrage croisé : SHARED v1.7.47 (§6.1), §2ter, §A.3 ; complément Task 12 (précision propriétaire trace 1a21e38435b96641 — audit de déduplication rôles/objectifs) : note de frontière §3.2-c `sweep-entetes-shared.py` (RÉPARATION §0 au bootstrap) ↔ `sync-context-block.py` (INJECTION §0 à la génération — skill script-mon-ecosysteme-infrastructure, rôles complémentaires, aucune fusion) + alignement règle d'or n°9 ↔ É1-INSTALL v3.49.0 (rétablissement GRADUÉ : fermeture MINIMALE adaptée au plan quand les piliers sont sains, voie complète 4 temps sinon — documenté gen-plan §1.16 + regles-or.md) |
| v1.10.7 | 2026-11-28 | Task 12 (session web-220878ed, directive trace 1a21e208f489f7f5 — « analyse mon fichier PM INSTALL … le corriger et de l'optimiser pour qu'il n'y ait pas les mêmes erreurs ou échecs les prochaines fois ») : 5 correctifs structurels d'extinction de classes récidives — **C1** §3.2-d garde AMORÇABLE (shim `scripts/ensure-installed.py` → repli bootstrap canonique si `skills/gen-plan/` absent, anti-récursion `ECO_REPLI_ACTIF`, mode test `ECO_SIMULER` — fin de l'œuf-et-la-poule : le constat Task 12 montrait le shim cassé en traceback au lieu de réparer l'amnésie) ; **C2** étape 3-bis sweep §0 au bootstrap (`scripts/sweep-entetes-shared.py` — alignement mécanique des en-têtes §0 sur le SHARED vivant, extinction classe récidive « §0 STALE » réinjectée plateforme Tasks 11-12 : asr/llm/tts/vlm v1.7.44 + mise-en-page v1.7.40 → FAIL certification 59/60, boucle E12-E13 manuelle à chaque session) ; **C3** préflight `core.fileMode false` (extinction dérive mode-only 2874 fichiers, Task 11) ; **C4** pin descendant-tolérant : fetch systématique + rapport ahead/behind au préflight (fin des divergences origin/main silencieuses — Task 11 : 8 commits devant découverts manuellement) ; **C5** vérification SEEDS-FIRST §2bis (les 3 seeds vérifiés avant le scan KB — cas réel Task 12 : gen-plan/correct-work absents du profil hôte) ; recalibrage §2ter/§A.3 (correct-work v2.12.1, refactor-guard v1.8.2 — stale v1.10.6 résorbé) + socle += `scripts/sweep-entetes-shared.py` + NOTE FLUX (éditer dépôt → committer → bootstrap) |
| v1.10.6 | 2026-11-26 | KO-L004 v1.1.0 — génération mécanique du PM à toute montée de version (`scripts/generer-pm-skill.py`) : gen-plan v3.47.0→v3.48.0 ; recalibrage croisé : SHARED v1.7.46 (§6.1), §2ter, §A.3 |
| v1.10.5 | 2026-11-22 | KO-L004 v1.1.0 — génération mécanique du PM à toute montée de version (`scripts/generer-pm-skill.py`) : gen-plan v3.46.0→v3.47.0 ; recalibrage croisé : SHARED v1.7.45 (§6.1), §2ter, §A.3 |
| v1.10.4 | 2026-11-22 | KO-L004 v1.1.0 — génération mécanique du PM à toute montée de version (`scripts/generer-pm-skill.py`) : gen-plan v3.45.0→v3.46.0 ; recalibrage croisé : SHARED v1.7.44 (§6.1), §2ter, §A.3 |
| v1.10.3 | 2026-11-20 | KO-L004 v1.1.0 — génération mécanique du PM à toute montée de version (`scripts/generer-pm-skill.py`) : gen-plan v3.44.0→v3.45.0 ; recalibrage croisé : SHARED v1.7.43 (§6.1), §2ter, §A.3 |
| v1.10.2 | 2026-11-20 | KO-L004 v1.1.0 — génération mécanique du PM à toute montée de version (`scripts/generer-pm-skill.py`) : correct-work v2.11.0→v2.12.0 ; recalibrage croisé : SHARED v1.7.42 (§6.1), §2ter, §A.3 |
| v1.10.1 | 2026-11-20 | KO-L004 v1.1.0 — génération mécanique du PM à toute montée de version (`scripts/generer-pm-skill.py`) : gen-plan v3.43.0→v3.44.0 ; recalibrage croisé : SHARED v1.7.41 (§6.1), §2ter, §A.3 |
| v1.10.0 | 2026-11-19 | Task 107 — GO-1 (directive propriétaire trace 1a1efebf27dcbafd, feuille de route §8 du rapport Task 105) : promotion de la voie consolidée en ENTRÉE CANONIQUE du bootstrap de session — §3.2(c) ajouté (point d'entrée unique `scripts/bootstrap-ecosysteme.py`, orchestration R4 des exécutants canoniques, gains mesurés campagne Task 105 : −83,3 % tours / −97,6 % octets sans perte de garantie) ; §2ter +1 ligne socle ; §A.3 étiquette instantané rafraîchie ; recalibrage croisé : SHARED v1.7.40 (§6.1 — ligne PM-INSTALL portée v1.9.16→v1.10.0) · ULTRA régénéré (install_v dérivée dynamiquement) |
| v1.9.16 | 2026-11-15 | Task 95 — S4-2 (finding R3 Task 91 G2, propositions S4 validées trace 1a1ded2a59319bb9) : extension du générateur au bloc CONTEXTE SYSTÈME — l'extrait §0-§1.2 est désormais DÉRIVÉ du SHARED vivant (mode --refresh-ctx + recalibrage étendu ; extinction de la classe de drift « §0 figé v1.7.17 ») ; étiquette §A.3 rafraîchie (v1.9.4 stale) ; ligne PM-INSTALL §6.1 SHARED portée v1.8.0→v1.9.16 |
| v1.9.15 | 2026-11-15 | KO-L004 v1.1.0 — génération mécanique du PM à toute montée de version (`scripts/generer-pm-skill.py`) : gen-plan v3.42.0→v3.43.0 ; recalibrage croisé : SHARED v1.7.38 (§6.1), §2ter, §A.3 |
| v1.9.14 | 2026-11-09 | KO-L004 v1.1.0 — génération mécanique du PM à toute montée de version (`scripts/generer-pm-skill.py`) : gen-plan v3.41.0→v3.42.0 ; recalibrage croisé : SHARED v1.7.37 (§6.1), §2ter, §A.3 |
| v1.9.13 | 2026-11-08 | KO-L004 v1.1.0 — génération mécanique du PM à toute montée de version (`scripts/generer-pm-skill.py`) : gen-plan v3.40.0→v3.41.0 ; recalibrage croisé : SHARED v1.7.36 (§6.1), §2ter, §A.3 |
| v1.9.12 | 2026-11-08 | KO-L004 v1.1.0 — génération mécanique du PM à toute montée de version (`scripts/generer-pm-skill.py`) : gen-plan v3.39.0→v3.40.0 ; recalibrage croisé : SHARED v1.7.35 (§6.1), §2ter, §A.3 |
| v1.9.11 | 2026-11-08 | Task 76 (faille F5) — étiquette de date §2ter rafraîchie (« au 2026-11-07 », date du dernier recalibrage v1.9.10 — l'étiquette était restée « au 2026-10-12 » alors que la table des versions était à jour) ; cause racine résorbée : `scripts/generer-pm-skill.py` rafraîchit désormais l'étiquette à chaque recalibrage §2ter |
| v1.9.10 | 2026-11-07 | KO-L004 v1.1.0 — génération mécanique du PM à toute montée de version (`scripts/generer-pm-skill.py`) : gen-plan v3.38.0→v3.39.0 ; recalibrage croisé : SHARED v1.7.34 (§6.1), §2ter, §A.3 |
| v1.9.9 | 2026-11-07 | KO-L004 v1.1.0 — génération mécanique du PM à toute montée de version (`scripts/generer-pm-skill.py`) : gen-plan v3.37.2→v3.38.0 ; recalibrage croisé : SHARED v1.7.33 (§6.1), §2ter, §A.3 |
| v1.9.8 | 2026-11-07 | KO-L004 v1.1.0 — génération mécanique du PM à toute montée de version (`scripts/generer-pm-skill.py`) : gen-plan v3.37.1→v3.37.2 ; recalibrage croisé : SHARED v1.7.32 (§6.1), §2ter, §A.3 |
| v1.9.7 | 2026-11-07 | KO-L004 v1.1.0 — génération mécanique du PM à toute montée de version (`scripts/generer-pm-skill.py`) : gen-plan v3.37.0→v3.37.1 ; recalibrage croisé : SHARED v1.7.31 (§6.1), §2ter, §A.3 |
| v1.9.6 | 2026-11-07 | KO-L004 v1.1.0 — génération mécanique du PM à toute montée de version (`scripts/generer-pm-skill.py`) : gen-plan v3.36.0→v3.37.0 ; recalibrage croisé : SHARED v1.7.30 (§6.1), §2ter, §A.3 |
| v1.9.5 | 2026-11-07 | KO-L004 v1.1.0 — génération mécanique du PM à toute montée de version (`scripts/generer-pm-skill.py`) : gen-plan v3.35.2→v3.36.0 ; recalibrage croisé : SHARED v1.7.29 (§6.1), §2ter, §A.3 |
| v1.9.4 | 2026-11-07 | KO-L004 v1.1.0 — génération mécanique du PM à toute montée de version (`scripts/generer-pm-skill.py`) : correct-work v2.9.0→v2.11.0 ; recalibrage croisé : SHARED v1.7.28 (§6.1), §2ter, §A.3 |
| v1.9.3 | 2026-11-06 | KO-L004 v1.1.0 — génération mécanique du PM à toute montée de version (`scripts/generer-pm-skill.py`) : gen-plan v3.35.1→v3.35.2 ; recalibrage croisé : SHARED v1.7.25 (§6.1), §2ter, §A.3 |
| v1.9.2 | 2026-11-06 | KO-L004 v1.1.0 — génération mécanique du PM à toute montée de version (`scripts/generer-pm-skill.py`) : gen-plan v3.35.0→v3.35.1 ; recalibrage croisé : SHARED v1.7.24 (§6.1), §2ter, §A.3 |
| v1.9.1 | 2026-11-05 | KO-L004 v1.1.0 — génération mécanique du PM à toute montée de version (`scripts/generer-pm-skill.py`) : gen-plan v3.34.0→v3.35.0 ; recalibrage croisé : SHARED v1.7.23 (§6.1), §2ter, §A.3 |
| v1.9.0 | 2026-11-04 | Task 49 (session web-c30e6506, directive propriétaire — gen-plan(step)) : **codification de la règle d'or n°8 « PM INSTALL installe toujours les formes installées, jamais les prompts maîtres »** (règle portée par gen-plan v3.34.0 §1.5) : note §2 (installation exclusive des formes certifiées `skills/<skill>/`), contrôle §3.5 « aucun PM installé comme forme installée » (0 `PROMPT-MAITRE-*` hors corpus autorisés, 0 déploiement `@PM-SKILLS/`, garde dans l'installateur — exit 1 à toute dérive), §A.1 hors-périmètre explicite ; **renommage `skills/PM skills/` → `skills/@PM-SKILLS/`** (git mv, 107 dossiers) + adaptation `scripts/p2-prompt-maitre.py` (générateur des miroirs — chemin, docstring, titre README index) + rafraîchissement des miroirs périmés (générateur idempotent — incohérence d'époque v3.28.1 vs v3.33.1 résorbée, directive propriétaire) ; instantané §A.3 rafraîchi (v1.9.0, 2026-11-04) ; CASCADE PRÉALABLE : v1.8.16 (auto-recalibrage gen-plan v3.33.1→v3.34.0, KO-L004 v1.1.0 `scripts/generer-pm-skill.py`) |
| v1.8.16 | 2026-11-04 | KO-L004 v1.1.0 — génération mécanique du PM à toute montée de version (`scripts/generer-pm-skill.py`) : gen-plan v3.33.1→v3.34.0 ; recalibrage croisé : SHARED v1.7.22 (§6.1), §2ter, §A.3 |
| v1.8.15 | 2026-11-04 | KO-L004 v1.1.0 — génération mécanique du PM à toute montée de version (`scripts/generer-pm-skill.py`) : correct-work v2.8.0→v2.9.0 ; recalibrage croisé : SHARED v1.7.21 (§6.1), §2ter, §A.3 |
| v1.8.14 | 2026-11-04 | KO-L004 v1.1.0 — génération mécanique du PM à toute montée de version (`scripts/generer-pm-skill.py`) : gen-plan v3.33.0→v3.33.1 ; recalibrage croisé : SHARED v1.7.20 (§6.1), §2ter, §A.3 |
| v1.8.13 | 2026-11-04 | KO-L004 v1.1.0 — génération mécanique du PM à toute montée de version (`scripts/generer-pm-skill.py`) : gen-plan v3.32.0→v3.33.0 ; recalibrage croisé : SHARED v1.7.19 (§6.1), §2ter, §A.3 |
| v1.8.12 | 2026-11-02 | KO-L004 v1.1.0 — génération mécanique du PM à toute montée de version (`scripts/generer-pm-skill.py`) : gen-plan v3.31.0→v3.32.0 ; recalibrage croisé : SHARED v1.7.18 (§6.1), §2ter, §A.3 |
| v1.8.11 | 2026-11-01 | KO-L004 v1.1.0 — génération mécanique du PM à toute montée de version (`scripts/generer-pm-skill.py`) : gen-plan v3.30.0→v3.31.0 ; recalibrage croisé : SHARED v1.7.17 (§6.1), §2ter, §A.3 |
| v1.8.10 | 2026-10-31 | KO-L004 v1.1.0 — génération mécanique du PM à toute montée de version (`scripts/generer-pm-skill.py`) : gen-plan v3.29.0→v3.30.0 ; recalibrage croisé : SHARED v1.7.16 (§6.1), §2ter, §A.3 |
| v1.8.9 | 2026-10-31 | KO-L004 v1.1.0 — génération mécanique du PM à toute montée de version (`scripts/generer-pm-skill.py`) : gen-plan v3.28.2→v3.29.0 ; recalibrage croisé : SHARED v1.7.15 (§6.1), §2ter, §A.3 |
| v1.8.8 | 2026-10-30 | KO-L004 v1.1.0 — génération mécanique du PM à toute montée de version (`scripts/generer-pm-skill.py`) : gen-plan v3.28.1→v3.28.2 ; recalibrage croisé : SHARED v1.7.14 (§6.1), §2ter, §A.3 |
| v1.8.7 | 2026-10-26 | KO-L004 v1.1.0 — génération mécanique du PM à toute montée de version (`scripts/generer-pm-skill.py`) : gen-plan v3.28.0→v3.28.1 ; recalibrage croisé : PM-INSTALL v1.8.7 (§2ter/§A.3 — drift hérité v3.26.0 résorbé), SHARED v1.7.13 §6.1 (complétion agent — le générateur s'arrête en NO-OP sur corpus déjà cohérent, leçon consignée) ; tâches 3-5 recalibration #token (coefficients profil frais local ×3-4 + API en masse ×2-3, session web-eb6c8580) |
| v1.8.6 | 2026-10-24 | KO-L004 v1.1.0 — génération mécanique du PM à toute montée de version (`scripts/generer-pm-skill.py`) : gen-plan v3.25.0→v3.26.0 ; recalibrage croisé : SHARED v1.7.13 (§6.1), §2ter, §A.3 |
| v1.8.5 | 2026-10-23 | KO-L004 v1.1.0 — génération mécanique du PM à toute montée de version (`scripts/generer-pm-skill.py`) : gen-plan v3.24.0→v3.25.0 ; recalibrage croisé : SHARED v1.7.12 (§6.1), §2ter, §A.3 |
| v1.8.4 | 2026-10-23 | KO-L004 v1.1.0 — génération mécanique du PM à toute montée de version (`scripts/generer-pm-skill.py`) : gen-plan v3.23.2→v3.24.0 ; recalibrage croisé : SHARED v1.7.11 (§6.1), §2ter, §A.3 |
| v1.8.3 | 2026-10-23 | KO-L004 v1.1.0 — cascade alias-eco v1.1.0→v1.2.0 (grammaire B mécanique --trigger + attribution OPT-TRIO ; v1.1.0 = Description Optimization clause d'exclusion) : §A.3 instantané recalibré — Task 25bis/25ter, session web-fdf5963c, GO propriétaire |
| v1.8.2 | 2026-10-23 | KO-L004 v1.1.0 — génération mécanique du PM à toute montée de version (`scripts/generer-pm-skill.py`) : refactor-guard v1.8.0→v1.8.1 ; recalibrage croisé : SHARED v1.7.10 (§6.1), §2ter, §A.3 |
| v1.8.1 | 2026-10-23 | KO-L004 v1.1.0 — génération mécanique du PM à toute montée de version (`scripts/generer-pm-skill.py`) : refactor-guard v1.7.1→v1.8.0 ; recalibrage croisé : SHARED v1.7.9 (§6.1), §2ter, §A.3 |
| v1.8.0 | 2026-10-23 | Directive propriétaire (session web-fdf5963c, Task 18 — « optimise le système d'installation en regénérant, toutes disciplines et refactoring » + prérequis A « assemble au lieu d'installer ») : MÉCANISME DUAL d'installation codifié — §3.2 réécrit : (a) installation DIRECTE des formes certifiées du dépôt = voie PAR DÉFAUT (exécutant canonique scripts/eco_install_pipeline.py — chemin REPO paramétrable, pin descendant-tolérant), (b) assemblage depuis les PMs = voie BOOTSTRAP (les §5 des PMs demeurent la spécification de la forme — 4 PMs familles régénérés mécaniquement KO-L004 avec note §5 mécanisme dual : gen-plan v3.23.2, correct-work v2.8.0, clone-chat v2.0.2, refactor-guard v1.7.1) ; intégration alias-eco (skill v1.0.0 — registre d'alias $<ALIAS>, déclencheurs « alias-eco »/« liste mes alias »/« alias-eco (chat) », registre JSON @historique/@Alias/, délégation correct-work v2.8.0 mode PROJET) au périmètre (§2bis, §4, §A.3) ; §1 #2 et §2 recalibrés |
| v1.7.2 | 2026-10-23 | KO-L004 v1.1.0 — génération mécanique du PM à toute montée de version (`scripts/generer-pm-skill.py`) : gen-plan v3.23.1→v3.23.2 · correct-work v2.7.0→v2.8.0 · clone-chat v2.0.1→v2.0.2 · refactor-guard v1.7.0→v1.7.1 ; recalibrage croisé : SHARED v1.7.8 (§6.1), §2ter, §A.3 |
| v1.7.1 | 2026-10-11 | KO-L004 v1.1.0 — génération mécanique du PM à toute montée de version (`scripts/generer-pm-skill.py`) : clone-chat v2.0.0→v2.0.1 ; recalibrage croisé : SHARED v1.7.7 (§6.1), §2ter, §A.3 |
| v1.7.0 | 2026-10-12 | Directive propriétaire (session web-b4d7dd19 — gen-plan(step), « vérifie aussi que PM-INSTALL installe bien toutes les disciplines, ainsi que tous les éléments nécessaires pour faire du refactoring ; si ce n'est pas le cas, fais en sorte qu'il le fasse ») : étape 6 refactor-guard ajoutée au pipeline (10→11 étapes) — le 4e PM famille D009 est désormais installé depuis le corpus (fin de l'exclusion « hors pipeline 3-5 » ; §2ter/§3.2/§3.3/§4/§5/§A.2 recalibrés) ; périmètre COMPLET défini explicitement = formes installées de toutes les entrées du registre KB courant (8 disciplines n°54/n°55 + outil refactoring-test + 4e famille refactor-guard incluses) ; fermeture MINIMALE « à date » étendue +6 éléments (fleet-engineering, memory-engineering, spec-driven-development, refactoring-engineering, refactoring-test, refactor-guard) ; §A.3 +6 entrées extensions + instantané courant refactor-guard v1.7.0 ; socle §2ter +1 ligne (`scripts/refactoring-test-graph.py` — outil n°55) ; recalibrage croisé KO-L004 : SHARED v1.7.6 (§3.2/§6.1), ULTRA régénéré (11 étapes, install_v dynamique), propagate-context v1.7.6, README v2.1.6, SYNC-CONTEXT v1.4.8, archive rescellée round-trip 9/9 |
| v1.6.5 | 2026-10-12 | Décision propriétaire D009 (Task 9, session web-b4d7dd19 — gen-plan(step)) : 4e famille refactor-guard — PM canonique PROMPT-MAITRE-REFACTOR-GUARD-v1.7.0 au corpus (bootstrap — PMs de la lignée externe ACCEPTÉS non portés, R4) ; generer-pm-skill.py 3→4 familles ; §2ter +1 ligne REFACTOR-GUARD, §2quater 3→4 familles, référence §1 alignée |
| v1.6.4 | 2026-10-11 | KO-L004 v1.1.0 — génération mécanique du PM à toute montée de version (`scripts/generer-pm-skill.py`) : gen-plan v3.23.0→v3.23.1 ; recalibrage croisé : SHARED v1.7.4 (§6.1), §2ter, §A.3 |
| v1.6.3 | 2026-10-11 | KO-L004 v1.1.0 — génération mécanique du PM à toute montée de version (`scripts/generer-pm-skill.py`) : gen-plan v3.22.1→v3.23.0 ; recalibrage croisé : SHARED v1.7.3 (§6.1), §2ter, §A.3 |
| v1.6.2 | 2026-10-11 | KO-L004 v1.1.0 — génération mécanique du PM à toute montée de version (`scripts/generer-pm-skill.py`) : gen-plan v3.22.0→v3.22.1 ; recalibrage croisé : SHARED v1.7.2 (§6.1), §2ter, §A.3 |
| v1.6.1 | 2026-10-11 | KO-L004 v1.1.0 — génération mécanique du PM à toute montée de version (`scripts/generer-pm-skill.py`) : gen-plan v3.21.0→v3.22.0 ; recalibrage croisé : SHARED v1.7.1 (§6.1), §2ter, §A.3 |
| v1.6.0 | 2026-10-09 | Directive KO-L004 v1.1.0 (gen-plan §1.15, matérialisation M4 — session web-b93f42fa) : §2quater — génération automatique du PM à toute montée de version des 3 familles (`scripts/generer-pm-skill.py` : substitutions verrouillées méthode B1, garde R2, recalibrage croisé SHARED §6.1 + §2ter/§A.3 inclus, rapport de couverture SKILL.md↔PM, idempotent ×2 ; ex : PROMPT-MAITRE-GEN-PLAN-v3.21.0.md) ; §2ter instantané rafraîchi v1.6.0 ; §2bis référence §1.16 gen-plan v3.19.0 → v3.21.0 (recalibrage KO-L004 — occurrence réelle résorbée) ; recalibrage croisé KO-L004 : SHARED v1.6.7 (§6.1 matérialisation), check-ecosysteme-integrity.py ECO_SKILLS gen-plan 3.19.0 → 3.21.0, KNOWLEDGE.md entrée gen-plan v3.19.0 → v3.21.0, leçon L004 marqueur PATTERN v1.1.0 |
| v1.5.1 | 2026-10-09 | Règle d'or n°4 gen-plan (directive utilisateur « si tu dois utiliser un élément de mon dépôt alors clone-le à la place de lire son contenu sur mon dépôt », session web-b93f42fa) : §2ter — instantané rafraîchi gen-plan v3.20.0 → v3.21.0 (règle d'or n°4 : récupération du dépôt par clone git local, jamais lecture distante API/raw/web) ; §A.3 instantané courant v1.5.1 ; dérivation dynamique KO-L003 et garde R2 inchangées ; recalibrage croisé KO-L004 : SHARED v1.6.6 (§6.1 : gen-plan v3.21.0, PM-INSTALL v1.5.1) |
| v1.5.0 | 2026-10-09 | Directive utilisateur « faire appel à la dernière version des prompts maîtres » : §2ter — instantané explicite des PMs sources des étapes 3-5 (GEN-PLAN v3.20.0, CORRECT-WORK v2.7.0, CLONE-CHAT v2.0.0) et des fichiers de socle indispensables (SHARED, ULTRA-ORCHESTRATION, SYNC-CONTEXT, README, archive d'intégrité, arbitres, registre KB) ; dérivation dynamique KO-L003 et garde R2 conservées comme mécanique de référence ; instantané rafraîchi à chaque révision ; recalibrage croisé KO-L004 : SHARED v1.6.5 (§6.1 : gen-plan v3.20.0, PM-INSTALL v1.5.0) |
| v1.4.0 | 2026-10-03 | Directive Task 23 (gain de place disque) : §2bis profil d'installation MINIMALE — fermeture mécanique {gen-plan, correct-work, skills-inventory + liés KB/SHARED §7 + agents ULTRA/SHARED/SYNC-CONTEXT/INSTALL + outillage + KB} dérivée par `scripts/task23-install-minimale.py` (manifest `scripts/install-profile.json` : profil, fermeture, empreintes, gain mesuré) ; COMPLET demeure le défaut ; corpus `@mon-ecosysteme/` et archive d'intégrité intacts (l'élagage ne touche que l'arbre installé) ; recalibrage croisé KO-L004 : gen-plan v3.19.0 (§1.16 routage découverte + É1-INSTALL), ECO_SKILLS (gen-plan 3.19.0, skill-creator 1.1.0, version-management 1.1.0 — francisation Task 23) |
| v1.3.1 | 2026-10-02 | Résorption du cas d'espèce correct-work du §3.2 (suggestion (b), Task 16 — directive « appliquer (a) puis (b) pour résorber les écarts F1/F2/F4 », session web-8a7e5653) : PMs CORRECT-WORK v2.6.0/v2.7.0 matérialisés au corpus par diffs chirurgicaux depuis v2.5.1 (méthode B1 — script `scripts/materialise-pm-correct-work.py`, provenance de reconstitution tracée dans l'en-tête et le §7 de chaque PM, aucun faux lignage) ; CORPUS_ATTENDU 24 → 26, recalibrage croisé KO-L004 (SHARED v1.6.4 §6.1, SYNC-CONTEXT v1.4.1, orchestrateur ULTRA régénéré, archive rescellée round-trip 26/26) ; la garde R2 du §3.2 demeure pour tout état futur |
| v1.3.0 | 2026-10-02 | Directive utilisateur (déduplication « même nom, même contexte, idempotent ») : décision d'architecture v2.2 — le canal de fichiers download/ est supprimé, les 14 fichiers corpus répliqués dans download/ sont effacés (le corpus n'est publié que via l'archive d'intégrité, véhicule v2.2) ; étape 7 recalibrée (sync-download.py retiré → certification-complete.py) ; étape 9 recentrée archive + garde anti-doublons `scripts/task14-scan-doublons.py` (0 doublon attendu) ; recalibrage croisé KO-L004 : SHARED v1.6.3 (§6.1 + ligne harness), SYNC-CONTEXT v1.4.0 (une seule voie de diffusion), README v2.1.0, orchestrateur ULTRA régénéré, arbitres recalibrés (check 3 inversé, §7/§11d interactions), résorption des réserves trigger_evals (evals skill-creator + version-management équipés) |
| v1.2.0 | 2026-10-02 | Directive utilisateur (vérification préalable « continue mais avant vérifie… ») : généralisation de la dérivation dynamique « PM le plus récent » aux 3 familles — l'étape 5 et la relation §5 épinglaient clone-chat v2.0.0, incohérence avec la règle §A.3 (KO-L003) ; garde anti-rétrogradation R2 au §3.2 (cas correct-work : corpus v2.5.1 < installé v2.7.0 — la forme installée fait foi, jamais de rétrogradation, écart journalisé au worklog) ; recalibrage croisé KO-L004 : SHARED §6.1 (v1.6.2), orchestrateur régénéré (routage T1 clone-chat dynamisé), archive rescellée, canal download/ resynchronisé (dernière synchronisation avant sa suppression v1.3.0) |
| v1.1.1 | 2026-10-02 | Cross-ref §5 : PROMPT-ULTRA-MAITRE-ORCHESTRATION.md v1.0.0 (route à l'usage, généré idempotent) — complément de cohérence suite à vérification propriétaire « garder un prompt maître et le mettre à jour » : ce fichier EST le prompt maître d'installation conservé, mis à jour selon les demandes du jour (source unique, miroir supprimé, gen-plan obligatoire v2.7.0, périmètre §A absorbé) |
| v1.1.0 | 2026-10-02 | Fusion directive utilisateur : absorption du périmètre d'INSTALL-ECOSYSTEME.md v1.0.0 (supprimé) en §A — source d'installation unique ; réparation du bloc CONTEXTE SYSTÈME corrompu (table dupliquée cassée, contenu restauré depuis git @1519bbe) ; étape 2 « Miroir » révisée « Archive » (exécution décision d'architecture v2.0 : miroir skills/_prompts-maitres/ supprimé, round-trip archive v2.1 fait foi) ; invariants dynamiques recalibrés (KO-L003) : « PM le plus récent », CORPUS_ATTENDU, verdicts arbitres courants ; §A.3 versions dynamiques (anti-drift) ; criterion correct-work étape 1 : gen-plan obligatoire (couplage v2.7.0) |
| v1.0.0 | 2026-09-06 | Création (directive utilisateur) : pipeline 10 étapes issu de la cartographie des interactions ; principes de dépendance §1 ; critères de passage et arbitres §3 ; intégration règle d'or n°1 et canal R-1. Certification correct-work Mode CIBLE : PASS 31/31, 0 S1-S2, 1 S3 corrigée (note skills sans PM) |

Révision documentaire 2026-10-11 (Task 16, session web-b93f42fa — sans changement de version ni de contrat) : §2ter — les PMs historiques (15 GEN-PLAN v3.6.1→v3.19.0, 4 CORRECT-WORK v2.4.0→v2.6.0) sont archivés en `skills/@historique/prompts-maitres/` (déduplication directive propriétaire : le corpus ne porte que les dernières versions — byte-identité SHA-256 scellée, historique par skill dans `skills/@historique/historiques-par-skill/` (Task 17-B — distillation globale retirée après migration verbatim, R4 une information une source)) ; l'instantané §2ter des PMs sources (GEN-PLAN v3.21.0, CORRECT-WORK v2.7.0, CLONE-CHAT v2.0.0) est inchangé — la dérivation dynamique KO-L003 et la garde R2 demeurent la mécanique de référence.

## §A — Périmètre d'installation (absorbé d'INSTALL-ECOSYSTEME.md v1.0.0)

### §A.1 Périmètre général

Hors périmètre d'installation (règle d'or n°8, v1.9.0 — Task 49) : `skills/@PM-SKILLS/` (ex-« PM skills/ », renommé Task 49) — miroirs autonomes de prompts à usage hors écosystème (garde D010 : non lus par l'orchestration, non indexés au registre KB), jamais installés sur le profil local par ce pipeline.
26 fichiers répartis sur 4 zones (sommaire d'époque v1.0.0 conservé tel que documenté ; le détail zone-par-zone n'a jamais été développé dans le fichier source). Zones attestées par les référents : corpus prompts maîtres (`@mon-ecosysteme/`), formes installées (`skills/<skill>/`), registre KB (`skills/KNOWLEDGE.md`), outillage (`scripts/`).

### §A.2 Les 8 phases P0-P7
Note P4 (recalibrée v1.7.0) : les SKILL.md + références des 4 familles (gen-plan, correct-work, clone-chat, refactor-guard — décision D009) sont créés en suivant le §5 de chaque prompt maître (étapes 3-6 du pipeline §2). Le bootstrap install-ecosystem.py couvre P0-P3, P5-P7.

### §A.3 Registre KB cible (14 entrées d'époque + 6 extensions v1.7.0)
Règle de version (recalibrage v1.1.0, anti-drift) : la version de chaque entrée est celle du PM le plus récent présent dans le corpus au moment de l'installation (dérivation dynamique — KO-L003) ; les versions figées d'époque ci-dessous (gen-plan v3.10.0, correct-work v2.5.1, prompt-engineering v1.0.1) sont des instantanés historiques et ne doivent pas être ré-installées telles quelles si le corpus porte un PM plus récent.

Instantané courant (v1.10.9, 2026-11-29) : gen-plan v3.49.0 · correct-work v2.12.1 · clone-chat v2.3.2 · refactor-guard v1.8.2 — cf. §2ter.

| Entrée KNOWLEDGE.md | Version d'époque |
|---------------------|------------------|
| gen-plan | v3.10.0 |
| correct-work | v2.5.1 |
| clone-chat | v2.0.0 |
| skills-inventory | v1.0.0 |
| skill-creator | v1.0.0 |
| agent-creator | v1.0.0 |
| script-mon-ecosysteme-infrastructure | v1.0.0 |
| install-ecosystem | v1.0.0 |
| prompt-engineering | v1.0.1 |
| verify-by-sha | v1.0.0 |
| context-engineering | v1.0.1 |
| loop-engineering | v1.0.1 |
| graph-engineering | v1.0.1 |
| harness-engineering | v1.0.1 |

Extensions (recalibrage v1.7.0 — disciplines n°54 + discipline n°55/outil + 4e famille ; versions = instantané KB courant, dérivation dynamique KO-L003) :

| Entrée KNOWLEDGE.md | Version (instantané v1.7.0) |
|---------------------|------------------------------|
| fleet-engineering | v1.0.1 |
| memory-engineering | v1.1.1 |
| spec-driven-development | v1.0.1 |
| refactoring-engineering | v1.1.0 |
| refactoring-test | v1.0.1 |
| refactor-guard | v1.7.0 |
| alias-eco | v1.2.0 |

Catégorie (attestée) : ecosystem — les 4 dernières matérialisations sont les skills des disciplines d'exécution (socle SHARED §7, session A12) : forme installée `<discipline>/` — SKILL.md + evals/evals.json + evals/trigger_evals.json, déclenchement automatique ; matérialisations agent `_disciplines/` retirées, SHA prouvés ; « Utilisé par » : gen-plan (couche disciplines), sessions d'ingénierie ; matérialisées 2026-09-07.
