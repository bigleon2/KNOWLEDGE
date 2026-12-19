# CLONE THÉMATIQUE « gen-plan-optimisation » — Session web-220878ed · trace 1a28d278f6ab62d9 · session web-220878ed-c362-40f9-b12a-5aa08335c14d · chat 11059801-f545-4b90-993f-ee8388b25b2b

> §0bis — Garde mono-source : ce clone couvre UNIQUEMENT l'optimisation de gen-plan et de ses PMs (suites 231-233 + volet PMs de la suite 236). Le volet WARN/différés de la suite 236 est dans le clone hérité gen-plan-suite236 (20261218) ; gen-link est hors périmètre. Toute demande hors périmètre → orienter vers le clone complet `clone-session-web-220878ed-suite238-complet-20261219.md`, zéro improvisation hors ancrage.

## §0 — Règle zéro
FRANÇAIS exclusif · « mon skill X » = skills/gen-plan/SKILL.md installé · semver strict · éditions chirurgicales count==1 · idempotence ×2 · budget P2 du SKILL.md < 30 720 octets.

## §1 — Chronologie (delta depuis les clones hérités 20261213/20261218)
- suite 231 (1a2858844aba21c1) : correctif « gen-plan (step) ne génère ou n'affiche pas son plan d'actions » — causes racines RC1 (déclencheur step présuppose un plan existant) + RC2 (gen-plan absent de la liste des skills invocables) → **v3.51.0 « garde d'entrée du mode step »** (§A + §5.5/§5.6, protocoles-detailles.md Extension, regles-or.md clause, trigger_evals 16 cas, budget 30 695 o) ; cascade KO-L004 : PM v3.51.0 (delta verrouillé scripts/delta-genplan-v3510.json), SHARED v1.7.51, PM-INSTALL v1.10.12, v3.50.0 archivée R4, pins recalibrés (RATTRAPAGE gen-link 1.0.0→2.1.0).
- suite 232 (1a2899f709bbce45) : première exécution réelle hôte de la garde d'entrée (plan généré ET affiché, PLAN-AFFICHE, garde-plans PASS) ; **v3.52.0 optimisation performances** : déduplication description frontmatter ×3 → ×1 (SKILL.md 30 695 → 29 209 o, −5,8 % ; marge P2 25 → 1 511 o) ; VERIFY 23/23 ; arbitre check_plan_protocol.py selftest 7/7 ×2.
- suite 233 (1a289bc1c0924be5) : tests $FACON2 fonctionnels+perf → **v3.53.0 (100 %)** : étape 0 SEEDS-FIRST + préflight non destructif (FL-1/FL-2), cascade KO-L004 complète (PM v3.53.0, SHARED v1.7.52, PM-INSTALL v1.10.13, pins, 9 lignes vives, historiques) ; perfs mesurées : garde 43 ms, routage 49 ms, bootstrap 1,6-1,8 s, SKILL.md 30 036 o (marge P2 684).
- suite 236 (1a28d0683553b4d5, volet PMs) : régénération demandée → **NO-OP ×2 par design** (déterminisme delta-semver : SKILL.md v == PM v sur 4 PMs) ; --refresh-ctx NO-OP ×2 ; --check 4/4 COHERENT ×2 — aucune version inventée sans changement réel (R2) ; leçon : la preuve de fraîcheur d'un corpus régénéré est le no-op prouvé + --check, pas un bump de version.
- suite 238 (1a28d278f6ab62d9) : gen-plan v3.53.0 inchangé (0 édition ce tour) — le clonage ne modifie jamais les skills.

## §2 — Fichiers/Artefacts
skills/gen-plan/SKILL.md (v3.51.0 → v3.52.0 → v3.53.0) · references/protocoles-detailles.md · references/regles-or.md · references/journal-versions.md (migrations R4 byte-identité) · scripts/suite232-correction.py · scripts/delta-genplan-v3510.json · scripts/check_plan_protocol.py (selftest 7/7) · scripts/garde-plan-genplan.py (GARDE-PLANS) · trigger_evals.json gen-plan (16 cas) · download/plan-suite231-…garde-entree-step-genplan.md · download/plan-suite232-…tests-fonctionnels.md · download/plan-suite236-…pms-correctwork-warns.md · PMs corpus (SHARED v1.7.52, PM-INSTALL v1.10.13, 4/4 COHERENT).

## §3 — Décisions
- Garde d'entrée du mode step (v3.51.0) : E1-E8 + génération + affichage du plan deviennent OBLIGATOIRES quand les instructions arrivent sans plan courant — marqueur PLAN-AFFICHE consigné dans l'entrée worklog AVANT l'ouverture du premier groupe.
- Les performances se surveillent par la marge P2 (v3.52.0 : 1 511 o après déduplication ; v3.53.0 : 684 o).
- Régénération PM = no-op par design quand SKILL.md v == PM v (leçon suite 236) ; semver ne bouge que sur changement réel de contrat.
- Correctif structurel = éditer DANS le dépôt (seeds-first), jamais dans l'hôte seul (leçon FL-1).

## §3.5 — Drifts
| Avant | Après |
|---|---|
| mode step silencieux sans plan courant | garde d'entrée v3.51.0 + preuve réelle suite 232 |
| description dupliquée ×3, marge P2 25 o | v3.52.0 dédupliquée, marge 1 511 o |
| v3.52.0 (99 %) sans seeds-first | v3.53.0 (100 %) SEEDS-FIRST + préflight sûr |
| « régénère mes PMs » ⇒ attente d'un bump | no-op ×2 prouvé + --check 4/4 (déterminisme) |

## §4 — Instructions de reprise
1. Toute modification gen-plan : éditions count==1, 2 arbres cmp, trigger_evals valides, budget P2 vérifié, selftest arbitre 7/7 ×2, cascade PM/KB/historiques/pins complète puis rescellement archive.
2. Si « gen-plan (step) » redevient silencieux : vérifier la garde d'entrée §A et la liste des skills invocables (RC2), pas les performances.
3. Régénération PMs : `python3 scripts/generer-pm-skill.py --generate all` puis `--check` — un no-op 4/4 est un SUCCÈS (corpus frais), pas un échec.

## §5 — Auto-clonage
Thème 5/10 (hérité gen-plan-optimisation, ACTIF) ; index = clone-session-web-220878ed-suite238-themes-index-20261219.md ; hérités préservés : clone-theme-gen-plan-optimisation-20261213.md + suite236-theme-gen-plan-suite236-20261218.md + delta suite 237 (volets 231-232).
