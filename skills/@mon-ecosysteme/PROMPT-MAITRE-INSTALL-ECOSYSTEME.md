# PROMPT MAÎTRE — Pipeline d'installation de l'écosystème personnel

Version : 1.10.15
Date : 2026-12-12
Fusionne : INSTALL-ECOSYSTEME.md v1.0.0 (périmètre §A — supprimé, directive utilisateur « source d'installation unique »)
Répare : le bloc CONTEXTE SYSTÈME embarqué, corrompu depuis le sync b13-r7-c (table dupliquée cassée, résolu par git @1519bbe)
Dépend : CONTEXTE SYSTÈME (embarqué ci-dessous)
Complète : UNIQUE source d'installation de l'écosystème — périmètre (§A) + ordre optimal (§2) + étendue COMPLET/MINIMALE (§2bis) + références des PMs et socle indispensable (§2ter) + génération automatique du PM à toute montée de version (§2quater, KO-L004 v1.1.0) + critères de passage (§3) + MÉCANISME DUAL (v1.8.0, §3.2 : installation directe par défaut — exécutant `scripts/eco_install_pipeline.py` ; assemblage = voie bootstrap) + alias-eco au périmètre (v1.8.0) + ENTRÉE CONSOLIDÉE CANONIQUE du bootstrap (v1.10.0, §3.2-c : `scripts/bootstrap-ecosysteme.py`, GO-1 Task 107) + 4e famille refactor-guard (v1.7.0, D009).
Référence : §2ter (instantané explicite des PMs sources et du socle — rafraîchi à chaque révision) ; la dérivation dynamique « PM le plus récent » (KO-L003) demeure la mécanique de référence ; §2quater (v1.6.0) — génération mécanique du PM (`scripts/generer-pm-skill.py`).
Fonction héritée (SHARED §7) : ce pipeline applique la méthode prompt-engineering (méthode-mère : gen-plan, PM v3.7.0 §1.9) en tant que fonction héritée — chaque étape est un artefact de prompt (entrée, instruction, arbitre, sortie).

> **FAST-PATH (P1 + P8 — validation propriétaire P2-P8, 2026-12-05)** : toute exécution de ce pipeline commence OBLIGATOIREMENT par `ensure-installed.py --check` — rc=0 → NO-OP immédiat : ne pas relire ce fichier au-delà de cet avertissement, répondre « écosystème prêt » (sortie courte `--quiet` ~30 tokens ; « à jour ? » en une lecture : `--marqueur`, P7) ; **P8** : pipeline JAMAIS exécuté en direct sans verdict de garde rc≠0 (SHARED §1.2/§3.2, gen-plan §1.16) — seuls un rc≠0 authentique ou une directive explicite (/R) ouvrent la voie complète (fermeture MINIMALE sinon — règle d'or n°9, trace 1a21e38435b96641).

---
## ⚙️ CONTEXTE SYSTÈME (Extrait SHARED v1.7.54)
> **INSTRUCTION** : Ce bloc remplace la dépendance de lecture externe.
> Écosystème Knowledge : {{SKILLS_ROOT}}=skills/ | {{KB_PATH}}=skills/KNOWLEDGE.md | {{KB_ENABLED}}=true | {{PROFILE_DEFAULT}}=NORMAL.
> Conventions : kebab-case (dossiers/fichiers) | semver | #token (tags) | {{VARIABLE}} | @mon-ecosysteme/ (PMs — spécifications) | @historique/ (archive documentaire R4 : git mv byte-identité, jamais édité, jamais source d'installation).
> Règle Zéro : skills auto-contenus, versionnés semver, registre KB source de vérité, dépendances YAML frontmatter, cross-references bidirectionnelles.
> Langue : FRANÇAIS exclusif pour tous les échanges avec le propriétaire (règle d'or n°6) — dès le premier mot de toute session ou reprise ; dérive corrigée immédiatement.
> Référence canonique : « mon skill X » = forme installée skills/X/SKILL.md, JAMAIS le PM du corpus @mon-ecosysteme/ (directive 2026-11-07).
> Lecture à l'exécution (SHARED §9) : tout skill/agent/script exécuté lit le §0, ses sections dédiées du PM SHARED (§3/§4/§7) et les règles d'or (résumé §9 — canonique gen-plan §1.5).

> Intégral §0-§1.2 (source unique R4) : `PROMPT-MAITRE-SHARED.md` — bloc dérivé compact (D4, 2026-12-30).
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

### PMs sources des étapes 3-6 (dernières versions au 2026-12-30)

| Famille | PM source explicite (dernière version du corpus) | Version skill cible | Étape |
|---------|--------------------------------------------------|---------------------|-------|
| gen-plan | `PROMPT-MAITRE-GEN-PLAN-v3.53.1.md` | gen-plan v3.53.1 | 3 |
| correct-work | `PROMPT-MAITRE-CORRECT-WORK-v2.12.3.md` | correct-work v2.12.3 | 4 |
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
| v1.10.15 | 2026-12-30 | KO-L004 v1.1.0 — génération mécanique du PM à toute montée de version (`scripts/generer-pm-skill.py`) : gen-plan v3.53.0→v3.53.1 · correct-work v2.12.2→v2.12.3 ; recalibrage croisé : SHARED v1.7.54 (§6.1), §2ter, §A.3 |
| v1.10.14 | 2026-12-30 | Directives D1-D6 (directive propriétaire « effectue les directives D1 à D6 », rapport RAPPORT-OPTIMISATION-TOKENS 2026-12-30) : D1 purge PM stale v3.49.0 (git mv @historique/prompts-maitres/gen-plan/, byte-identité) ; D2 §7 familles borné à 3 montées + archivage par skill (dédup) + §8 Provenance gen-plan migré (−155 Ko) + générateur étendu (archiver_ligne/tronquer_histo7/maj_revision/bloc_ctx compact) ; D3 ligne Révision SHARED bornée (intégral à l'archive par skill) ; D4 bloc CONTEXTE SYSTÈME compact (copie §0-§1.2 supprimée, source SHARED R4) ; D5 §7 PM-INSTALL borné ; D6 lignage README/SYNC compacté ; recalibrage CORPUS_ATTENDU 10→9 |
| v1.10.13 | 2026-12-18 | KO-L004 v1.1.0 — génération mécanique du PM à toute montée de version (`scripts/generer-pm-skill.py`) : gen-plan v3.51.0→v3.53.0 ; recalibrage croisé : SHARED v1.7.52 (§6.1), §2ter, §A.3 |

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

Instantané courant (v1.10.15, 2026-12-30) : gen-plan v3.53.1 · correct-work v2.12.3 · clone-chat v2.3.2 · refactor-guard v1.8.2 — cf. §2ter.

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
