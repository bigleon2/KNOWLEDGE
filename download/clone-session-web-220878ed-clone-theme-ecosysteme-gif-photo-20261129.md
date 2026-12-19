# CLONE THÉMATIQUE — ecosysteme-gif-photo — SESSION WEB-220878ED (THEME : OPTIMISATION GIF ET PHOTO DE L'ÉCOSYSTÈME (IPHONE17/18/19, GIF-ANIMATOR))

> **Date du clone** : 2026-11-29
> **Mode** : `clone-chat (ALL)` — v2.3.0 (§1.12.3, exécution Task 27 — trace 1a2262f6cc5e0b51 ; table source : exécution `clone-chat --theme` 2026-11-29)
> **Thème** : Optimisation GIF et photo de l'écosystème (iphone17/18/19, gif-animator) (slug : `ecosysteme-gif-photo`)
> **Périmètre** : fenêtres 3-10 (2026-11-23→27)
> **Preuves du périmètre (≥2)** : [clones thématiques 20261128 (cache §1.13)] + [worklog suites 176-181] + [artefacts disque download/ + commits 2ec35b6c/bb043381/3940ff83/556323db]
> **Projet global** : clone complet canonique `clone-session-web-220878ed-20261129-task27-tests-clone-chat.md` (12ᵉ génération — ce clone thématique en dérive)
> **Version clone-chat** : 2.3.0
> **Statut du thème** : CLÔTURÉ

---

## §0 — RÈGLE ZÉRO — CONTEXTE PERDU + PÉRIMÈTRE

Les fichiers des sessions précédentes n'existent pas dans cette nouvelle session.
Tu dois **reconstruire** l'intégralité du contexte du thème à partir de ce document.
Ne jamais utiliser le verbe « conserver » — tout est à recréer.

Contexte matériel : sandbox `/home/z/my-project/` ; dépôt `KNOWLEDGE-repo/` (branche main, parité 0/0 à 6453546d) ; session `web-220878ed-c362-40f9-b12a-5aa08335c14d` ; langue FRANÇAIS exclusif (règle d'or n°6).

**Auto-suffisance périmétrique** : ce clone se suffit AU PÉRIMÈTRE du thème `ecosysteme-gif-photo`
pour reprendre ce sous-projet. La reprise GLOBALE de la discussion exige le clone complet
canonique ou `clone-chat (ALL)` — ce clone thématique ne remplace jamais l'instantané
de clôture canonique.

### §0bis — Exclusions (hors périmètre du thème)

| # | Exclu (thème / sections) | Où le retrouver |
|---|--------------------------|-----------------|
| 1 | thème « kps-conversion » (hors périmètre ecosysteme-gif-photo) | clone thématique dédié `…clone-theme-kps-conversion-20261129.md` ou clone complet canonique `clone-session-web-220878ed-20261129-task27-tests-clone-chat.md` |
| 2 | thème « installation-ecosysteme » (hors périmètre ecosysteme-gif-photo) | clone thématique dédié `…clone-theme-installation-ecosysteme-20261129.md` ou clone complet canonique `clone-session-web-220878ed-20261129-task27-tests-clone-chat.md` |
| 3 | thème « gen-plan-optimisation » (hors périmètre ecosysteme-gif-photo) | clone thématique dédié `…clone-theme-gen-plan-optimisation-20261129.md` ou clone complet canonique `clone-session-web-220878ed-20261129-task27-tests-clone-chat.md` |
| 4 | thème « git-pendances » (hors périmètre ecosysteme-gif-photo) | clone thématique dédié `…clone-theme-git-pendances-20261129.md` ou clone complet canonique `clone-session-web-220878ed-20261129-task27-tests-clone-chat.md` |
| 5 | thème « clone-chat-archivage » (hors périmètre ecosysteme-gif-photo) | clone thématique dédié `…clone-theme-clone-chat-archivage-20261129.md` ou clone complet canonique `clone-session-web-220878ed-20261129-task27-tests-clone-chat.md` |
| 6 | thème « caches-semantiques » (hors périmètre ecosysteme-gif-photo) | clone thématique dédié `…clone-theme-caches-semantiques-20261129.md` ou clone complet canonique `clone-session-web-220878ed-20261129-task27-tests-clone-chat.md` |

---


## §1 — CHRONOLOGIE DU THÈME

### §1.1 Résumé du thème

Le sous-projet photo/GIF a doté l'écosystème de trois pipelines photo générationnels (iphone17/18/19 : grilles d'analyse A1-C3, moteurs de décision R1-R19, garde-fous fidélité G1-G7) et de deux skills GIF (gif-animator + gif-animator-pro). Il a produit la série PA-GROUPE (5 images + contact sheets + deux GIF « groupe vivant », dont un marqué) et le prompt de garde anti-modifications. CLÔTURÉ avec une pendance propriétaire-seul reconduite : n°5 mouvement GIF dans la description.

### §1.2 Table des sessions du thème

| # | Date | Session / fenêtre | Livrables du thème |
|---|------|-------------------|--------------------|
| 1 | 2026-11-23 | F3 (photo qualité + GIF) | plan-task6-photo-groupe-vivant.md, plan-task7, skills iphone17/18, clone 3ᵉ |
| 2 | 2026-11-24 | F4 (clôture photo-gif + iphone19) | clone 4ᵉ, skill iphone19 (rumeur calibrée), PA-GROUPE-001→005, GIF groupe-vivant + marqué |
| 3 | 2026-11-23→27 | F5-F10 (consolidation) | gif-animator(+pro) installés, PROMPT-GIF-anti-modifications-v2.md, clones 5ᵉ |

---

## §2 — ARTEFACTS DU THÈME

### §2.1 Skills créés ou modifiés (thème)

#### iphone17 v2.0

- **Description** : pipeline photo génération 17 (preset iphone17_max, restauration argentique)
- **Spécification fonctionnelle et technique** : grille ANALYSE-v2, R1-R17, QC 11 critères
- **Relations** : iphone18 (supersédé)

#### iphone18 v1.x

- **Description** : pipeline photo génération 18 (R18 ouverture variable ƒ/1.48-ƒ/4.0)
- **Spécification fonctionnelle et technique** : preset iphone18_max
- **Relations** : iphone19

#### iphone19 v0.12.1

- **Description** : pipeline ANTICIPÉ 2027 (R19 pixel binning 16-en-1, règles absolues 1-15, QC 14)
- **Spécification fonctionnelle et technique** : scripts/editer-image.mjs
- **Relations** : iphone18

#### gif-animator + gif-animator-pro

- **Description** : animation GIF de sprites/émojis (deux niveaux)
- **Spécification fonctionnelle et technique** : scripts/gif_sprite_gif(_pro).py
- **Relations** : image-edit

### §2.2 Scripts créés ou modifiés (thème)

*Aucun script dédié sur ce thème.*

### §2.3 Artefacts produits (thème)

| Fichier | Taille | Description |
|---------|--------|-------------|
| `download/PA-GROUPE-005-groupe-vivant-marque.gif` | 9,2 Mo | GIF groupe vivant avec marque |
| `download/PA-GROUPE-003-groupe-vivant.gif` | 7,3 Mo | GIF groupe vivant |
| `download/PA-GROUPE-003-contact-sheet.png` | 350 Ko | planche contact série |
| `download/PROMPT-GIF-anti-modifications-v2.md` | 9,4 Ko | garde anti-modifications visages/éléments |

---

## §3 — DÉCISIONS CLÉS DU THÈME

### §3.1 Décisions de l'utilisateur (thème)

| # | Décision | Contexte | Conséquence |
|---|----------|----------|-------------|
| 1 | Trois générations de pipeline photo co-existantes (17 confirmé, 18 confirmé, 19 anticipé) | couverture époques + rumeurs calibrées | skills iphone17/18/19 installés, supersession documentée |
| 2 | Garde-fous fidélité stricte (G1-G7) — zéro élément ajouté | non-modification des visages sans directive | règle absolue 15 + QC 14 (iphone19) |

### §3.2 Bugs corrigés (thème)

| # | Bug | Cause | Fix | Résultat |
|---|-----|-------|-----|----------|
| — | Aucun bug corrigé sur ce thème | — | — | — |

### §3.3 Conventions établies (thème)

| Convention | Règle | Exemple |
|------------|-------|---------|
| Rendu photo | presets de rendu §6 par génération ; restauration argentique sans colorisation inventée | preset iphone18_max |

### §3.5 Évolutions de contexte du thème (Context Drift)

| # | Type | Avant | Après | Session | Ligne worklog | Raison |
|---|------|-------|-------|---------|---------------|--------|
| 1 | ENRICHISSEMENT | iphone17 seul | iphone18 + iphone19 (R18/R19) | 3-4 | suites 165-166 | évolutions générationnelles Apple |

---

### §1.4 Delta 2026-11-29

Périmètre inchangé depuis le 2026-11-28 — aucune nouvelle session sur ce thème.
Le contenu §1-§3 est réutilisé byte-stable du clone thématique du 2026-11-28 (cache d'analyse §1.13, v2.2.0) ; statut CLÔTURÉ reconduit.

### §4bis État courant (2026-11-29)

CLÔTURÉ — aucune activité depuis le 2026-11-28, aucun livrable nouveau.
Prochaine étape exécutable : aucune (thème clôturé — réouverture par le propriétaire uniquement).

---

## §4 — INSTRUCTIONS DE REPRISE DU THÈME

### État courant du sous-projet

Voir §4bis (état à la date du clone, 2026-11-29) — HEAD dépôt 6453546d, parité 0/0, cron 553419 actif, écosystème INSTALLE certification 6/6.

### Prochaine étape exécutable

Voir §4bis — la prochaine action concrète du sous-projet y est énoncée.

### Fichiers à reconstruire en priorité

1. **`/home/z/my-project/KNOWLEDGE-repo/`** (clone git) — si absent : re-clone `github.com/bigleon2/KNOWLEDGE` (branche main).
2. **`skills/clone-chat/`** v2.3.0 + gabarits `références/` — depuis le miroir dépôt (parité SHA ×2).
3. **`worklog.md`** (hôte + dépôt) — append-only, dernière suite = 181.

---

## §5 — AUTO-CLONAGE THÉMATIQUE

Ce clone est auto-référentiel SUR SON PÉRIMÈTRE :

1. Reprendre le sous-projet dans une nouvelle session avec ce clone.
2. À la clôture du sous-projet : ré-exécuter `clone-chat (ecosysteme-gif-photo)` — le clone
   thématique grandit par ses propres sessions (§1-§3 enrichis, §0/§0bis/§4-§5 régénérés).
3. Pour une carte à jour des thèmes : `clone-chat --theme` ; pour tout exporter : `clone-chat (ALL)`.
4. Le clone complet de clôture demeure canonique et absorbe ce sous-projet.

**Validation** : 8 checks standards + check 9 (cohérence thématique) = 9/9 PASS.
