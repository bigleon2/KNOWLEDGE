# Rapport Task 32 — Pendences restantes + différés consignés + erreurs non bloquantes

- **Directive** : trace 1a2266133142ee65 (27ᵉ fenêtre) — « gen-plan : exécutes les pendences restantes et corriges les différés consignés et les erreurs non bloquantes restantes. »
- **Session** : web-220878ed — suite 188. Ancrage : HEAD = origin/main = cf055039, parité 0/0, arbre propre.

## Verdict synthétique

| Volet | Verdict |
|-------|---------|
| Différés réels (PM corpus R2 + @historique) | **RÉSORBÉS** — cascade KO-L004 complète, couverture PM intégrale |
| Erreurs non bloquantes (scanner faux positifs, ULTRA/README périmés) | **CORRIGÉES** — 0_DIFFERE_CORRECTABLE, ULTRA/README régénérés |
| Pendances restantes | **PROPRIÉTAIRE-SEUL** (n°1 révocation PATs, n°4 lien de partage, n°5 GIF) — consignées, non exécutables par l'agent |
| Certification bootstrap §3.2-c | **VERDICT GLOBAL INSTALLE** — 6/6 ALL PASS (2ᵉ passage) |

## 1. Inventaire initial (ancrage disque KO-L003)

Re-scan `task101-scan-differes.py` (état frais) : 151 marqueurs, 7 OPEN — analyse un à un : 5 = littéraux TODO/XXX dans des **arbitres qui les détectent** (verifier-task18/19, verifier_cw_task10 ×3), 2 = mentions « régularisée » dans le rapport CW task30 **clos**. Croisement avec observations B6 Task 30 et worklog : différés réels = PM corpus clone-chat (R2) + @historique par-skill ; pendances exécutables = aucune (n°1/n°4/n°5 propriétaire-seul).

## 2. G1 — Cascade PM clone-chat v2.0.2 → v2.3.2 (différé R2 majeur)

- **Delta mécanique** (`scripts/task32-build-delta-pm.py`) : bloc §1.12-§1.14 (9 494 car.) et description frontmatter extraits **byte-stable** du SKILL.md v2.3.2 ; 9 substitutions verrouillées, ancres vérifiées count-exact, abandon sans écriture en cas d'écart — zéro invention (R4).
- **Génération** : `generer-pm-skill.py --generate clone-chat --delta` → PM v2.3.2 (906 lignes, version prompt 1.3.0), **couverture COMPLÈTE** (toutes sections SKILL.md représentées) ; recalibrage croisé : SHARED v1.7.47→v1.7.48 (§6.1), PM-INSTALL v1.10.8→v1.10.9 (§2ter/§A.3/§0).
- **Corrections de même classe au passage** : ULTRA régénéré (portait v3.43.0/v2.11.0/v1.7.40 périmés → courants), README corpus arborescence.
- **Archivage R4** : PM v2.0.2 → `@historique/prompts-maitres/clone-chat/` (git mv byte-identité, SHA-256 3be1ce9f95f83bdf9caca20115403a21548834ae14f9912090f22cfb29235d77 scellé au README @historique).
- **@historique par-skill** : table 6→**11 versions** (v2.1.0 2026-11-28 / v2.2.0 2026-11-28 / v2.3.0 2026-11-28 / v2.3.1 2026-11-29 / v2.3.2 2026-11-29 — dates et commits extraits de git : 99318bba, 334c059a, bb043381, abc6b808, 32478ebe) ; note de traçage des versions sans PM archivé ; colonnes « Version vivante (corpus) » périmées des 3 autres familles corrigées (v3.49.0 / v2.12.2 / v1.8.2).

## 3. G2 — Scanner task101 : extinction des faux positifs

| Règle ajoutée | Effet |
|---------------|-------|
| `RESORBE_RX += régularisé` | 2 mentions de findings CW clos → RESORBE |
| `QUOTED_MARKER_RX` (zone CODE) | 5 littéraux TODO/XXX dans listes/regex d'arbitres → METHODE_ARBITRE |
| Règle « plan courant » (titre / citation Directive / groupes G* / lignes de table AVEC action) | 6 auto-références du plan task32 → DOC_METHODE ; **garde** : ligne de table SANS action (« EN ATTENTE ») reste OPEN |

Selftest 36→**42 PASS** ; re-scan **×2 idempotent** : verdict **0_DIFFERE_CORRECTABLE** (159 marqueurs, 0 OPEN, 0 faux positif).

## 4. G3 — Propagation + arbitres (protocole de sécurité n°3 appliqué)

1. Commit 44b95f7c **avant** bootstrap (leçon C6).
2. Bootstrap 1ᵉʳ passage : certification 4/6 → diagnostic (archive périmée 5 corpus + §0 dépôt v1.7.47) → correctifs : sweep `--root` dépôt (123 SKILL.md §0 v1.7.48, idempotent ×2) + `task32-reseal-archive.py` (7 substitutions : 5 corpus + 2 piliers gen-plan/correct-work, retrait v2.0.2, round-trip OK, parité hôte/dépôt SHA, ×2 idempotent).
3. Arbitres : cohérence interactions **61/61 PASS STRICT** · intégrité **120/120** (manifeste régénéré) · verify-correct-work **16/16** · scan jetons **PASS** (3 660 fichiers, 0 jeton réel) · batterie task27 **77/77 ×2** (T4 70/70 COUVERTURE INTÉGRALE maintenu).
4. Bootstrap 2ᵉ passage : **VERDICT GLOBAL INSTALLE** — certification 6/6 ALL PASS (174+174+16+120+61+6), sweep 0, dry-run 0 divergence, 1,54 s.

## 5. Pendances et différés non exécutables (consignés)

- **n°1** révocation/rotation PATs — **PROPRIÉTAIRE** (action sur le compte GitHub du propriétaire).
- **n°4** lien de partage — **PROPRIÉTAIRE** (génération d'un lien de partage public).
- **n°5** GIF à partir de la description de mouvement — **PROPRIÉTAIRE** (exclue explicitement par directive Task 16).
- **ASR/LLM/TTS/VLM « REPORTÉS »** (garde É1-INSTALL) : §0 vérifiés **à jour** (v1.7.48 après sweep) — report structurel honnête (skills plateforme non-KB), rien à corriger.

## 6. Preuves mécaniques

`generer-pm-skill.py --check` COHERENT ×4 familles · `scripts/generer-pm-report.json` · `scripts/task101-differes-report.json` (0_DIFFERE_CORRECTABLE) · `scripts/interactions-report.json` (61/61) · `scripts/ecosysteme-integrity.json` (120/120) · `scripts/task27-tests-report.json` (77/77 ×2) · commits 44b95f7c + propagation (cf. dépôt) — session web-220878ed.
