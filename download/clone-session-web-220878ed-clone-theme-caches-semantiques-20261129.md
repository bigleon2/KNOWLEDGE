# CLONE THÉMATIQUE — caches-semantiques — SESSION WEB-220878ED (THEME : CACHES SÉMANTIQUES (ANALYSE + OPTIMISATION DES 3 SKILLS))

> **Date du clone** : 2026-11-29
> **Mode** : `clone-chat (ALL)` — v2.3.0 (§1.12.3, exécution Task 27 — trace 1a2262f6cc5e0b51 ; table source : exécution `clone-chat --theme` 2026-11-29)
> **Thème** : Caches sémantiques (analyse + optimisation des 3 skills) (slug : `caches-semantiques`)
> **Périmètre** : fenêtre 15 (2026-11-28)
> **Preuves du périmètre (≥2)** : [clones thématiques 20261128 (cache §1.13)] + [worklog suites 176-181] + [artefacts disque download/ + commits 2ec35b6c/bb043381/3940ff83/556323db]
> **Projet global** : clone complet canonique `clone-session-web-220878ed-20261129-task27-tests-clone-chat.md` (12ᵉ génération — ce clone thématique en dérive)
> **Version clone-chat** : 2.3.0
> **Statut du thème** : CLÔTURÉ (livré fenêtre 15, re-jeux en place, aucune activité depuis)

---

## §0 — RÈGLE ZÉRO — CONTEXTE PERDU + PÉRIMÈTRE

Les fichiers des sessions précédentes n'existent pas dans cette nouvelle session.
Tu dois **reconstruire** l'intégralité du contexte du thème à partir de ce document.
Ne jamais utiliser le verbe « conserver » — tout est à recréer.

Contexte matériel : sandbox `/home/z/my-project/` ; dépôt `KNOWLEDGE-repo/` (branche main, parité 0/0 à 6453546d) ; session `web-220878ed-c362-40f9-b12a-5aa08335c14d` ; langue FRANÇAIS exclusif (règle d'or n°6).

**Auto-suffisance périmétrique** : ce clone se suffit AU PÉRIMÈTRE du thème `caches-semantiques`
pour reprendre ce sous-projet. La reprise GLOBALE de la discussion exige le clone complet
canonique ou `clone-chat (ALL)` — ce clone thématique ne remplace jamais l'instantané
de clôture canonique.

### §0bis — Exclusions (hors périmètre du thème)

| # | Exclu (thème / sections) | Où le retrouver |
|---|--------------------------|-----------------|
| 1 | thème « kps-conversion » (hors périmètre caches-semantiques) | clone thématique dédié `…clone-theme-kps-conversion-20261129.md` ou clone complet canonique `clone-session-web-220878ed-20261129-task27-tests-clone-chat.md` |
| 2 | thème « ecosysteme-gif-photo » (hors périmètre caches-semantiques) | clone thématique dédié `…clone-theme-ecosysteme-gif-photo-20261129.md` ou clone complet canonique `clone-session-web-220878ed-20261129-task27-tests-clone-chat.md` |
| 3 | thème « installation-ecosysteme » (hors périmètre caches-semantiques) | clone thématique dédié `…clone-theme-installation-ecosysteme-20261129.md` ou clone complet canonique `clone-session-web-220878ed-20261129-task27-tests-clone-chat.md` |
| 4 | thème « gen-plan-optimisation » (hors périmètre caches-semantiques) | clone thématique dédié `…clone-theme-gen-plan-optimisation-20261129.md` ou clone complet canonique `clone-session-web-220878ed-20261129-task27-tests-clone-chat.md` |
| 5 | thème « git-pendances » (hors périmètre caches-semantiques) | clone thématique dédié `…clone-theme-git-pendances-20261129.md` ou clone complet canonique `clone-session-web-220878ed-20261129-task27-tests-clone-chat.md` |
| 6 | thème « clone-chat-archivage » (hors périmètre caches-semantiques) | clone thématique dédié `…clone-theme-clone-chat-archivage-20261129.md` ou clone complet canonique `clone-session-web-220878ed-20261129-task27-tests-clone-chat.md` |

---


## §1 — CHRONOLOGIE DU THÈME

### §1.1 Résumé du thème

Le sous-projet caches sémantiques (fenêtre 15) a analysé les trois skills ciblés : gen-plan possédait DÉJÀ R2-CACHE (hook E9-E14 + cache-verdicts.py v1.0.0) — non modifié car adéquat ; correct-work et clone-chat n'en avaient aucun — implémentations ciblées : correct-work v2.12.2 (§1.4bis : contrôles mécaniques NON-preuve via le wrapper, jamais verdict final/AVEUGLE/preuve ×2) et clone-chat v2.2.0 (§1.13 : cache d'analyse des clones). Cascade complète : KB ×2, invariants ECO_SKILLS, PM correct-work v2.12.2 par cascade mécanique verrouillée (v2.12.1 archivé R4), arbitre canonique recalibré. Batterie 52/52 ×2 (gain rejeu ≥10× sur scan réel), CW 25/25 ×2. Frontière commune : « un verdict figé n'est JAMAIS une preuve en soi ».

### §1.2 Table des sessions du thème

| # | Date | Session / fenêtre | Livrables du thème |
|---|------|-------------------|--------------------|
| 1 | 2026-11-28 | Task 19 (suite 175) — analyse | 3 verdicts consignés (présent/adéquat, absent/implémenté ×2) |
| 2 | 2026-11-28 | Task 19 (suite 175) — implémentation | v2.12.2 + v2.2.0 + KB + PM cascade + invariants (commits 334c059a/dbb92803/8a0eae0c) |
| 3 | 2026-11-28 | Task 19 (suite 175) — tests + CW | $FACON2 52/52 ×2 (S2 fixture, S5 scan réel ≥10×) ; CW PASS 25/25 ×2 (commits 77f44959/25a5a1f4) |

---

## §2 — ARTEFACTS DU THÈME

### §2.1 Skills créés ou modifiés (thème)

#### correct-work v2.12.2

- **Description** : vérification/correction — §1.4bis re-jeux et cache de verdicts (cache-verdicts.py, frontière preuve)
- **Spécification fonctionnelle et technique** : 512 L, matrice §12 +1 ligne, arbitre canonique recalibré 16/16
- **Relations** : gen-plan (R2-CACHE source unique), clone-chat

#### clone-chat v2.2.0

- **Description** : clonage — §1.13 cache d'analyse des clones (gabarit et modes thématiques : cf. table §0bis, thème dédié au clonage)
- **Spécification fonctionnelle et technique** : grille clone incrémental 3000 #token
- **Relations** : correct-work, gen-plan

### §2.2 Scripts créés ou modifiés (thème)

#### cache-verdicts.py v1.0.0

- **Description** : wrapper cache : clé SHA-256(commande + état taille/mtime_ns cibles), rejeu sans ré-appel, --force, stats, clear, selftest 12
- **Signature / invariant** : cache tmp/cache-verdicts/ ; gain ≥10× mesuré
- **Chemin** : `hôte + dépôt`

#### task19-cascade-correctwork-v2122.py

- **Description** : cascade PM v2.12.1→v2.12.2 (subs verrouillées, archivage R4, NO-OP ×2)
- **Signature / invariant** : 818 L générés
- **Chemin** : `hôte + dépôt`

#### task19-tests-caches-semantiques.py

- **Description** : batterie S1-S6 52 checks (comportement réel cache, invalidation, --force, stats)
- **Signature / invariant** : 52/52 ×2
- **Chemin** : `hôte + dépôt`

#### verifier_cw_task19.py

- **Description** : arbitre CW B1-B5 25 checks réels (correctif faux positif « [4/6] »)
- **Signature / invariant** : 25/25 ×2
- **Chemin** : `hôte + dépôt`

### §2.3 Artefacts produits (thème)

| Fichier | Taille | Description |
|---------|--------|-------------|
| `download/rapport-cw-task19-projet.md` | 2,1 Ko | CW --bloc PASS 25/25 |
| `skills/@mon-ecosysteme/PROMPT-MAITRE-CORRECT-WORK-v2.12.2.md` | 818 L | PM vivant (cascade) |
| `skills/@historique/prompts-maitres/correct-work/PROMPT-MAITRE-CORRECT-WORK-v2.12.1.md` | 806 L | archivage R4 byte-identité |

---

## §3 — DÉCISIONS CLÉS DU THÈME

### §3.1 Décisions de l'utilisateur (thème)

| # | Décision | Contexte | Conséquence |
|---|----------|----------|-------------|
| 1 | gen-plan NON modifié (R2-CACHE adéquat) | « optimise-les s'il le faut » — pas de sur-optimisation | v3.49.0 inchangée |
| 2 | correct-work : cache AUTORISÉ uniquement hors-preuve ; clone-chat : cache de COLLECTE jamais de VALIDATION | « un verdict figé n'est JAMAIS une preuve en soi » | §1.4bis + §1.13 |
| 3 | Cascade d'invariants dans le MÊME commit que la montée (C7) | 2 FAIL détectés par re-jeu (invariants retard) | leçon consignée |

### §3.2 Bugs corrigés (thème)

| # | Bug | Cause | Fix | Résultat |
|---|-----|-------|-----|----------|
| 1 | verify-correct-work FAIL « 2.12.2 != 2.12.1 » | attente figée PM_PATH/EXPECTED_VERSION | recalibrage atomique arbitre | 16/16 PASS |
| 2 | Arbitre CW faux FAIL certification | motif « [4/6] » = index d'arbitre (faux positif) | condition succès exacte | 25/25 ×2 |

### §3.3 Conventions établies (thème)

| Convention | Règle | Exemple |
|------------|-------|---------|
| Frontière cache/preuve (C5) | rejeux intermédiaires via cache avec mention « rejeu (cache) » ; verdict final/AVEUGLE/idempotence ×2 toujours réels | correct-work §1.4bis + docstring cache-verdicts.py |
| Cascade d'invariants (C7) | SKILL.md + KB + invariant ECO_SKILLS + PM + arbitres dans le même commit | commits fenêtre 15 |

### §3.5 Évolutions de contexte du thème (Context Drift)

| # | Type | Avant | Après | Session | Ligne worklog | Raison |
|---|------|-------|-------|---------|---------------|--------|
| 1 | ENRICHISSEMENT | correct-work sans cache | v2.12.2 §1.4bis | 19 | suite 175 | directive fenêtre 15 |
| 2 | ENRICHISSEMENT | clone-chat sans cache | v2.2.0 §1.13 | 19 | suite 175 | directive fenêtre 15 |
| 3 | SANS OBJET (constat) | gen-plan R2-CACHE | inchangé — adéquat | 19 | suite 175 | analyse |

---

### §1.4 Delta 2026-11-29 (statut — cache §1.13 : contenu fenêtre 15 byte-stable)

Aucune nouvelle session sur ce thème depuis la fenêtre 15 (2026-11-28, directive trace
1a221c134d34e9d1). Le sous-projet
est CLÔTURÉ : les trois livrables (règle R2-CACHE gen-plan héritée v3.38.0, correct-work
v2.12.2 §1.4bis, clone-chat v2.2.0 §1.13) sont en place et rejoués en usage courant —
correct-work §1.4bis consommé par le rapport Task 23 (16/16, 2026-11-28), clone-chat
§1.13 appliqué aux exécutions (ALL)/complètes des Tasks 20, 25 et 27. Clôture confirmée
par les constats des suites 178-181 (aucune pendance résiduelle sur ce thème).

### §4bis État courant (2026-11-29)

CLÔTURÉ — re-jeux et caches en place, aucune activité depuis la fenêtre 15. Le drift de
statut (ACTIF → CLÔTURÉ) est tracé dans le clone complet 12ᵉ génération (§3.5).
Prochaine étape exécutable : aucune (thème clôturé) — en cas de réouverture par le
propriétaire, repartir du clone complet et de la batterie 52/52 de la fenêtre 15.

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
2. À la clôture du sous-projet : ré-exécuter `clone-chat (caches-semantiques)` — le clone
   thématique grandit par ses propres sessions (§1-§3 enrichis, §0/§0bis/§4-§5 régénérés).
3. Pour une carte à jour des thèmes : `clone-chat --theme` ; pour tout exporter : `clone-chat (ALL)`.
4. Le clone complet de clôture demeure canonique et absorbe ce sous-projet.

**Validation** : 8 checks standards + check 9 (cohérence thématique) = 9/9 PASS.
