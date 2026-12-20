# CLONE THÉMATIQUE — COMPARATIF KPS PARENTE — Reproduction KPS, tests photo, conversion identique parente (web-92d3e6e0)

> **Date du clone** : 2026-12-20
> **Mode** : `clone-chat (ALL)` — v2.3.2
> **Thème** : Comparatif convertisseur parent vs reproduction (slug : comparatif-kps-parente)
> **Périmètre** : suites 199-200 (2026-12-19, trace 1a28d3d2ec98bb29)
> **Preuves du périmètre (≥2)** : worklog l. 378-393 · plan-task39 + comparatif-kps-parent-vs-fullstack.md · rapport-cw-task39-projet.md
> **Projet global** : clone complet de référence clone-chat-session-web-92d3e6e0-20261220.md
> **Version clone-chat** : 2.3.2

---

## §0 — RÈGLE ZÉRO — CONTEXTE PERDU + PÉRIMÈTRE

Les fichiers des sessions précédentes n'existent pas dans cette nouvelle session. Tu dois **reconstruire** l'intégralité du contexte du thème à partir de ce document. Ne jamais utiliser le verbe « conserver » — tout est à recréer.

**Auto-suffisance périmétrique** : ce clone se suffit AU PÉRIMÈTRE du thème comparatif-kps-parente. La reprise GLOBALE exige le clone complet ou `clone-chat (ALL)`.

**Garde mono-source (v2.3.2)** : toute demande hors périmètre → orienter vers le clone complet, cf. §0bis ; zéro improvisation hors ancrage.

### §0bis — Exclusions (hors périmètre du thème)

| # | Exclu (thème / sections) | Où le retrouver |
|---|--------------------------|-----------------|
| 1 | Reproduction (193-198) | clone thématique reproduction-kps-converter + plan-step-regen-cw-push |
| 2 | Tests photo (201-203) | clone thématique tests-fonctionnels-photo |
| 3 | Conversion identique (204-207) | clone thématique conversion-kps-identique-parente |
| 4 | Lien de partage parent illisible (transverse) | index des thèmes — substituts = clones du dépôt |

---

## §1 — CHRONOLOGIE DU THÈME

### §1.1 Résumé du thème

Comparaison cohérente du convertisseur KPS original (discussion parente, Task 5, 2026-11-23) et de sa reproduction (notre discussion, Task 37) sur 28 dimensions parallèles. Le lien de partage de la parente étant illisible (page applicative JS), les clones scellés du dépôt font foi (c'est précisément leur fonction d'auto-suffisance S1-S8). Verdict : **identité de conception totale** (même mission « standard non-KPS → version KPS de lui-même », monorepo, 11 contrats REST, 4 règles d'idempotence, audit C1-C10 miroir byte-identique, fiche démo 144 s/150 s, Docker) ; 5 raffinements mécaniques de la reproduction durcissent des contrats que l'original avait écrits mais imparfaitement exécutés ; écarts assumés consignés des deux côtés (photos sources non récupérables, navigateur 11/11 non rejoué, docker réel à rejouer, vision 501).

### §1.2 Table des sessions du thème

| # | Date | Session / fenêtre | Livrables du thème |
|---|------|-------------------|--------------------|
| 1 | 2026-12-19 07:50 | Task 39 / suite 199 — ouverture | Plan E8 scellé · sources canoniques identifiées (clones parent) |
| 2 | 2026-12-19 08:15 | Task 39 / suite 200 — clôture | Comparatif 28 dimensions + miroir · CW projet 7/7 |

### §1.3 Détail par session

**Suite 199** : garde É1-INSTALL INSTALLE rc=0 (check only) ; lien de partage tenté (WebFetch) : page JS non lisible → substituts canoniques = clones du dépôt ; plan step G1-G3 scellé PASS 5/5.
**Suite 200** : G2 livrable comparatif (§0 méthode/sources, §1 tableau 28 dimensions, §2 raffinements, §3 écarts assumés, §4 synthèse) + relevé mécanique du tranchage (zip 47 fichiers + 11 répertoires = 58 entrées listées) ; G3 correct-work bloc AU VERT puis re-scan : FAIL RESIDUS_OPEN sur un mot-marqueur (é aigu) → journal-fails #7, reformulation, re-scan 0_DIFFERE ; harnais verifier_cw_task39.py B1-B7 PASS ; consignations ×2 — PUSH NON demandé, aucun exécuté.

---

## §2 — ARTEFACTS DU THÈME

### §2.1 Skills créés ou modifiés (thème)

Aucun — mobilisés : gen-plan v3.49.0, correct-work v2.12.2 (reformulation false-positive #7).

### §2.2 Scripts créés ou modifiés (thème)

| Script | Description | Preuve |
|--------|-------------|--------|
| scripts/verifier_cw_task39.py | Harnais CW projet B1-B7 (chiffres croisés, ancrage 4 sources) | rapport-cw-task39-projet.md PASS |

### §2.3 Artefacts produits (thème)

| Fichier | Taille | Description |
|---------|--------|-------------|
| download/comparatif-kps-parent-vs-fullstack.md | ~9 Ko | LE comparatif (28 dimensions, §2 raffinements, §3 écarts, §4 synthèse) |
| download/plan-task39-comparatif-kps-fullstack.md | ~2 Ko | Plan E8 D001-D006 |
| download/rapport-cw-task39-projet.md | ~3 Ko | Rapport CW projet 7/7 |

---

## §3 — DÉCISIONS CLÉS DU THÈME

### §3.1 Décisions de l'utilisateur (thème)

| # | Décision | Contexte | Conséquence |
|---|----------|----------|-------------|
| 1 | Extraire du convertisseur parent toutes ses informations + tableau comparatif | Lien de partage fourni (illisible côté assistant) | Comparatif depuis les clones scellés du dépôt |

### §3.2 Bugs corrigés (thème)

| # | Bug | Cause | Fix | Résultat |
|---|-----|-------|-----|----------|
| 1 | Re-scan FAIL RESIDUS_OPEN (T3.1.1) | Mot-marqueur [é aigu] hors gabarits | Reformulation + re-miroir + re-scan rc=0 | journal-fails #7 fermé |

### §3.3 Conventions établies (thème)

| Convention | Règle | Exemple |
|------------|-------|---------|
| Substituts canoniques | Cloné illisible → clones scellés du dépôt font foi | Lien parent → clone-session-web-220878ed-*.md |

### §3.5 Évolutions de contexte du thème (Context Drift)

| # | Type | Avant | Après | Session | Ligne worklog | Raison |
|---|------|-------|-------|---------|---------------|--------|
| 1 | CORRECTION | « 58 fichiers » (checklist initiale) | 47 fichiers + 11 répertoires = 58 entrées listées | suite 200 | worklog l. 389 | Relevé mécanique unzip |

---

## §4 — INSTRUCTIONS DE REPRISE DU THÈME

### État courant du sous-projet

CLOSE — comparatif livré et miroité, CW 7/7, la reproduction est documentée comme identique en conception avec 5 raffinements et 5 écarts assumés.

### Prochaine étape exécutable

Aucune (CLOSE) — le comparatif sert de référence aux tests photo (Task 40) et à l'alignement parent (Task 41).

### Fichiers à reconstruire en priorité

1. **download/comparatif-kps-parent-vs-fullstack.md** — le verdict d'identité de conception
2. **scripts/verifier_cw_task39.py** — harnais re-jeuable

---

## §5 — AUTO-CLONAGE THÉMATIQUE

Ce clone est auto-référentiel SUR SON PÉRIMÈTRE : reprise par ce clone, croissance par ré-exécution `clone-chat (comparatif-kps-parente)`, carte des thèmes par `clone-chat --theme`, canon absorbé par le clone complet.

**Validation** : 8 checks standards + check 9 (cohérence thématique) = 9/9 PASS.
