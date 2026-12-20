# CLONE THÉMATIQUE — REPRODUCTION KPS-CONVERTER — Reproduction KPS, tests photo, conversion identique parente (web-92d3e6e0)

> **Date du clone** : 2026-12-20
> **Mode** : `clone-chat (ALL)` — v2.3.2
> **Thème** : Reproduction du full stack kps-converter (slug : reproduction-kps-converter)
> **Périmètre** : suites worklog 193-196 + continuations 2026-12-04 (2026-11-30 → 2026-12-04, traces 1a22ab3483e3e60d · 1a22180f31f0d481 · 1a2421f825a60695)
> **Preuves du périmètre (≥2)** : worklog l. 283-358 (suites 193-196 + 12-04) · kps-converter/ 47 fichiers byte-identiques au zip · plan-task37 + checklist amendée + rapport-cw-task37-projet
> **Projet global** : clone complet de référence clone-chat-session-web-92d3e6e0-20261220.md
> **Version clone-chat** : 2.3.2

---

## §0 — RÈGLE ZÉRO — CONTEXTE PERDU + PÉRIMÈTRE

Les fichiers des sessions précédentes n'existent pas dans cette nouvelle session. Tu dois **reconstruire** l'intégralité du contexte du thème à partir de ce document. Ne jamais utiliser le verbe « conserver » — tout est à recréer.

**Auto-suffisance périmétrique** : ce clone se suffit AU PÉRIMÈTRE du thème reproduction-kps-converter pour reprendre ce sous-projet. La reprise GLOBALE de la discussion exige le clone complet ou `clone-chat (ALL)` — ce clone thématique ne remplace jamais l'instantané de clôture canonique.

**Garde mono-source (v2.3.2)** : toute demande hors périmètre → orienter vers le clone complet, cf. §0bis ; zéro improvisation hors ancrage — la présente garde dérive du §0 ci-dessus (auto-suffisance périmétrique), elle n'est jamais une seconde spécification.

### §0bis — Exclusions (hors périmètre du thème)

| # | Exclu (thème / sections) | Où le retrouver |
|---|--------------------------|-----------------|
| 1 | Régénération du plan gen-plan STEP (suites 197-198) | clone thématique plan-step-regen-cw-push |
| 2 | Comparatif parente vs reproduction (199-200) | clone thématique comparatif-kps-parente |
| 3 | Tests fonctionnels photo (201-203) | clone thématique tests-fonctionnels-photo |
| 4 | Conversion KPS identique parente (204-207) | clone thématique conversion-kps-identique-parente |
| 5 | PUSH, garde É1-INSTALL, parité worklog (transverses) | clone complet §3.3 + index des thèmes |

---

## §1 — CHRONOLOGIE DU THÈME

### §1.1 Résumé du thème

Le full stack kps-converter (React 18 + Vite 5 + TS + Tailwind / Express 4 + Zod + Prisma 6 + SQLite, 11 contrats REST, 4 règles d'idempotence, audit C1-C10 miroir client/serveur byte-identique, Docker mono-conteneur) a été reproduit à l'identique depuis les 4 sources documentées de la discussion parente (clone Task 5, résumé 12 pages, worklog, extraction JSON) — le code original étant irrécupérable (zip jamais poussé, hôte recyclé). Livrables : arbre 47 fichiers byte-identique au zip, plan E8-scellé D001-D010, correct-work 10/10 + docker 15/15, re-jeu post-recyclage prouvant la reproductibilité intégrale. La consignation a été répliquée au dépôt distant par voie plugin authentifiée (marqueur de test poussé par erreur puis nettoyé — leçon : voie plugin réservée aux consignations réelles).

### §1.2 Table des sessions du thème

| # | Date | Session / fenêtre | Livrables du thème |
|---|------|-------------------|--------------------|
| 1 | 2026-11-30 | Task 36bis / suite 193 — « met à jour le dépôt grâce à ma clé » | Consignation au miroir, nettoyage marqueur 28c0c887 |
| 2 | 2026-11-30 | Task 37 / suites 194-196 (continuations cron 553419) | Reproduction 47 fichiers · plan E8 · CW 10/10 · docker 15/15 · zip 2,5 Mo |
| 3 | 2026-12-04 | Task 37 continuation 18:20 (disque) | Re-jeu post-recyclage : npm ci ×3, seed idempotent, tsc, 26/26 |
| 4 | 2026-12-04 | Task 37 continuation 18:40 (CW + PUSH miroir) | Amendement 47 fichiers · consignation répliquée (dc3dc76c → 848d76e6) |

### §1.3 Détail par session

**2026-11-30** : reproduction depuis les 4 sources (6 échecs documentés cause→fix→rejeu : DATABASE_URL plateforme, path beforeAll, 2 fixtures incomplètes, cache 201→200 écrit avant réponse, 413 >10 Mo, 6 typages TS) ; tsc 0 erreur ×2, build Vite 165,66 kB gzip 52,83, 26/26 tests dont les 7 exigés. Suite 193 : marqueur de test 283084d4 poussé par erreur via plugin → nettoyé (28c0c887), leçon consignée.
**2026-12-04** : AMNESIE-DETECTEE → réinjection + bootstrap INSTALLE-REPARÉ (certification ALL PASS 6/6) ; re-lecture intégrale du dernier clone parent (7ᵉ génération) ; écart comptage corrigé (« 58 fichiers » comptait des répertoires → 47 SHA-256 vérifiés) ; PUSH miroir par voie plugin (jeton jamais manipulé, KO-L009).

---

## §2 — ARTEFACTS DU THÈME

### §2.1 Skills créés ou modifiés (thème)

Aucun — mobilisés : gen-plan v3.49.0 (plan E8 D001-D010), correct-work v2.12.2 (projet 10/10, docker 15/15).

### §2.2 Scripts créés ou modifiés (thème)

| Script | Description | Preuve |
|--------|-------------|--------|
| scripts/verifier_cw_task37.py | Harnais CW projet B1-B10 (re-jeuable à froid) | rapport-cw-task37-projet.md 10/10 |
| scripts/verifier_docker_task37.py | Vérification Docker manualisée 15/15 | compose up à rejouer sur poste équipé (réserve) |

### §2.3 Artefacts produits (thème)

| Fichier | Taille | Description |
|---------|--------|-------------|
| kps-converter/ | ~2,5 Mo | Arbre 47 fichiers byte-identique au zip (SHA-256 : 0 manquant, 0 divergent) |
| download/kps-converter-src.zip | 2,5 Mo | Archive de la reproduction (58 entrées listées, 47 fichiers) |
| download/plan-task37-reproduction-kps-converter.md | ~4 Ko | Plan E8-scellé D001-D010 |
| download/rapport-task37-checklist.md | ~5 Ko | Checklist §8 + amendement 47 fichiers (2026-12-04) |
| download/task37-extraction-resume-fullstack.md | ~15 Ko | Extraction texte du résumé 12 p. parent |

---

## §3 — DÉCISIONS CLÉS DU THÈME

### §3.1 Décisions de l'utilisateur (thème)

| # | Décision | Contexte | Conséquence |
|---|----------|----------|-------------|
| 1 | Reproduire le full stack parent | Code original perdu (zip jamais poussé) | Reproduction documentaire 47 fichiers, reproductibilité prouvée |
| 2 | « Met à jour le dépôt grâce à ma clé » | PAT fournie (KO-L009) | Consignation miroir ; leçon marqueur de test |

### §3.2 Bugs corrigés (thème)

| # | Bug | Cause | Fix | Résultat |
|---|-----|-------|-----|----------|
| 1 | .env non pris en compte | DATABASE_URL plateforme prime | .env relatif au dossier du schéma | Setup déterministe |
| 2 | Rejeu idempotence 201 ≠ 200 | Cache écrit après réponse | Écriture avant réponse | Contrat résumé parent respecté |
| 3 | Upload >10 Mo → 500 | LIMIT_FILE_SIZE non mappé | 413 format unifié | Contrat renforcé |
| 4 | Comptage « 58 fichiers » | Répertoires comptés | Amendement 47 SHA-256 | Rapport corrigé append-only |

### §3.3 Conventions établies (thème)

| Convention | Règle | Exemple |
|------------|-------|---------|
| Reproduction documentaire | Sources = clones + résumé + worklog + extraction, jamais d'invention | 4 sources croisées Task 37 |
| Voie plugin GitHub | Réservée aux consignations réelles, jamais aux tests | Leçon 283084d4 → 28c0c887 |

### §3.5 Évolutions de contexte du thème (Context Drift)

| # | Type | Avant | Après | Session | Ligne worklog | Raison |
|---|------|-------|-------|---------|---------------|--------|
| 1 | CORRECTION | Checklist « 58 fichiers » | 47 fichiers vérifiés SHA-256 | suite 196/12-04 | worklog l. ~349 | Comptage répertoires |
| 2 | ENRICHISSEMENT | Reproduction statique | Re-jeu post-recyclage (installs, seed, tsc, 26/26) | 2026-12-04 18:20 | worklog l. ~344 | Preuve de reproductibilité |

---

## §4 — INSTRUCTIONS DE REPRISE DU THÈME

### État courant du sous-projet

CLOSE — arbre kps-converter/ vivant au dépôt (47 fichiers + build), zip src 2,5 Mo, consignation répliquée, reproductibilité prouvée par re-jeu intégral.

### Prochaine étape exécutable

Aucune pour ce sous-projet (CLOSE) — les suites de la discussion (comparatif, tests photo, alignement parent) sont portées par leurs clones thématiques respectifs.

### Fichiers à reconstruire en priorité

1. **kps-converter/** (arbre) — l'objet reproduit, byte-identique au zip
2. **download/rapport-task37-checklist.md** — l'état de conformité (amendé 47)
3. **download/plan-task37-reproduction-kps-converter.md** — le plan E8 de référence

---

## §5 — AUTO-CLONAGE THÉMATIQUE

Ce clone est auto-référentiel SUR SON PÉRIMÈTRE :

1. Reprendre le sous-projet dans une nouvelle session avec ce clone
2. À la clôture : ré-exécuter `clone-chat (reproduction-kps-converter)` — le clone thématique grandit par ses propres sessions (§1-§3 enrichis, §0/§0bis/§4-§5 régénérés)
3. Pour une carte à jour des thèmes : `clone-chat --theme`
4. Le clone complet de clôture de la session globale demeure canonique et absorbe ce sous-projet

**Validation** : 8 checks standards + check 9 (cohérence thématique) = 9/9 PASS.
