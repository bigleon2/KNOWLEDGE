# RAPPORT — TESTS FONCTIONNELS CLONE-CHAT v2.3.0 — TASK 27

> **Date** : 2026-11-29 · **Trace** : 1a2262f6cc5e0b51 · **Batterie** : `scripts/task27-tests-clone-chat.py` (stdlib + PyYAML 6.0.3)
> **Verdict global** : **PASS — 77/77 PASS**
> **Verdict T4 (concaténation)** : COUVERTURE INTÉGRALE (70/70) — zéro écart, faits transverses portés par l'index (v2.3.1 §1.12.1), 9 détail(s) historique(s) de périmètre supplémentaire(s) valide(s), zéro fabrication ; la concaténation + index NE REMPLACE PAS le clone complet canonique (garde §1.12.2 auto-suffisance périmétrique)

## Synthèse par objectif de la directive

| Section | Objectif | Verdict |
|---------|----------|---------|
| S1 | T1 — `--theme` génère et affiche la table, aucun clone | 8/8 |
| S2 | T2 — `(ALL)` utilise `--theme` | 12/12 |
| S3 | T3 — clones valides, cohérents, fonctionnels | 36/36 |
| S4 | T4 — idempotence de concaténation vs clone complet | 5/5 |
| S5 | T5 — autres tests judicieux | 16/16 |

## Détail des classes de faits (T4)

- traces : 8 extraits du clone complet
- commits : 17 extraits du clone complet
- suites : 17 extraits du clone complet
- artefacts : 19 extraits du clone complet
- versions : 8 extraits du clone complet
- crons : 1 extraits du clone complet

## Écarts éventuels T4

Aucun — couverture bidirectionnelle intégrale.

## Checks détaillés

### S1

- [PASS] table des thèmes au format §1.12.1 (7 colonnes)
- [PASS] 7 thèmes détectés, slugs uniques kebab-case
- [PASS] statut ACTIF/CLÔTURÉ sur chaque ligne (7)
- [PASS] preuves ≥2 citées par thème (colonne non vide)
- [PASS] drift de statut tracé : caches-semantiques ACTIF → CLÔTURÉ (§3.5)
- [PASS] --theme : AUCUN clone produit (7+index du jour = production (ALL) seule)
- [PASS] spéc §1.12.1 : « AUCUN clone produit » (hôte)
- [PASS] spéc §1.12.1 : « AUCUN clone produit » (dépôt)
### S2

- [PASS] index déclare « Source de la table : exécution clone-chat --theme 2026-11-29 »
- [PASS] table index (ALL) ≡ table --theme (mêmes 7 slugs, même ordre)
- [PASS] statuts index ≡ statuts --theme
- [PASS] (ALL) = 1 clone PAR thème de la table + index (8 fichiers, §1.12.3)
- [PASS] [kps-conversion] en-tête cite la table source --theme (trace 1a2262f6cc5e0b51)
- [PASS] [ecosysteme-gif-photo] en-tête cite la table source --theme (trace 1a2262f6cc5e0b51)
- [PASS] [installation-ecosysteme] en-tête cite la table source --theme (trace 1a2262f6cc5e0b51)
- [PASS] [gen-plan-optimisation] en-tête cite la table source --theme (trace 1a2262f6cc5e0b51)
- [PASS] [git-pendances] en-tête cite la table source --theme (trace 1a2262f6cc5e0b51)
- [PASS] [clone-chat-archivage] en-tête cite la table source --theme (trace 1a2262f6cc5e0b51)
- [PASS] [caches-semantiques] en-tête cite la table source --theme (trace 1a2262f6cc5e0b51)
- [PASS] rapport produits : 7 clones + index consignés
### S3

- [PASS] [kps-conversion] check 9 : (a) sans hors-thème (b) §0bis (c) slug (d) preuves ≥2
- [PASS] [kps-conversion] checks 1-8 : §0 règle zéro, §1 sessions, §2/§3, §4 état+prochaine étape, §5 auto-clonage 9/9
- [PASS] [kps-conversion] faits spécifiques du thème préservés (3 attendus)
- [PASS] [kps-conversion] auto-suffisance périmétrique : renvoi canonique + reprise globale
- [PASS] [ecosysteme-gif-photo] check 9 : (a) sans hors-thème (b) §0bis (c) slug (d) preuves ≥2
- [PASS] [ecosysteme-gif-photo] checks 1-8 : §0 règle zéro, §1 sessions, §2/§3, §4 état+prochaine étape, §5 auto-clonage 9/9
- [PASS] [ecosysteme-gif-photo] faits spécifiques du thème préservés (3 attendus)
- [PASS] [ecosysteme-gif-photo] auto-suffisance périmétrique : renvoi canonique + reprise globale
- [PASS] [installation-ecosysteme] check 9 : (a) sans hors-thème (b) §0bis (c) slug (d) preuves ≥2
- [PASS] [installation-ecosysteme] checks 1-8 : §0 règle zéro, §1 sessions, §2/§3, §4 état+prochaine étape, §5 auto-clonage 9/9
- [PASS] [installation-ecosysteme] faits spécifiques du thème préservés (6 attendus)
- [PASS] [installation-ecosysteme] auto-suffisance périmétrique : renvoi canonique + reprise globale
- [PASS] [gen-plan-optimisation] check 9 : (a) sans hors-thème (b) §0bis (c) slug (d) preuves ≥2
- [PASS] [gen-plan-optimisation] checks 1-8 : §0 règle zéro, §1 sessions, §2/§3, §4 état+prochaine étape, §5 auto-clonage 9/9
- [PASS] [gen-plan-optimisation] faits spécifiques du thème préservés (4 attendus)
- [PASS] [gen-plan-optimisation] auto-suffisance périmétrique : renvoi canonique + reprise globale
- [PASS] [git-pendances] check 9 : (a) sans hors-thème (b) §0bis (c) slug (d) preuves ≥2
- [PASS] [git-pendances] checks 1-8 : §0 règle zéro, §1 sessions, §2/§3, §4 état+prochaine étape, §5 auto-clonage 9/9
- [PASS] [git-pendances] faits spécifiques du thème préservés (5 attendus)
- [PASS] [git-pendances] auto-suffisance périmétrique : renvoi canonique + reprise globale
- [PASS] [clone-chat-archivage] check 9 : (a) sans hors-thème (b) §0bis (c) slug (d) preuves ≥2
- [PASS] [clone-chat-archivage] checks 1-8 : §0 règle zéro, §1 sessions, §2/§3, §4 état+prochaine étape, §5 auto-clonage 9/9
- [PASS] [clone-chat-archivage] faits spécifiques du thème préservés (6 attendus)
- [PASS] [clone-chat-archivage] auto-suffisance périmétrique : renvoi canonique + reprise globale
- [PASS] [caches-semantiques] check 9 : (a) sans hors-thème (b) §0bis (c) slug (d) preuves ≥2
- [PASS] [caches-semantiques] checks 1-8 : §0 règle zéro, §1 sessions, §2/§3, §4 état+prochaine étape, §5 auto-clonage 9/9
- [PASS] [caches-semantiques] faits spécifiques du thème préservés (4 attendus)
- [PASS] [caches-semantiques] auto-suffisance périmétrique : renvoi canonique + reprise globale
- [PASS] cache §1.13 : §1-§3 sessions couvertes byte-stables (git-pendances)
- [PASS] [installation-ecosysteme] delta 2026-11-29 présent (§1.4 + §4bis)
- [PASS] [gen-plan-optimisation] delta 2026-11-29 présent (§1.4 + §4bis)
- [PASS] [git-pendances] delta 2026-11-29 présent (§1.4 + §4bis)
- [PASS] [clone-chat-archivage] delta 2026-11-29 présent (§1.4 + §4bis)
- [PASS] [caches-semantiques] delta 2026-11-29 présent (§1.4 + §4bis)
- [PASS] [kps-conversion] périmètre inchangé tracé (cache byte-stable, aucun thème inventé)
- [PASS] [ecosysteme-gif-photo] périmètre inchangé tracé (cache byte-stable, aucun thème inventé)
### S4

- [PASS] couverture clone complet → union (ALL) : 70/70 faits clés — tout écart résiduel est classé et documenté (aucun écart inexpliqué)
- [PASS] index porte la section « Faits transverses (v2.3.1 §1.12.1) »
- [PASS] les 4 faits transverses (99318bba, suites 179-181, cw-task19-projet-report.json, verify-correct-work.py) figurent dans l'index avec preuves ≥2 (R4)
- [PASS] réciproque : zéro fabrication — tout fait supplémentaire traçable au corpus de cache validé 20261128 ou au worklog
- [PASS] idempotence ×2 : re-jeu des générateurs → SHA identiques ×8 (§1.12.3 + §1.13)
### S5

- [PASS] garde thème inconnu : AUCUN clone pour slug hors table (erreur contrôlée)
- [PASS] spéc garde §1.12.2 : « thème non reconnu — choisir dans la table » (hôte)
- [PASS] spéc garde mono-thème §1.12.1 (hôte)
- [PASS] spéc garde §1.12.2 : « thème non reconnu — choisir dans la table » (dépôt)
- [PASS] spéc garde mono-thème §1.12.1 (dépôt)
- [PASS] index porte la garde (tout autre slug → erreur contrôlée)
- [PASS] nommage déterministe : <sujet>-clone-theme-<slug>-<date>.md + index, 8 uniques
- [PASS] check 10 (a) : le jumeau .yaml parse sans erreur (PyYAML 6.0.3)
- [PASS] check 10 (b) : 9 clés racines présentes (§1.14)
- [PASS] check 10 (c) : couverture — chaque section §0-§5 du clone a son équivalent
- [PASS] check 10 (d) + R-4 : idempotence bytes (parse → dump → identique)
- [PASS] R-2 provenance : meta.source_md + meta.sha256_source (SHA-256 du canonique)
- [PASS] R-1 non-canonique : le jumeau est une VUE DÉRIVÉE — son contenu est un sous-ensemble de la source Markdown (aucune information ajoutée)
- [PASS] parité skill hôte/dépôt (SHA identiques) + version 2.3.2
- [PASS] parité gabarit theme-template.md ×2
- [PASS] garde mono-source v2.3.2 présente au §0 du gabarit ×2
