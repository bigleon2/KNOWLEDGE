# Consignation suite 209 — Task 46 : tests fonctionnels PM-INSTALL + PERSONA prompt-engineering

**Directive propriétaire** (trace 1a26607db96d3735, précision 1a2660a8e76ee41d) : « génère $FACON et exécute des tests $FACON2 fonctionnels dans l'objectif de savoir si : (a) le fichier PM-INSTALL est vraiment optimisé pour l'économie des tokens tout en restant performant ; (b) le PERSONA D'INGÉNIERIE DES PROMPTS est fonctionnel, optimisé et économe en tokens » — précision propriétaire : « PERSONA D'INGÉNIERIE DES PROMPTS » = **prompt-engineering PERSONA** (SKILL.md §1.6 + `scripts/detecteur-persona.py`).
**Date** : 2026-12-12 · **Session** : web-220878ed · **Chat** : 11059801 · **Harnais** : `scripts/task46-tests-pm-install-persona.py` (17 tests, stdlib, zéro LLM, idempotent ×2).

---

## 1. Cibles analysées

| Cible | Emplacement canonique | Version |
|---|---|---|
| PM-INSTALL | `skills/@mon-ecosysteme/PROMPT-MAITRE-INSTALL-ECOSYSTEME.md` | v1.10.10 (40 810 o, 330 lignes, ~9 753 tokens estimés) |
| Baseline pré-optimisation | copie hôte `ecosysteme-install/PROMPT-MAITRE-INSTALL-ECOSYSTEME.md` | v1.10.0 (59 788 o, ~14 283 tokens) |
| PERSONA prompt-engineering | `skills/prompt-engineering/SKILL.md` §1.6 + `scripts/detecteur-persona.py` | v2.4.0 / détecteur v1.0.0 (20 180 o) |

## 2. Question (a) — PM-INSTALL optimisé pour l'économie des tokens tout en restant performant ?

**Réponse : OUI — 9/9 tests PMI, dont 8 PASS et 1 FAIL documenté (dérive S4 mineure).**

| Test | Verdict | Mesures clés |
|---|---|---|
| PMI1 forme canonique v1.10.10 | PASS | 40 810 o · 330 lignes · ~9 753 tokens |
| PMI2 fast-path P1+P8 en tête | PASS | notice fast-path = 155 tokens vs intégral 9 753 (ratio ×62,9) ; **sortie réelle `--check --quiet` = 24 o ≈ 6 tokens → ratio ×1 625** (mieux que le « ~30 tokens » annoncé) |
| PMI3 CTX embarqué UNIQUE | PASS | 1 bloc CONTEXTE SYSTÈME, 1 §0 CTX + 1 §0 corps distincts, 0 duplication de lignes significative (< 10 %) |
| PMI4 gain historique sans perte | PASS | v1.10.0 → v1.10.10 : **−31,7 % octets, −31,7 % tokens** ; 0 marqueur fonctionnel perdu (§2 pipeline, §3.2, §2ter, §A.3 intacts) |
| PMI5 performance préservée | PASS | `ensure-installed.py --check` rc=0 verdict INSTALLE en < 2 s ; shim AMORÇABLE C1 présent |
| PMI6 historique §7 compacté P6 | PASS | §7 courant 9 230 o = **36,7 %** de l'original verbatim archivé (25 129 o, 63/62 versions conservées) + pointeur R4 présent |
| PMI7 mécanique à jour | PASS | `generer-pm-skill.py --check` 4/4 COHERENT ; sweep §0 : 0 dérive sur le PM-INSTALL (CTX aligné SHARED v1.7.50) |
| PMI8 exécuteurs vivants | PASS | 9 exécuteurs cités présents sur disque (scripts/ ou scripts/_archive/) |
| **PMI9 0 référence morte** | **FAIL (S4)** | 14 chemins `scripts/*.py` cités, **1 référence morte : `scripts/task23-install-minimale.py` cité 3 fois au chemin vivant (§2bis, §2ter, socle) mais présent uniquement à `scripts/_archive/task23-install-minimale.py`** — le manifeste `scripts/install-profile.json` existe bien |

## 3. Question (b) — PERSONA prompt-engineering fonctionnel, optimisé, économe ?

**Réponse : OUI — 8/8 tests PSA PASS.**

| Test | Verdict | Mesures clés |
|---|---|---|
| PSA1 batterie embarquée ×2 | PASS | `--selftest` 18/18 PASS ×2 |
| PSA2 détection fonctionnelle | PASS | requête prompt-ia (« optimise mon system prompt de chatbot LLM ») → domaine `prompt-ia`, expert « Prompt Engineer senior (ingénieur de prompts) », confiance CONFIRME (score 4, 4 indices), bloc `## PERSONA` bien formé |
| PSA3 coût tokens du bloc | PASS | bloc = 2 lignes, 444 o, **~107 tokens estimés** (< 150 cible, grille Task 33 « ~4 lignes ») |
| PSA4 règles d'honnêteté | PASS | hors registre → INDETERMINE + « Prompt Engineer généraliste » ; 1 seul mot-clé → FAIBLE_CONFIANCE score 1 |
| PSA5 override | PASS | `--domaine prompt-ia` → confiance OVERRIDE (détection court-circuitée) |
| PSA6 déterminisme ×2 | PASS | sorties byte-identiques (zéro LLM, zéro réseau) |
| PSA7 intégration skill | PASS | SKILL.md v2.4.0, §1.6 présent, description mentionne PERSONA, §2 liste le détecteur, éval `APE-persona-domaine` dans evals.json |
| PSA8 registre économe | PASS | 15 domaines exactement (R4 script seul), imports stdlib uniquement, détection < 500 ms |

## 4. Verdict global et résidus

- **VERDICT GLOBAL : 16/17 PASS ×2 (idempotent, verdicts stables entre les 2 passes).**
- **Résidu S4 (non bloquant) détecté par PMI9** : la référence `scripts/task23-install-minimale.py` du PM-INSTALL pointe le chemin vivant alors que l'outil vit en `scripts/_archive/`. Deux résorptions possibles (au choix du propriétaire) : (i) restaurer le script à `scripts/` (il reste référencé normatif au §2bis/§2ter) ; (ii) corriger les 3 références du PM-INSTALL v1.10.11 vers le chemin `_archive` (via `generer-pm-skill.py`/montée de version mécanique KO-L004). Aucune correction appliquée au présent tour (aucune directive de modification).
- Observation complémentaire favorable : l'économie annoncée par le fast-path (« ~30 tokens ») est SUR-PASSÉE par la réalité (6 tokens mesurés) — le fichier est même plus économe que sa propre promesse, tout en conservant l'intégralité fonctionnelle (PMI4/PMI5/PMI8).

## 5. Arbitres fresh

- `verify-correct-work.py` : **16/16 ALL PASS** (rc=0).
- `task15-scan-jetons.py` : **PASS rc=0** (3 828 fichiers texte scannés, 22 faux positifs structurels écartés).
- Idempotence harnais ×2 : verdicts identiques (16/17 PASS) ; seules les latences mesurées varient (exclues de la comparaison).

## 6. Prochaines actions

1. **Décision propriétaire** sur la résorption S4 (PMI9) : (i) restauration de `task23-install-minimale.py` à `scripts/` ou (ii) correction des 3 références du PM-INSTALL à sa prochaine montée de version mécanique.
2. Routine cron Job 553419 reconduite : consignation ×2 + push selon voie disponible (plugin push_files pour les fichiers autonomes — atterrissage conditionné à l'approbation propriétaire ; push direct = PAT frais en session).
3. Pendances propriétaire-seul reconduites : n°1 révocation/rotation PATs (CRITIQUE — inclut tout PAT partagé antérieurement), n°5 GIF, Flowith login 1/1.

— consignation ×2 (dépôt puis cp vers hôte, cmp byte-identique) — session web-220878ed, chat 11059801.
