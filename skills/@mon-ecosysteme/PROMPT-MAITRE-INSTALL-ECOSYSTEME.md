# PROMPT MAÎTRE — Pipeline d'installation de l'écosystème personnel

Version : 1.10.13
Date : 2026-12-12
Fusionne : INSTALL-ECOSYSTEME.md v1.0.0 (périmètre §A — supprimé, directive utilisateur « source d'installation unique »)
Répare : le bloc CONTEXTE SYSTÈME embarqué, corrompu depuis le sync b13-r7-c (table dupliquée cassée, résolu par git @1519bbe)
Dépend : CONTEXTE SYSTÈME (embarqué ci-dessous)
Complète : UNIQUE source d'installation de l'écosystème — périmètre (§A) + ordre optimal (§2) + étendue COMPLET/MINIMALE (§2bis) + références des PMs et socle indispensable (§2ter) + génération automatique du PM à toute montée de version (§2quater, KO-L004 v1.1.0) + critères de passage (§3) + MÉCANISME DUAL (v1.8.0, §3.2 : installation directe par défaut — exécutant `scripts/eco_install_pipeline.py` ; assemblage = voie bootstrap) + alias-eco au périmètre (v1.8.0) + ENTRÉE CONSOLIDÉE CANONIQUE du bootstrap (v1.10.0, §3.2-c : `scripts/bootstrap-ecosysteme.py`, GO-1 Task 107) + 4e famille refactor-guard (v1.7.0, D009).
Référence : §2ter (instantané explicite des PMs sources et du socle — rafraîchi à chaque révision) ; la dérivation dynamique « PM le plus récent » (KO-L003) demeure la mécanique de référence ; §2quater (v1.6.0) — génération mécanique du PM (`scripts/generer-pm-skill.py`).
Fonction héritée (SHARED §7) : ce pipeline applique la méthode prompt-engineering (méthode-mère : gen-plan, PM v3.7.0 §1.9) en tant que fonction héritée — chaque étape est un artefact de prompt (entrée, instruction, arbitre, sortie).

> **FAST-PATH (P1 + P8 — validation propriétaire P2-P8, 2026-12-05)** : toute exécution de ce pipeline commence OBLIGATOIREMENT par `ensure-installed.py --check` — rc=0 → NO-OP immédiat : ne pas relire ce fichier au-delà de cet avertissement, répondre « écosystème prêt » (sortie courte `--quiet` ~30 tokens ; « à jour ? » en une lecture : `--marqueur`, P7) ; **P8** : pipeline JAMAIS exécuté en direct sans verdict de garde rc≠0 (SHARED §1.2/§3.2, gen-plan §1.16) — seuls un rc≠0 authentique ou une directive explicite (/R) ouvrent la voie complète (fermeture MINIMALE sinon — règle d'or n°9, trace 1a21e38435b96641).

---
## ⚙️ CONTEXTE SYSTÈME (Extrait SHARED v1.7.52)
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
- **Règle d'installation via la garde (P8, v1.7.49 — validation propriétaire P2-P8)** : toute demande d'installation de l'écosystème passe par la garde É1-INSTALL (`ensure-installed.py --check`, gen-plan §1.16) — le pipeline PM-INSTALL ne s'exécute JAMAIS en direct sans verdict de garde rc≠0 ; rc=0 → no-op (jamais de réinstallation) ; rc≠0 → réinstallation de fermeture MINIMALE adaptée au plan (verdict INSTALLE-POUR-PLAN) ; la voie COMPLÈTE du pipeline demeure pour un écosystème ABSENT ou ENDOMMAGÉ (règle d'or n°9, précision trace 1a21e38435b96641).
- **Tags** : préfixe `#` pour les tokens (`#token 3500`)
- **Variables** : double accolades (`{{SKILLS_ROOT}}`)

---

---

## §0 — Objet et règle zéro

Ce fichier est la **source de vérité unique de l'installation** — périmètre et ordre — pour installer l'écosystème Knowledge de façon optimale, reproductible et vérifiable. Il fusionne le contenu de `INSTALL-ECOSYSTEME.md` v1.0.0 (supprimé 2026-10-02 — fin de la double source, R4). Règle zéro et variables : portées par l'extrait CONTEXTE SYSTÈME ci-dessus (dérivé du SHARED vivant — v1.9.16) ; aucune étape ne produit d'effet public avant le passage des arbitres (§4).

## §1 — Pourquoi cet ordre (principe de dépendance)

L'ordre dérive du graphe d'interactions cartographié (README §8, SHARED §3.1) :

1. **Rien ne s'interprète sans le socle** — SHARED est l'étape 0-1.
2. **Rien ne s'installe depuis une source non authentifiée** — formes certifiées du DÉPÔT (garde R2 + arbitres) ou assemblage depuis les PMs du corpus authentifié (archive scellée) → intégrité étape 2.
3. **L'archive garantit la byte-identité** — round-trip `download/mon-ecosysteme_archive.zip` → étape 2.
4. **gen-plan avant les skills qu'il orchestre** — correct-work et clone-chat s'enregistrent auprès d'un gen-plan présent → étape 3.
5. **correct-work et clone-chat après gen-plan** — direction de dépendance dominante (gen-plan —invoque→ correct-work) → étapes 4-5.
6. **Le registre KB après les skills** — une entrée sans skill installé est une référence morte → étape 7.
7. **L'outillage avant la certification** — les arbitres vérifient l'état installé → étape 8.
8. **Rien ne se publie sans certification** — archives produites après verdicts PASS (canal download/ supprimé, décision v2.2) → étapes 9-10.

## §2 — Le pipeline en 11 étapes (ordre d'exécution optimal)

| # | Étape | Source → Destination | Arbitre | Critère de passage |
|---|-------|----------------------|---------|--------------------|
| 0 | **Contexte** | Lire PROMPT-MAITRE-SHARED.md (§0-§7) | — | Conventions, variables, relations connues |
| 1 | **Corpus** | Vérifier `@mon-ecosysteme/` (invariant `CORPUS_ATTENDU` du checker) | SHAs corpus ↔ archive (check-ecosysteme-integrity.py) | N/N présents, byte-identité OK |
| 2 | **Archive** | Round-trip `download/mon-ecosysteme_archive.zip` ↔ corpus (miroir supprimé v2.0 ; canal download/ supprimé v2.2) | check-ecosysteme-integrity.py §2 | corpus ⊆ archive byte-identique |
| 3 | **gen-plan** | PM gen-plan le plus récent §5 → `skills/gen-plan/` (SKILL.md + `references/` + `evals/`) | Checks §6 du PM | Lignes ±tolérance ; refs présentes ; JSON valide |
| 4 | **correct-work** | PM correct-work le plus récent §5 → `skills/correct-work/SKILL.md` (assemblage §4+§A+§1+§2+§3+§10) | Checks §6 du PM | ~200-400 L ; 3 modes ; 5 étapes |
| 5 | **clone-chat** | PM clone-chat le plus récent §5 → `skills/clone-chat/SKILL.md` + `références/clone-template.md` (§9.1) | Checks §6 du PM | ~300-450 L ; 7+1 étapes ; template présent |
| 6 | **refactor-guard** | PM refactor-guard le plus récent §5 → `skills/refactor-guard/` (4e famille D009 — installation N0, `enabled: false`) | Checks §6 du PM | 11 scripts stdlib + 2 references + 2 evals ; self-tests 79/79 |
| 7 | **Registre KB** | §A.3 (ce fichier) → `skills/KNOWLEDGE.md` (entrées écosystème cibles — §A.3 d'époque + extensions v1.7.0) | Compte d'entrées + formats §2.2 SHARED | ≥ 14 entrées, versions = règle §A.3 (instantané courant inclus) |
| 8 | **Outillage** | Déployer `scripts/` : verify-cross.py, check-ecosysteme-integrity.py, certification-complete.py, arbitres dédiés | python -c import (syntaxe) | scripts exécutables |
| 9 | **Certification** | Exécuter dans l'ordre : (a) verify-cross.py → (b) correct-work Mode PROJET → (c) check-ecosysteme-integrity.py | Les 3 arbitres eux-mêmes | 0 FAIL ; 0 S1-S2 ; N/N byte-identique |
| 10 | **Publication** | Archive zip (round-trip byte-identique) + worklog — canal download/ supprimé (décision v2.2, garde `scripts/task14-scan-doublons.py`) | Round-trip + scan doublons 0 | N/N round-trip OK ; 0 doublon download/ |
| 11 | **Clôture** | clone-chat (archivage session) + KNOWLEDGE.md si nouveau skill | 8 checks S1-S8 clone-chat | Clone scellé, idempotent |

Note (règle d'or n°8, v1.9.0) : le pipeline installe EXCLUSIVEMENT les formes installées certifiées `skills/<skill>/` — JAMAIS les prompts maîtres (`@mon-ecosysteme/`, `@PM-SKILLS/` ni miroirs) ; garantie MÉCANIQUE (§3.5 + garde installateur — exit 1 à toute dérive).

Note (mécanisme dual, v1.8.0) : les étapes 3-6 s'exécutent par installation DIRECTE des formes certifiées du dépôt (voie par défaut, §3.2-a) ; la colonne « Source → Destination » décrit la voie bootstrap (§3.2-b) ; depuis KO-L004 v1.1.0 la génération est SKILL.md → PM et le dépôt porte les formes certifiées — l'installation directe est la voie judicieuse quand le dépôt est disponible.

Note (CIBLE, 2026-09-06 ; v1.7.0) : les skills sans PM propre (`skills-inventory`, `skill-creator`, `agent-creator`, `fullstack-dev`) existent comme entrées KB mobilisées à l'exécution ; les 8 disciplines + trio refactoring + `prompt-engineering` ont des formes installées matérielles — périmètre COMPLET (§2bis) via le registre KB.

Note (recalibrage v1.1.0) : comptes et versions d'époque remplacés par des invariants dynamiques (KO-L003) — `CORPUS_ATTENDU` du checker fait foi ; « PM le plus récent » dérivé du listing réel ; critères numériques = verdicts des arbitres courants.

## §2bis — Étendue d'installation : profils COMPLET (défaut) et MINIMALE (v1.4.0, Task 23)

**Objet** : profil MINIMALE = éléments nécessaires à `gen-plan`, `correct-work`, `skills-inventory` (+ liés) et agents ULTRA/SHARED/SYNC-CONTEXT. **SEEDS-FIRST (v1.10.7, C5)** : les 3 seeds vérifiés EN PREMIER — une absence de seed déclenche la réinstallation canonique (§3.2) AVANT tout scan KB (§3.2-d).

**Fermeture MINIMALE (définition normative)** — l'union de :
- les 3 skills fonctionnelles : `gen-plan/`, `correct-work/`, `skills-inventory/` (formes installées complètes : SKILL.md + `references/` + `evals/` + `scripts/`) ;
- leurs éléments liés, dérivés MÉCANIQUEMENT (jamais figés — KO-L003) : dépendances déclarées (frontmatter + KB « Dépend de ») et affectations SHARED §7 — à date : `resource-monitor`, `prompt-engineering`, les 4 disciplines d'exécution (context/loop/graph/harness), les 5 disciplines n°54/n°55/56 (fleet, memory, spec-driven, refactoring-engineering, agent-engineering), `refactoring-test`, `refactor-guard`, `knowledge-observer`, `audit-provenance`, `skill-creator`, `agent-creator`, `script-creator`, `script-reviewer`, `script-mon-ecosysteme-infrastructure`, `skill-finder-cn`, `alias-eco` ;
- les agents requis : `PROMPT-ULTRA-MAITRE-ORCHESTRATION.md`, `PROMPT-MAITRE-SHARED.md`, `SYNC-CONTEXT.md`, plus `PROMPT-MAITRE-INSTALL-ECOSYSTEME.md` (véhicule de la réinstallation D006) et `PROMPT-MAITRE-REFACTOR-GUARD-v<version>.md` (4e famille — source de l'étape 6, décision D009) ;
- l'outillage et le registre : `scripts/` (arbitres, certification-complete.py, G-RES, ensure-installed.py, task23-install-minimale.py (archivé : `scripts/_archive/`), refactoring-test-graph.py) et `skills/KNOWLEDGE.md` (source de vérité).

**Propriétés** : COMPLET demeure le DÉFAUT et couvre les formes installées de TOUTES les entrées KB (8 disciplines + trio refactoring + 4e famille incluses) ; la fermeture MINIMALE est calculée par `scripts/_archive/task23-install-minimale.py` (manifeste `scripts/install-profile.json` : profil, fermeture, empreintes, gain mesuré) ; corpus `@mon-ecosysteme/` et archive d'intégrité restent TOUJOURS complets — l'élagage ne s'applique qu'à l'arbre installé.

## §2ter — Références explicites des PMs les plus récents et du socle indispensable (instantané v1.7.0, 2026-10-12)

**Objet** : instantané explicite des PMs sources mobilisés aux étapes 3-6 (gen-plan, correct-work, clone-chat, refactor-guard — D009) et des fichiers de socle indispensables ; complète sans les remplacer les mécanismes dynamiques (dérivation « PM le plus récent » KO-L003 = mécanique de référence, garde R2) ; rafraîchi à chaque révision.

### PMs sources des étapes 3-6 (dernières versions au 2026-12-18)

| Famille | PM source explicite (dernière version du corpus) | Version skill cible | Étape |
|---------|--------------------------------------------------|---------------------|-------|
| gen-plan | `PROMPT-MAITRE-GEN-PLAN-v3.53.0.md` | gen-plan v3.53.0 | 3 |
| correct-work | `PROMPT-MAITRE-CORRECT-WORK-v2.12.2.md` | correct-work v2.12.2 | 4 |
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
| `scripts/refactoring-test-graph.py` | Outil n°55 — graphe d'interactions (blast radius) | Usage refactoring (pré-vol/post-vol) |
| `scripts/install-ecosystem.py` · `ensure-installed.py` · `scripts/_archive/task23-install-minimale.py` | Bootstrap, réinstallation garantie (garde É1-INSTALL), profil MINIMALE (outil calcul fermé archivé — manifeste `scripts/install-profile.json` vivant) | Étapes 3-8 |
| `scripts/bootstrap-ecosysteme.py` | ENTRÉE CONSOLIDÉE CANONIQUE du bootstrap de session (GO-1 Task 107 — 1 commande : préflight git → dry-run → installation → sweep §0 → certification → É1-INSTALL) | Toutes étapes |
| `scripts/sweep-entetes-shared.py` | Balayage §0 — alignement mécanique des en-têtes §0 sur le SHARED vivant (v1.10.7 C2). **Frontière R4 (v1.10.8)** : RÉPARATION §0 au bootstrap — DISTINCT de `sync-context-block.py` (INJECTION §0 à la GÉNÉRATION, skill script-mon-ecosysteme-infrastructure) — rôles complémentaires, aucune fusion | Étape installation (bootstrap 3-bis) |
| `skills/KNOWLEDGE.md` | Registre KB — source de vérité de l'état installé | Étape 7 |

**Versions historiques (jamais sources d'installation)** : les PMs antérieurs sont archivés (Task 16, 2026-10-11 — directive « ne garder que la dernière version ») dans `skills/@historique/prompts-maitres/` (byte-identité SHA-256 scellée ; historique par skill : `skills/@historique/historiques-par-skill/`) — les étapes 3-6 ne les mobilisent jamais (garde R2 ; SYNC-CONTEXT v1.4.2 rétro-compatibilité R2).

## §2quater — Génération automatique du PM à toute montée de version (v1.6.0, 2026-10-09)

**Directive KO-L004 v1.1.0 (gen-plan §1.15 — matérialisation M4)** : chaque montée de version d'un skill des 4 familles (D009) génère MÉCANIQUEMENT — avant toute certification — le PM `PROMPT-MAITRE-<famille>-v<version>.md` dans `@mon-ecosysteme/` ; aucun PM n'est rédigé à la main (le script génère, l'agent ne complète que les deltas sémantiques).

**Mécanique** (`scripts/generer-pm-skill.py`, stdlib — `--check` / `--generate <famille|all> [--delta FILE] [--dry-run]`) : source de vérité = frontmatter `version:` du SKILL.md ; base = PM le plus récent (KO-L003) ; substitutions verrouillées (ABANDON si motif ≠ n, B1) ; garde R2 ; recalibrage croisé inclus (SHARED §6.1, §2ter/§A.3, historiques, CTX dérivé) ; codes retour 0/1/2/3.

**Non-régression** : ce §2quater complète §2ter sans le remplacer

## §3 — Détail des points de contrôle critiques

### §3.1 Étape 1 — Intégrité du corpus
Comparer les SHAs SHA-256 des fichiers du corpus aux valeurs scellées dans l'archive de référence (méthode neutral-line, Annexe D du PDF source ; canal R-1 = README §13, référence historique). Toute divergence = STOP : restaurer depuis `download/mon-ecosysteme_archive.zip` ou le stockage versionné avant de reprendre au contrôle 1.

### §3.2 Étapes 3-6 — Mécanisme dual : installation directe (défaut) / assemblage (bootstrap)

**(a) Installation DIRECTE — voie PAR DÉFAUT (v1.8.0)** : lorsque le dépôt est disponible (clone git local, règle d'or n°4), les étapes 3-6 copient telles quelles les **formes installées certifiées** du dépôt (SKILL.md, references/, evals/, scripts/) — **garde R2 anti-rétrogradation** + **authenticité** (pin descendant-tolérant v1.10.7 : fetch anonyme systématique, divergence HEAD ↔ origin/main RAPPORTÉE, réalignement si origin/main descend, STOP si historique réécrit). Exécutant : `scripts/eco_install_pipeline.py` (sync union + garde R2 + rescellement archive).

**(b) Assemblage depuis les PMs — voie BOOTSTRAP (corpus/archive seul)** : les SKILL.md sont ASSEMBLÉS depuis les PMs (jamais copiés à l'aveugle) — les §5 des 4 PMs familles demeurent la SPÉCIFICATION de la forme installée (les deux voies produisent des formes byte-identiques) ; références extraites des blocs ```` ```markdown ```` du §9 avec fences incluses (round-trip déterministe, balance des fences).

**(c) Entrée consolidée canonique (v1.10.0, GO-1 Task 107)** : préflight git dépôt (`reset --hard` LOCAL + fetch anonyme) → dry-run lecture seule → installation canonique (a) avec rescellement v2.3 + manifeste → certification 6 arbitres → garde É1-INSTALL, par le POINT D'ENTRÉE UNIQUE `scripts/bootstrap-ecosysteme.py` (orchestration R4 — aucune logique de verdict dupliquée, R2). Gains mesurés (campagne Task 105) : −83,3 % tours, −97,6 % octets, sans perte de garantie. **v1.10.7** : préflight `core.fileMode false` (C3) + étape 3-bis sweep §0 (C2 — `scripts/sweep-entetes-shared.py`, extinction classe « §0 STALE » réinjectée plateforme) + seeds MINIMALE vérifiés en premier (C5). `scripts/auto-install-ecosysteme.py` (D727) demeure le self-healing à couverture partielle (redondance de voie, S2 Task 105).

**(d) Garde AMORÇABLE — fin de l'œuf-et-la-poule (v1.10.7, C1 — Task 12)** : le point d'entrée de la garde É1-INSTALL est le SHIM `scripts/ensure-installed.py` (ou le bootstrap §3.2-c), JAMAIS le seul script du skill gen-plan. Si `skills/gen-plan/scripts/ensure-installed.py` est absent, le shim détecte l'**AMNÉSIE** et DÉLÈGUE au bootstrap canonique (§3.2-c) ; garde anti-récursion `ECO_REPLI_ACTIF=1` (rappel avec skill absent → AMNESIE-PERSISTANTE rc 2) ; `ECO_SIMULER=1` = mode test. **NOTE FLUX** : toute évolution des exécuteurs se fait DANS LE DÉPÔT (éditer → committer) PUIS le bootstrap sync l'hôte.

**Dérivation « PM le plus récent » (v1.2.0, KO-L003)** : le PM source de chaque famille = le plus récent du corpus (tri semver des suffixes `-vX.Y.Z.md` — jamais un numéro figé). **Garde anti-rétrogradation (R2)** : PM dérivé < SKILL.md installé → forme installée conservée (jamais de rétrogradation, écart journalisé). Cas correct-work RÉSORBÉ v1.3.1 (Task 16).

### §3.3 Étape 9 — Arbitres et sévérité
L'ordre (a)→(b)→(c) est contraint : verify-cross valide la structure (rapide, déterministe), correct-work valide le raisonnement (coûteux, ne s'exécute que si la structure est saine), check-ecosysteme-integrity valide l'authenticité (corpus ↔ archive ↔ registre). Toute sévérité S1 (critique) ou S2 (majeure) à l'étape 9 = retour à l'étape correspondante du pipeline ; S3/S4 = journalisation au worklog + reprise.

### §3.4 Incidents (règle d'or n°1, PM gen-plan §1.8)
Tout blocage (fichier absent, wipe inter-sessions, outil perdu) = signal d'adaptation, jamais un arrêt (règle d'or n°1) : contournement conforme, journalisation worklog, reprise à l'étape en échec ; le wipe est documenté — ré-exécuter ce pipeline depuis l'étape 2.

### §3.5 Étape 9-bis — Garde règle d'or n°8 : aucun prompt maître installé comme forme installée (v1.9.0, Task 49)
Contrôle mécanique (v1.9.0, Task 49) : (a) 0 `PROMPT-MAITRE-*` sous `skills/<skill>/` hors corpus autorisés (`@mon-ecosysteme/`, `@PM-SKILLS/`, `@historique/`, `@photos/`) ; (b) toute forme sous `skills/` (hors `@`) porte un `SKILL.md` ; (c) sources de déploiement EXCLUSIVEMENT les formes certifiées du clone — garde portée par l'installateur (`install-ecosysteme-local.sh`, exit 1 à toute dérive) ; toute dérive = correction + re-certification (§3.3) — la source de vérité reste `skills/<skill>/SKILL.md`.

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
| correct-work —délègue→ alias-eco | 4, 9(b) | Mode PROJET — registre des phrases récurrentes (v2.8.0) |

## §5 — Relations

| Avec | Nature | Détails |
|------|--------|---------|
| PROMPT-MAITRE-SHARED.md | Socle | Conventions, variables, registre relations (§3.1), méthode prompt-engineering (§7) |
| (fusion v1.1.0) | Périmètre absorbé | INSTALL-ECOSYSTEME.md v1.0.0 supprimé 2026-10-02 — périmètre porté par le §A ; recréer un second installateur est interdit (R4) |
| PM gen-plan le plus récent | Spécification | Étape 3 (méthode-mère prompt-engineering, §1.9) |
| PM correct-work le plus récent | Spécification | Étape 4 + arbitre étape 9(b) |
| PM clone-chat le plus récent | Spécification | Étape 5 + clôture étape 11 |
| PM refactor-guard le plus récent | Spécification | Étape 6 (4e famille — décision D009, installation N0) |
| PROMPT-ULTRA-MAITRE-ORCHESTRATION.md | Route à l'usage (généré idempotent) | Point d'entrée d'orchestration globale — route chaque demande sans dupliquer le contenu (v1.0.0) ; ce fichier reste la source d'INSTALLATION |
| README.md | Documentation | §9 architecture, §10 workflows, §12 verify-cross, §13 canal R-1 |

## §6 — Maintenance

- Toute évolution du périmètre (nouveau PM, nouveau skill) se traduit par : mise à jour de la table §2 + du §A + entrée KNOWLEDGE.md + cross-references bidirectionnelles (SHARED §3.2).
- L'ordre des étapes 3-5 suit le précédent P4-a/P4-b/P4-c ; il ne doit être modifié qu'avec un changement de contrat documenté (SHARED §3.2 règle 5).
- Ce fichier est l'UNIQUE source d'installation : il ne détient pas la méthode prompt-engineering (héritée, SHARED §7), ne remplace pas les §5 des PMs, et la recréation d'un installateur parallèle est interdite (R4 — leçon fusion v1.1.0).

## §7 — Historique

| Version | Date | Changements |
|---------|------|-------------|
| v1.10.13 | 2026-12-18 | KO-L004 v1.1.0 — génération mécanique du PM à toute montée de version (`scripts/generer-pm-skill.py`) : gen-plan v3.51.0→v3.53.0 ; recalibrage croisé : SHARED v1.7.52 (§6.1), §2ter, §A.3 |
| v1.10.12 | 2026-12-18 | KO-L004 v1.1.0 — génération mécanique du PM à toute montée de version (`scripts/generer-pm-skill.py`) : gen-plan v3.50.0→v3.51.0 ; recalibrage croisé : SHARED v1.7.51 (§6.1), §2ter, §A.3 |
| v1.10.11 | 2026-12-12 | Résorption S4 PMI9 (Task 47 / suite 210, directive trace 1a266174098631f1) : les 3 références à l'outil d'installation minimale au chemin vivant de `scripts/` (§2bis outillage, §2bis Propriétés, §2ter socle) pointent désormais `scripts/_archive/task23-install-minimale.py` (outil archivé — manifeste `scripts/install-profile.json` inchangé, 0 référence morte) ; harnais Task 46 recalé et re-passé 17/17 PASS ×2 ; §A.3 instantané courant recalé |
| v1.10.10 | 2026-12-05 | KO-L004 v1.1.0 — génération mécanique du PM à toute montée de version (`scripts/generer-pm-skill.py`) : gen-plan v3.49.0→v3.50.0 ; recalibrage croisé : SHARED v1.7.50 (§6.1), §2ter, §A.3 |
| v1.10.9 | 2026-11-29 | KO-L004 mécanique : clone-chat v2.0.2→v2.3.2 ; SHARED v1.7.48 (§6.1), §2ter, §A.3 |
| v1.10.8 | 2026-11-28 | KO-L004 gen-plan v3.49.0 ; SHARED v1.7.47 ; frontière sweep-entetes ↔ sync-context-block (trace 1a21e38435b96641) ; alignement n°9 ↔ É1-INSTALL |
| v1.10.7 | 2026-11-28 | Task 12 — C1 garde AMORÇABLE §3.2-d (shim → repli) ; C2 sweep §0 ; C3 core.fileMode false ; C4 pin descendant-tolérant ; C5 SEEDS-FIRST ; socle += sweep-entetes-shared.py |
| v1.10.6 | 2026-11-26 | KO-L004 mécanique : gen-plan v3.47.0→v3.48.0 ; SHARED v1.7.46 (§6.1), §2ter, §A.3 |
| v1.10.5 | 2026-11-22 | KO-L004 mécanique : gen-plan v3.46.0→v3.47.0 ; SHARED v1.7.45 (§6.1), §2ter, §A.3 |
| v1.10.4 | 2026-11-22 | KO-L004 mécanique : gen-plan v3.45.0→v3.46.0 ; SHARED v1.7.44 (§6.1), §2ter, §A.3 |
| v1.10.3 | 2026-11-20 | KO-L004 mécanique : gen-plan v3.44.0→v3.45.0 ; SHARED v1.7.43 (§6.1), §2ter, §A.3 |
| v1.10.2 | 2026-11-20 | KO-L004 mécanique : correct-work v2.11.0→v2.12.0 ; SHARED v1.7.42 (§6.1), §2ter, §A.3 |
| v1.10.1 | 2026-11-20 | KO-L004 mécanique : gen-plan v3.43.0→v3.44.0 ; SHARED v1.7.41 (§6.1), §2ter, §A.3 |
| v1.10.0 | 2026-11-19 | GO-1 Task 107 — §3.2(c) ENTRÉE CANONIQUE bootstrap de session (orchestration R4 ; gains Task 105) ; §2ter +1 ; SHARED v1.7.40 ; ULTRA régénéré |
| v1.9.16 | 2026-11-15 | Task 95 S4-2 — bloc CONTEXTE SYSTÈME de PM-INSTALL DÉRIVÉ du SHARED vivant (--refresh-ctx + recalibrage étendu ; extinction classe « §0 figé ») ; étiquette §A.3 rafraîchie |
| v1.9.15 | 2026-11-15 | KO-L004 mécanique : gen-plan v3.42.0→v3.43.0 ; SHARED v1.7.38 (§6.1), §2ter, §A.3 |
| v1.9.14 | 2026-11-09 | KO-L004 mécanique : gen-plan v3.41.0→v3.42.0 ; SHARED v1.7.37 (§6.1), §2ter, §A.3 |
| v1.9.13 | 2026-11-08 | KO-L004 mécanique : gen-plan v3.40.0→v3.41.0 ; SHARED v1.7.36 (§6.1), §2ter, §A.3 |
| v1.9.12 | 2026-11-08 | KO-L004 mécanique : gen-plan v3.39.0→v3.40.0 ; SHARED v1.7.35 (§6.1), §2ter, §A.3 |
| v1.9.11 | 2026-11-08 | Task 76 (faille F5) — étiquette date §2ter rafraîchie ; cause racine : générateur rafraîchit désormais l'étiquette à chaque recalibrage |
| v1.9.10 | 2026-11-07 | KO-L004 mécanique : gen-plan v3.38.0→v3.39.0 ; SHARED v1.7.34 (§6.1), §2ter, §A.3 |
| v1.9.9 | 2026-11-07 | KO-L004 mécanique : gen-plan v3.37.2→v3.38.0 ; SHARED v1.7.33 (§6.1), §2ter, §A.3 |
| v1.9.8 | 2026-11-07 | KO-L004 mécanique : gen-plan v3.37.1→v3.37.2 ; SHARED v1.7.32 (§6.1), §2ter, §A.3 |
| v1.9.7 | 2026-11-07 | KO-L004 mécanique : gen-plan v3.37.0→v3.37.1 ; SHARED v1.7.31 (§6.1), §2ter, §A.3 |
| v1.9.6 | 2026-11-07 | KO-L004 mécanique : gen-plan v3.36.0→v3.37.0 ; SHARED v1.7.30 (§6.1), §2ter, §A.3 |
| v1.9.5 | 2026-11-07 | KO-L004 mécanique : gen-plan v3.35.2→v3.36.0 ; SHARED v1.7.29 (§6.1), §2ter, §A.3 |
| v1.9.4 | 2026-11-07 | KO-L004 mécanique : correct-work v2.9.0→v2.11.0 ; SHARED v1.7.28 (§6.1), §2ter, §A.3 |
| v1.9.3 | 2026-11-06 | KO-L004 mécanique : gen-plan v3.35.1→v3.35.2 ; SHARED v1.7.25 (§6.1), §2ter, §A.3 |
| v1.9.2 | 2026-11-06 | KO-L004 mécanique : gen-plan v3.35.0→v3.35.1 ; SHARED v1.7.24 (§6.1), §2ter, §A.3 |
| v1.9.1 | 2026-11-05 | KO-L004 mécanique : gen-plan v3.34.0→v3.35.0 ; SHARED v1.7.23 (§6.1), §2ter, §A.3 |
| v1.9.0 | 2026-11-04 | Task 49 — règle d'or n°8 codifiée (note §2, contrôle §3.5, §A.1) ; renommage `PM skills/` → `@PM-SKILLS/` (git mv 107 dossiers) ; CASCADE PRÉALABLE v1.8.16 |
| v1.8.16 | 2026-11-04 | KO-L004 mécanique : gen-plan v3.33.1→v3.34.0 ; SHARED v1.7.22 (§6.1), §2ter, §A.3 |
| v1.8.15 | 2026-11-04 | KO-L004 mécanique : correct-work v2.8.0→v2.9.0 ; SHARED v1.7.21 (§6.1), §2ter, §A.3 |
| v1.8.14 | 2026-11-04 | KO-L004 mécanique : gen-plan v3.33.0→v3.33.1 ; SHARED v1.7.20 (§6.1), §2ter, §A.3 |
| v1.8.13 | 2026-11-04 | KO-L004 mécanique : gen-plan v3.32.0→v3.33.0 ; SHARED v1.7.19 (§6.1), §2ter, §A.3 |
| v1.8.12 | 2026-11-02 | KO-L004 mécanique : gen-plan v3.31.0→v3.32.0 ; SHARED v1.7.18 (§6.1), §2ter, §A.3 |
| v1.8.11 | 2026-11-01 | KO-L004 mécanique : gen-plan v3.30.0→v3.31.0 ; SHARED v1.7.17 (§6.1), §2ter, §A.3 |
| v1.8.10 | 2026-10-31 | KO-L004 mécanique : gen-plan v3.29.0→v3.30.0 ; SHARED v1.7.16 (§6.1), §2ter, §A.3 |
| v1.8.9 | 2026-10-31 | KO-L004 mécanique : gen-plan v3.28.2→v3.29.0 ; SHARED v1.7.15 (§6.1), §2ter, §A.3 |
| v1.8.8 | 2026-10-30 | KO-L004 mécanique : gen-plan v3.28.1→v3.28.2 ; SHARED v1.7.14 (§6.1), §2ter, §A.3 |
| v1.8.7 | 2026-10-26 | KO-L004 gen-plan v3.28.0→v3.28.1 ; §2ter/§A.3 recalibrés (drift hérité v3.26.0 résorbé) ; SHARED v1.7.13 (leçon : NO-OP générateur sur corpus cohérent — complétion agent requise) ; contingences #token |
| v1.8.6 | 2026-10-24 | KO-L004 mécanique : gen-plan v3.25.0→v3.26.0 ; SHARED v1.7.13 (§6.1), §2ter, §A.3 |
| v1.8.5 | 2026-10-23 | KO-L004 mécanique : gen-plan v3.24.0→v3.25.0 ; SHARED v1.7.12 (§6.1), §2ter, §A.3 |
| v1.8.4 | 2026-10-23 | KO-L004 mécanique : gen-plan v3.23.2→v3.24.0 ; SHARED v1.7.11 (§6.1), §2ter, §A.3 |
| v1.8.3 | 2026-10-23 | Cascade alias-eco v1.1.0→v1.2.0 (grammaire B --trigger + OPT-TRIO) ; §A.3 instantané recalibré (Task 25bis/25ter, GO propriétaire) |
| v1.8.2 | 2026-10-23 | KO-L004 mécanique : refactor-guard v1.8.0→v1.8.1 ; SHARED v1.7.10 (§6.1), §2ter, §A.3 |
| v1.8.1 | 2026-10-23 | KO-L004 mécanique : refactor-guard v1.7.1→v1.8.0 ; SHARED v1.7.9 (§6.1), §2ter, §A.3 |
| v1.8.0 | 2026-10-23 | Directive Task 18 — MÉCANISME DUAL (§3.2 : installation directe défaut / assemblage bootstrap) ; alias-eco au périmètre ; 4 PMs régénérés |
| v1.7.2 | 2026-10-23 | KO-L004 mécanique : 4 familles (gen-plan v3.23.2 · correct-work v2.8.0 · clone-chat v2.0.2 · refactor-guard v1.7.1) ; SHARED v1.7.8 (§6.1), §2ter, §A.3 |
| v1.7.1 | 2026-10-11 | KO-L004 mécanique : clone-chat v2.0.0→v2.0.1 ; SHARED v1.7.7 (§6.1), §2ter, §A.3 |
| v1.7.0 | 2026-10-12 | Directive Task 9 — étape 6 refactor-guard au pipeline (10→11) ; périmètre COMPLET explicite (toutes entrées KB) ; fermeture MINIMALE +6 ; §A.3 +6 ; cascade SHARED v1.7.6/ULTRA/propagate/archive |
| v1.6.5 | 2026-10-12 | D009 (Task 9) — 4e famille refactor-guard : PM v1.7.0 au corpus (bootstrap) ; generer-pm-skill.py 3→4 familles ; §2ter/§2quater recalibrés |
| v1.6.4 | 2026-10-11 | KO-L004 mécanique : gen-plan v3.23.0→v3.23.1 ; SHARED v1.7.4 (§6.1), §2ter, §A.3 |
| v1.6.3 | 2026-10-11 | KO-L004 mécanique : gen-plan v3.22.1→v3.23.0 ; SHARED v1.7.3 (§6.1), §2ter, §A.3 |
| v1.6.2 | 2026-10-11 | KO-L004 mécanique : gen-plan v3.22.0→v3.22.1 ; SHARED v1.7.2 (§6.1), §2ter, §A.3 |
| v1.6.1 | 2026-10-11 | KO-L004 mécanique : gen-plan v3.21.0→v3.22.0 ; SHARED v1.7.1 (§6.1), §2ter, §A.3 |
| v1.6.0 | 2026-10-09 | Directive KO-L004 v1.1.0 — §2quater génération automatique du PM (generer-pm-skill.py, B1, garde R2, recalibrage inclus, idempotent ×2) |
| v1.5.1 | 2026-10-09 | Règle d'or n°4 (clone git local, jamais lecture distante) — §2ter rafraîchi gen-plan v3.21.0 ; SHARED v1.6.6 |
| v1.5.0 | 2026-10-09 | Directive « dernière version des PMs » — §2ter instantané explicite des PMs sources + socle indispensable |
| v1.4.0 | 2026-10-03 | Task 23 — profil MINIMALE §2bis (task23-install-minimale.py) ; COMPLET défaut ; corpus/archive intacts |
| v1.3.1 | 2026-10-02 | Résorption cas correct-work (Task 16) : PMs v2.6.0/v2.7.0 matérialisés B1 ; CORPUS_ATTENDU 24→26 ; round-trip 26/26 |
| v1.3.0 | 2026-10-02 | Décision v2.2 — canal download/ supprimé ; étape 7 recalibrée ; garde anti-doublons task14-scan-doublons.py |
| v1.2.0 | 2026-10-02 | Dérivation dynamique « PM le plus récent » (3 familles) + garde anti-rétrogradation R2 §3.2 |
| v1.1.1 | 2026-10-02 | Cross-ref §5 : ULTRA v1.0.0 (route à l'usage, généré idempotent) — complément de cohérence |
| v1.1.0 | 2026-10-02 | Fusion INSTALL-ECOSYSTEME.md en §A (source unique) ; réparation CONTEXTE SYSTÈME (@1519bbe) ; étape 2 « Archive » ; invariants KO-L003 |
| v1.0.0 | 2026-09-06 | Création — pipeline 10 étapes (cartographie des interactions) ; critères §3 ; certification CIBLE PASS 31/31 |

> **Historique intégral verbatim (pré-compaction P6)** : `skills/@historique/historiques-par-skill/install-ecosysteme.md` (R4 byte-identité — référence ; le tableau ci-dessus est le résumé vivant ; détails : archive + worklog).
Révision documentaire 2026-10-11 (Task 16) : §2ter — PMs historiques archivés en `skills/@historique/prompts-maitres/` (déduplication directive propriétaire ; byte-identité SHA-256 ; historique par skill : `historiques-par-skill/`) ; instantané §2ter inchangé — dérivation KO-L003 et garde R2 demeurent la mécanique de référence.

## §A — Périmètre d'installation (absorbé d'INSTALL-ECOSYSTEME.md v1.0.0)

### §A.1 Périmètre général

Hors périmètre d'installation (règle d'or n°8, v1.9.0 — Task 49) : `skills/@PM-SKILLS/` (ex-« PM skills/ », renommé Task 49) — miroirs autonomes de prompts à usage hors écosystème (garde D010 : non lus par l'orchestration, non indexés au registre KB), jamais installés sur le profil local par ce pipeline.
26 fichiers répartis sur 4 zones (sommaire d'époque v1.0.0 conservé tel que documenté) — zones attestées par les référents : corpus `@mon-ecosysteme/`, formes `skills/<skill>/`, registre KB, outillage `scripts/`.

### §A.2 Les 8 phases P0-P7
Note P4 (recalibrée v1.7.0) : les SKILL.md + références des 4 familles (gen-plan, correct-work, clone-chat, refactor-guard — décision D009) sont créés en suivant le §5 de chaque prompt maître (étapes 3-6 du pipeline §2). Le bootstrap install-ecosystem.py couvre P0-P3, P5-P7.

### §A.3 Registre KB cible (14 entrées d'époque + 6 extensions v1.7.0)
Règle de version (v1.1.0, anti-drift) : la version de chaque entrée est celle du PM le plus récent du corpus au moment de l'installation (dérivation dynamique — KO-L003) ; les versions figées d'époque ci-dessous sont des instantanés historiques.

Instantané courant (v1.10.13, 2026-12-18) : gen-plan v3.53.0 · correct-work v2.12.2 · clone-chat v2.3.2 · refactor-guard v1.8.2 — cf. §2ter.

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

Catégorie (attestée) : ecosystem — les 4 dernières matérialisations sont les skills des disciplines d'exécution (socle SHARED §7) : forme installée `<discipline>/` (SKILL.md + evals, déclenchement automatique) ; matérialisations agent `_disciplines/` retirées, SHA prouvés ; « Utilisé par » : gen-plan (couche disciplines), sessions d'ingénierie ; matérialisées 2026-09-07.
