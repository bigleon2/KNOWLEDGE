# CLONE THÉMATIQUE — kps-conversion — SESSION WEB-220878ED (THEME : MISE EN PAGE ET CONVERSION KPS (PDF→KPS, PHOTO))

> **Date du clone** : 2026-11-29
> **Mode** : `clone-chat (ALL)` — v2.3.0 (§1.12.3, exécution Task 27 — trace 1a2262f6cc5e0b51 ; table source : exécution `clone-chat --theme` 2026-11-29)
> **Thème** : Mise en page et conversion KPS (PDF→KPS, photo) (slug : `kps-conversion`)
> **Périmètre** : fenêtres 1-10 (2026-11-23→27)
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

**Auto-suffisance périmétrique** : ce clone se suffit AU PÉRIMÈTRE du thème `kps-conversion`
pour reprendre ce sous-projet. La reprise GLOBALE de la discussion exige le clone complet
canonique ou `clone-chat (ALL)` — ce clone thématique ne remplace jamais l'instantané
de clôture canonique.

### §0bis — Exclusions (hors périmètre du thème)

| # | Exclu (thème / sections) | Où le retrouver |
|---|--------------------------|-----------------|
| 1 | thème « ecosysteme-gif-photo » (hors périmètre kps-conversion) | clone thématique dédié `…clone-theme-ecosysteme-gif-photo-20261129.md` ou clone complet canonique `clone-session-web-220878ed-20261129-task27-tests-clone-chat.md` |
| 2 | thème « installation-ecosysteme » (hors périmètre kps-conversion) | clone thématique dédié `…clone-theme-installation-ecosysteme-20261129.md` ou clone complet canonique `clone-session-web-220878ed-20261129-task27-tests-clone-chat.md` |
| 3 | thème « gen-plan-optimisation » (hors périmètre kps-conversion) | clone thématique dédié `…clone-theme-gen-plan-optimisation-20261129.md` ou clone complet canonique `clone-session-web-220878ed-20261129-task27-tests-clone-chat.md` |
| 4 | thème « git-pendances » (hors périmètre kps-conversion) | clone thématique dédié `…clone-theme-git-pendances-20261129.md` ou clone complet canonique `clone-session-web-220878ed-20261129-task27-tests-clone-chat.md` |
| 5 | thème « clone-chat-archivage » (hors périmètre kps-conversion) | clone thématique dédié `…clone-theme-clone-chat-archivage-20261129.md` ou clone complet canonique `clone-session-web-220878ed-20261129-task27-tests-clone-chat.md` |
| 6 | thème « caches-semantiques » (hors périmètre kps-conversion) | clone thématique dédié `…clone-theme-caches-semantiques-20261129.md` ou clone complet canonique `clone-session-web-220878ed-20261129-task27-tests-clone-chat.md` |

---


## §1 — CHRONOLOGIE DU THÈME

### §1.1 Résumé du thème

Le sous-projet KPS portait la mise en page premium et la conversion de documents industriels : manuel KPS Premium (docx/pdf optimisé après audit de mise en page), convertisseur KPS2 (source archivée), extraction d'un standard non-KPS (MO-MF-013-F) et sa standardized work TA-S-3055-020 au format fiche. Cinq clones de la lignée (1ᵉʳ à 5ᵉ) ont archivé ces étapes et deux rapports correct-work task10 ont verrouillé la conversion. Le sous-projet est CLÔTURÉ : tous les livrables reposent dans download/.

### §1.2 Table des sessions du thème

| # | Date | Session / fenêtre | Livrables du thème |
|---|------|-------------------|--------------------|
| 1 | 2026-11-23 | F1 (mise en page) | plan-task2-mise-en-page.md, rapport-audit-mise-en-page.md, rapport-tests-mise-en-page.md, clone 1ᵉʳ |
| 2 | 2026-11-23 | F2 (KPS2 converter) | plan-task5-kps2-converter.md, rapport-kps2-checklist.md, kps-converter-src.zip, clone 2ᵉ |
| 3 | 2026-11-23→27 | F3-F5 (photo + conversion standard) | source-standard-non-KPS-MO-MF-013-F.jpg, extraction JSON, fiche TA-S-3055-020, clones 3ᵉ-5ᵉ, rapports cw-task10 |
| 4 | 2026-11-27 | F6 (manuel premium optimisé) | Manuel-KPS-Premium.docx/pdf + version optimisée, PROMPT-MAITRE-KPS-2-FULLSTACK-GLM-FINAL-v2.md |

---

## §2 — ARTEFACTS DU THÈME

### §2.1 Skills créés ou modifiés (thème)

#### docx (plateforme)

- **Description** : génération du manuel KPS Premium et de ses versions optimisées (tables sans colonne vide, pagination auditée)
- **Spécification fonctionnelle et technique** : pdf + docx skill plateforme, polices Noto SC
- **Relations** : mise-en-page (direction artistique éditoriale)

### §2.2 Scripts créés ou modifiés (thème)

*Aucun script dédié sur ce thème.*

### §2.3 Artefacts produits (thème)

| Fichier | Taille | Description |
|---------|--------|-------------|
| `download/Manuel-KPS-Premium-optimise.docx` | 690 Ko | manuel premium optimisé (audit DA appliqué) |
| `download/Manuel-KPS-Premium-optimise.pdf` | 1,77 Mo | export PDF du manuel optimisé |
| `download/kps-converter-src.zip` | 7,9 Mo | source du convertisseur KPS2 archivée |
| `download/fiche-kps-standardized-work-TA-S-3055-020.pdf` | 2,5 Mo | standardized work exportée |
| `download/extraction-standard-non-KPS-MO-MF-013-F.json` | 9,7 Ko | extraction structurée du standard |
| `download/clone-session-web-220878ed-20261127-conversion-kps.md` | 18 Ko | clone 5ᵉ (clôture conversion) |

---

## §3 — DÉCISIONS CLÉS DU THÈME

### §3.1 Décisions de l'utilisateur (thème)

| # | Décision | Contexte | Conséquence |
|---|----------|----------|-------------|
| 1 | Mise en page niveau magazine pour le manuel KPS (audit DA) | qualité éditoriale exigée par le propriétaire | version optimisée produite + audit PASS |
| 2 | Archivage source convertisseur en ZIP | réversibilité de la conversion | kps-converter-src.zip présent |

### §3.2 Bugs corrigés (thème)

| # | Bug | Cause | Fix | Résultat |
|---|-----|-------|-----|----------|
| 1 | Mise en page initiale non conforme aux règles DA (titres orphelins, colonnes) | première génération sans audit | audit mise-en-page + corrections + re-rendu | rapport-audit + version optimisée |

### §3.3 Conventions établies (thème)

| Convention | Règle | Exemple |
|------------|-------|---------|
| Livrables download/ | tout livrable final sous download/ avec nom descriptif kebab-case | Manuel-KPS-Premium-optimise.pdf |

### §3.5 Évolutions de contexte du thème (Context Drift)

| # | Type | Avant | Après | Session | Ligne worklog | Raison |
|---|------|-------|-------|---------|---------------|--------|
| — | — | — | — | — | — | Aucune évolution de contexte détectée pour ce thème |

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
2. À la clôture du sous-projet : ré-exécuter `clone-chat (kps-conversion)` — le clone
   thématique grandit par ses propres sessions (§1-§3 enrichis, §0/§0bis/§4-§5 régénérés).
3. Pour une carte à jour des thèmes : `clone-chat --theme` ; pour tout exporter : `clone-chat (ALL)`.
4. Le clone complet de clôture demeure canonique et absorbe ce sous-projet.

**Validation** : 8 checks standards + check 9 (cohérence thématique) = 9/9 PASS.
