# Écosystème Knowledge — Architecture & Guide de référence

> **Date** : 2026-10-12
> **Version** : 2.1.22
> **Architecture** : v2.2 — SHARED v1.7.37 — Contexte Système 3 niveaux
> **Révision v2.1.24 (2026-12-18, suite 233 — trace 1a289bc1c0924be5 : tests $FACON2 gen-plan 100 %, correctifs structurels FL-1/FL-2 du bootstrap consolidé v1.10.8 [étape 0 SEEDS-FIRST + préflight stash], gen-plan v3.52.0→v3.53.0, PM v3.53.0 généré mécaniquement, PM v3.51.0 archivé @historique/prompts-maitres/gen-plan/ R4, SHARED / PM-INSTALL recalibrés par le générateur, pin ECO_SKILLS 3.53.0, 5 lignes vives disciplines, KB gen-plan v3.53.0, historiques-par-skill gen-plan append + gen-link.md créé, drift gen-link dépôt 1.0.0→2.1.0 rattrapé [garde R2 débloquée — installation pipeline 68 étapes, corpus 9 fichiers, archive v2.5 round-trip]). Précédent — **Révision v2.1.23 (2026-12-18, suite 231 — montée gen-plan v3.50.0→v3.51.0, KO-L004 v1.1.0, directive propriétaire trace 1a2858844aba21c1 : « gen-plan (step) ne génère ou n'affiche pas son plan d'actions, trouve pourquoi et corrige ce problème »)** : garde d'entrée du mode step — sans plan courant valide ⇒ E1-E8 complet D'ABORD + E7-DISP intégral AFFICHÉ (bloc récapitulatif au chat + fenêtre native + marqueur PLAN-AFFICHE au worklog + verdict E8) AVANT l'ouverture du premier groupe, jamais d'exécution d'un plan non affiché ; variante espace « gen-plan (step) » reconnue ; PM v3.51.0 généré mécaniquement (delta verrouillé scripts/delta-genplan-v3510.json, couverture sections OK — WARN §0 mineur consigné), PM v3.50.0 archivé @historique/prompts-maitres/gen-plan/ (R4 byte-identité) ; SHARED v1.7.51 / PM-INSTALL v1.10.12 recalibrés par le générateur ; KB gen-plan v3.51.0 + pin ECO_SKILLS 3.51.0 ; historiques-par-skill append (ligne v3.51.0). Précédent — **Révision v2.1.22 (2026-11-09, Task 84 G3 — session web-ecef7f80, directive propriétaire trace 1a1bed51ccaf78f1 « continue »)** : gen-plan v3.41.0→v3.42.0 (INSCRIPTION SOCLE n°56 agent-engineering — SHARED §7 [définition + registre] v1.7.37 + gen-plan §1.6/§3, pendance P1 Task 83 éteinte ; PM v3.42.0 généré mécaniquement, delta verrouillé scripts/delta-genplan-v3420.json) ; SHARED v1.7.37 ; PM-INSTALL v1.9.14 ; propagation §0 v1.7.37 ; PM v3.41.0 archivé R4 @historique (sceau f0a44d495519c3df…) ; KB gen-plan v3.42.0 + KB n°56 mobilisation déclarée + pin ECO_SKILLS 3.42.0 ; ULTRA régénéré.
> **Révision v2.1.21 (2026-11-08, Task 78/79 G1 — session web-ecef7f80, directive propriétaire trace 1a1bbf9f403a2865 « génère le plan du Task "règle de sondage borné" »)** : gen-plan v3.40.0→v3.41.0 (RÈGLE DE SONDAGE BORNÉ — PM v3.41.0 généré mécaniquement, delta verrouillé scripts/delta-genplan-v3410.json) ; SHARED v1.7.36 (recalibrage croisé générateur — écart au plan D006 consigné) ; PM-INSTALL v1.9.13 ; propagation §0 v1.7.36 (119 skills + 185 scripts + 4 agents, convergée 0/0/0) ; PM v3.40.0 archivé R4 @historique (sceau 8fa129f9…) ; KB gen-plan v3.41.0 + pin ECO_SKILLS 3.41.0 ; ULTRA régénéré ×2 (SHA 1eb7269eb078…).
> Historique intégral des révisions : `skills/@historique/historique-autres-elements.md` (section dédiée — compaction D6, 2026-12-30 ; les 2 dernières révisions demeurent ici).

---

## 1. Vue d'ensemble

L'écosystème Knowledge est un ensemble de **86 skills** conçus pour un assistant IA (9 skills écosystème + 71 skills métier + 6 skills de discipline — dont la discipline de refactoring n°55 refactoring-engineering (refactoring-test = son outil, non discipline — Task 8) ; + refactor-guard (garde-fous) et fullstack-dev inscrits au registre, fusion discussion 468a4c26).

### Principes fondamentaux

1. **Autonomie** : Chaque skill est auto-porteur avec son Contexte Système embarqué
2. **Décentralisation** : Le contenu spécifique est dans les skills, pas dans le SHARED
3. **Vérification** : Scripts d'arbitres pour valider la cohérence
4. **Traçabilité** : Références 📎 pour retrouver le contenu décentralisé

---

## 2. Architecture des répertoires

```
KNOWLEDGE/
├── @mon-ecosysteme/                     ← Prompts maîtres (Niveau 1) — dernières versions seules (Task 16)
│   ├── README.md                        ← Ce guide
│   ├── PROMPT-MAITRE-SHARED.md          ← Socle commun (source de vérité)
│   ├── PROMPT-MAITRE-GEN-PLAN-v3.48.0.md
│   ├── PROMPT-MAITRE-CORRECT-WORK-v2.11.0.md
│   ├── PROMPT-MAITRE-CLONE-CHAT-v2.3.2.md
│   ├── PROMPT-MAITRE-REFACTOR-GUARD-v1.8.2.md  ← 4e famille (décision D009)
│   ├── PROMPT-MAITRE-INSTALL-ECOSYSTEME.md  ← Installation (source unique v1.9.11 — pipeline 11 étapes, mécanisme dual + règle d'or n°8)
│   ├── PROMPT-ULTRA-MAITRE-ORCHESTRATION.md ← Orchestration à l'usage (généré idempotent v1.0.0)
│   └── SYNC-CONTEXT.md                  ← Procédure de synchronisation
│
├── @historique/                         ← Archive des versions historiques des PMs et skills (Task 16)
│   ├── README.md                        ← Objet, règles de conservation (byte-identité R2, unicité R4)
│   ├── historiques-par-skill/{gen-plan,correct-work,clone-chat}.md ← Historique par skill (Task 17-B)
│   ├── historique-autres-elements.md ← Historique du socle non-PM (Task 17-B)
│   └── prompts-maitres/{gen-plan×19, correct-work×7, clone-chat×1} ← PMs historiques déplacés (byte-identité scellée)
│
├── skills/                              ← Skills métier (Niveau 2)
│   ├── gen-plan/
│   ├── correct-work/
│   ├── clone-chat/
│   ├── skill-creator/
│   ├── autonomous-agent/
│   ├── context-engineering/
│   ├── loop-engineering/
│   ├── graph-engineering/
│   ├── harness-engineering/
│   └── ...
│
├── scripts/                             ← Scripts d'arbitres (Niveau 3)
│   ├── verify-cross.py
│   ├── verify-correct-work.py
│   ├── verify-by-sha.py
│   ├── spell-check.py
│   ├── check-ecosysteme-integrity.py
│   ├── certification-complete.py
│   ├── task14-scan-doublons.py
│   ├── sync-context-block.py
│   ├── propagate-context.py
│   ├── install-ecosystem.py
│   └── back-depot.py
│
├── config.json                          ← Configuration centralisée
└── .gitignore                           ← Fichiers ignorés
```

---

## 3. Les 3 niveaux de Contexte Système

### Niveau 1 : Bloc complet (Prompts maîtres)
- **Cibles** : 6 fichiers `PROMPT-MAITRE-*.md`
- **Contenu** : Règle Zéro + Variables + Conventions (complet)
- **Position** : Après le frontmatter, avant §A
- **Taille** : ~1 250 caractères

### Niveau 2 : Bloc compact (Skills et Agents)
- **Cibles** : 84 `SKILL.md` + N fichiers `.agent`
- **Contenu** : 3 lignes (Variables, Conventions, Règle Zéro)
- **Position** : `§0 — Contexte Système` (après frontmatter)
- **Taille** : ~400 caractères

### Niveau 3 : En-tête commenté (Scripts Python)
- **Cibles** : 9 scripts `.py`
- **Contenu** : 3 lignes en docstring
- **Position** : Après le shebang, avant le code
- **Taille** : ~250 caractères

---

## 4. Workflow d'utilisation

> **⚠️ NOTE (Architecture v2.0)** : Les prompts maîtres sont **auto-porteurs**. Le contexte système est embarqué directement dans chaque fichier. Aucune lecture externe n'est requise.

1. **Invoquer le prompt maître souhaité**
2. **Le contexte est automatiquement chargé** via le bloc embarqué
3. **Suivre les instructions** du fichier spécifique
4. **Utiliser les scripts** pour vérifier la cohérence

---

## 5. Décentralisation du SHARED

Les informations spécifiques à un skill ont été extraites du SHARED et intégrées directement dans les fichiers concernés.

### Sections décentralisées

| Section SHARED | Fichier destination | Référence |
| :--- | :--- | :--- |
| §1.3 YAML frontmatter | `skill-creator/SKILL.md §2` | 📎 Décentralisé |
| §1.4 Worklog | `autonomous-agent/SKILL.md §2.1` | 📎 Décentralisé |
| §2.2 Template entrées KB | `skills-inventory/SKILL.md §2.1` | 📎 Décentralisé |
| §2.3 Protocole Découverte | `skills-inventory/SKILL.md §2.2` | 📎 Décentralisé |
| §3.2 Cross-references | `correct-work/SKILL.md §3` | 📎 Décentralisé |
| §4 Matrice agents | `autonomous-agent/SKILL.md §2.2` | 📎 Décentralisé |
| §5 Format SKILL.md | `skill-creator/SKILL.md §3` | 📎 Décentralisé |

### Sections conservées dans le SHARED

- §0 : Règle Zéro
- §1.1 : Variables d'installation
- §1.2 : Conventions de nommage
- §2.1 : Rôle du registre KB
- §3.1 : Tableau complet des relations
- §6 : Architecture des prompts maîtres
- §7 : Définitions des 5 disciplines + 3 matérialisations n°54 (SHARED v1.7.0)

---

## 6. Scripts d'arbitres

### Scripts de vérification

```bash
# Vérification croisée des relations
python scripts/verify-cross.py --check-context

# Vérification des outputs correct-work
python scripts/verify-correct-work.py

# Vérification par empreinte SHA
python scripts/verify-by-sha.py --generate  # Première exécution
python scripts/verify-by-sha.py              # Vérifications suivantes

# Vérification orthographique
python scripts/spell-check.py
```

### Scripts de propagation

```bash
# Propagation du Contexte Système à tous les fichiers
python scripts/propagate-context.py

# Synchronisation après évolution du SHARED
python scripts/sync-context-block.py --level all
```

### Scripts d'infrastructure

```bash
# Installation complète de l'écosystème
python scripts/install-ecosystem.py

# Certification complète (orchestrateur des 5 arbitres)
python scripts/certification-complete.py

# Garde anti-doublons download/ (décision v2.2 — 0 doublon attendu)
python scripts/task14-scan-doublons.py

# Backup du dépôt
python scripts/back-depot.py
```

---

## 7. Procédure de synchronisation

Voir `SYNC-CONTEXT.md` pour la procédure détaillée.

**Commande rapide** :
```bash
python scripts/sync-context-block.py --level all
```

---

## 8. Configuration centralisée

Le fichier `config.json` à la racine contient toutes les variables globales :

```json
{
  "ecosystem": {
    "name": "Knowledge",
    "version": "2.0.0",
    "skills_root": "skills/",
    "kb_path": "skills/KNOWLEDGE.md"
  },
  "context_system": {
    "enabled": true,
    "shared_version": "1.5.2",
    "levels": { ... }
  }
}
```

---

## 9. Installation

```bash
# Cloner le dépôt
git clone https://github.com/bigleon2/KNOWLEDGE.git
cd KNOWLEDGE

# Exécuter le script d'installation
python scripts/install-ecosystem.py

# Vérifier l'installation
python scripts/verify-cross.py --check-context
```

---

## 10. Correction de l'écosystème

Pour exécuter la correction complète de l'écosystème :

```bash
# Exécution complète
corrige-ecosysteme

# Ou phase par phase
corrige-ecosysteme:phase-A
corrige-ecosysteme:phase-B
...
corrige-ecosysteme:phase-I
```

**Durée estimée** : 3h30
**Résultat** : Écosystème stable, autonome, vérifiable

---

*Fin du README.md v2.1.1*
