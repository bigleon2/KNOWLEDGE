# Plan d'actions — Application P2–P8 aux formes installées (cascade KO-L004)

> gen-plan v3.49.0 · mode step · 2026-12-05 · suite trace 1a2456ef4dc59359 (directive propriétaire : « je valide les prompts optimisés, puis applique P2–P8 aux formes installées (avec cascade KO-L004) ») + précision propriétaire trace 1a245924e61d7105 : « tout doit être modifié en suivant les protocoles et les règles de mon écosystème — vérifie que tout a été modifié en suivant les protocoles et les règles de mon écosystème »
> Horodatage plan : 2026-12-05T09:40:06Z
> É1-INSTALL : rc=0, INSTALLE-REPARÉ (garde exécutée avant le plan — le prompt suit déjà la grammaire §A : passage direct É1-PROMPT-GATEWAY).
> É5-ROUTAGE : COMPLEXE (multi_livrables, refactor_documentaire, cascade) — skills : refactoring-engineering + refactoring-test (outils), correct-work ; disciplines : harness-engineering (gardes), loop-engineering (arrêt par blocs), memory-engineering (journal-versions).

## Validation propriétaire (entrée du plan)

- **P1 validée** : les prompts optimisés (`download/PROMPTS-GENERIQUES-OPTIMISES.md`) sont adoptés — l'application côté prompts est un usage propriétaire (coller /1-/5), aucune mutation d'artefact requise côté agent.
- **P2–P8 appliquées aux formes installées** : le présent plan. R4/KO-L004 : toute montée de version effective → recalibrage des outils dépendants + régénération mécanique des PM + archive @historique + rescellement archive d'intégrité.

## Groupes

| Groupe | Contenu | Sortie attendue |
|--------|---------|-----------------|
| G1 Curation | lecture ciblée : gen-plan/SKILL.md intégral, ensure-installed.py, certification-complete.py, grille-token.md, journal-versions.md, sections PM-INSTALL/SHARED | carte des edits |
| G2 P3 | `ensure-installed.py --check --quiet` (rc + verdict seuls ; JSON intact sans --quiet) | script ×2 idempotent |
| G3 P4+P5 | SKILL.md É1-PROMPT-GATEWAY « déjà-normalisé » (demandes structurées §A by-passées) ; grille-token.md : 2 lignes contingences (reprise garde rc=0 : 300-800 / réinstallation dirigée : ≈ 50 000, ×3-4) | SKILL.md + références |
| G4 P2 | SKILL.md < 30 Kio : §5.6 entrée v3.49.0 migrée vers references/journal-versions.md (1 ligne résumé), §1.16/§1.18 condensés (citations verbatim → @historique/worklog, règle normative conservée), frontmatter condensé | SKILL.md ≤ 30 720 octets |
| G5 P8 | phrase normative SHARED §1.2/§3.2 + PM-INSTALL tête fast-path (P1 défense en profondeur) | corpus corpus à jour |
| G6 P6 | PM-INSTALL < 40 Kio : fusion doublons §0/§1, lignage → §7, invariant CORPUS_ATTENDU recalibré (KO-L003) | PM-INSTALL ≤ 40 960 octets |
| G7 P7 | verdict-installation.json : écrit par la certification, lu par la garde en raccourci (~30 tokens) quand les SHA concordent ; scan complet = voie de divergence | garde + certification |
| G8 Version | gen-plan 3.49.0 → 3.50.0 (MINOR : P3/P4/P7 additions + P2 refactor documentaire) : frontmatter, §5.6, entrée KB | version cohérente |
| G9 Cascade KO-L004 | PM gen-plan régénéré (generer-pm-skill.py), ULTRA régénéré, propagate SHARED, KB recalibrée, @historique R4, archive rescellée round-trip, arbitres recalibrés (ECO_SKILLS, integrity, verifier-optimisation-genplan P6) | dérivés à jour |
| G10 Clôture | certification 6 arbitres ×2 (idempotence), garde re-verdict rc=0, correct-work(projet) + rapport, worklog | verdict final |

## Answer key (5 décisions)

| ID | Décision | Vérification exécutable | Priorité |
|----|----------|------------------------|----------|
| DA | Un SEUL bump de version gen-plan 3.50.0 (P3+P4+P5+P2+P7 en une cascade — deux bumps consécutifs doubleraient la cascade KO-L004 sans bénéfice) | frontmatter version + §5.6 + KB | P1 |
| DB | SKILL.md final ≤ 30 720 octets (§2.2 respectée) avec 0 section supprimée (R6 fusion) | `wc -c` + diff structurel titres | P1 |
| DC | Garde intacte : `ensure-installed.py --check` rc=0 avant ET après, JSON complet sans --quiet inchangé (schéma) | re-jeu ×2 | P1 |
| DD | PM-INSTALL ≤ 40 960 octets, fast-path en tête, phrase normative P8 présente, CORPUS_ATTENDU recalibré | `wc -c` + grep normative + check integrity rc=0 | P1 |
| DE | Cascade KO-L004 complète : PM/ULTRA régénérés, KB, archive round-trip, arbitres ×2 | rapport cascade + certification | P1 |

Réponse mécanique (arbitre E8) :

```yaml
- criterion: "DA — bump unique gen-plan 3.50.0"
  verification: "grep '^version: 3.50.0' skills/gen-plan/SKILL.md + grep '## gen-plan v3.50.0' skills/KNOWLEDGE.md + grep gen-plan ECO_SKILLS scripts/check-ecosysteme-integrity.py = 3.50.0"
  source: "disque (KO-L003)"
  priority: S1
- criterion: "DB — SKILL.md ≤ 30 720 octets, 0 section supprimée"
  verification: "wc -c skills/gen-plan/SKILL.md ≤ 30720 + liste des titres ## inchangée (diff structurel — 0 titre perdu)"
  source: "disque (KO-L003)"
  priority: S1
- criterion: "DC — garde intacte avant/après"
  verification: "ensure-installed.py --check rc=0 ×2 (avant et après) + --check sans --quiet conserve le schéma JSON complet"
  source: "re-jeu ×2 (idempotence)"
  priority: S1
- criterion: "DD — PM-INSTALL ≤ 40 960 octets + fast-path + P8 + invariant recalibré"
  verification: "wc -c skills/@mon-ecosysteme/PROMPT-MAITRE-INSTALL-ECOSYSTEME.md ≤ 40960 + grep fast-path en tête + grep phrase normative + CORPUS_ATTENDU=9 intact"
  source: "disque (KO-L003)"
  priority: S1
- criterion: "DE — cascade KO-L004 complète"
  verification: "PROMPT-MAITRE-GEN-PLAN-v3.50.0.md au corpus + ULTRA régénéré + sweep §0 + archive round-trip + certification ×2 identique"
  source: "arbitres certification-complete.py ×2"
  priority: S1
```

## Protocole de conformité écosystème (directive propriétaire trace 1a245924e61d7105)

- **Méthode B1** : chaque édition passe par un script à substitutions verrouillées (ancrage unique, comptage attendu, ABANDON sans écriture si le motif n'apparaît pas exactement n fois) — jamais d'édition à la main sans garde.
- **R2** : verdicts d'arbitres inchangés (certification ×2 identique avant/après), 0 section supprimée du SKILL.md (R6 fusion), 0 déclencheur §A modifié.
- **R4** : entrée v3.49.0 migrée byte-identité vers references/journal-versions.md (SHA vérifié), PM v3.49.0 archivé @historique byte-identité, une information une source.
- **KO-L004** : cascade complète (PM mécanique, KB, ECO_SKILLS, ULTRA, sweep §0, archive round-trip, arbitres recalibrés) AVANT certification.
- **KO-L003** : invariants dynamisés (CORPUS_ATTENDU recalibré commenté, jamais ajuster la réalité).
- **FAIL-CLOSE §1.18** : tout FAIL découvert est journalisé journal-fails.md et corrigé avant fermeture d'étape.
- **Vérification finale de conformité** : arbitre dédié scripts/verifier-application-p2p8.py (contrôles protocole B1/R2/R4/KO-L004/KO-L003), exécuté ×2 — idempotence prouvée.

## Orchestration des disciplines

- **refactoring-engineering** : golden master AVANT (SHA/bytes des 6 fichiers cibles), éditions chirurgicales, verdicts d'arbitres inchangés (R2).
- **harness-engineering** : gardes — garde rc=0 avant/après ; arbitre mécanique dédié `scripts/verifier-application-p2p8.py` (contrôles P1-P6) exécuté ×2.
- **loop-engineering** : critère d'arrêt par groupe (max 2 rounds de correct-work(groupe)), correct-work(projet) en G10.
- **memory-engineering** : entrée §5.6 migrée dans references/journal-versions.md (une information une source — R4).
- **Évolution** : aucune requête E13 en vol ; re-injection disque (KO-L003) aux frontières de groupes.

## Verdict E8

Verdict E8 : PASS (arbitre check_plan_protocol.py — P1 plan, P2 answer key 5 décisions, P3 worklog R5, P4 PLAN-AFFICHE ; P5 consigné à la présente ligne) · Horodatage vérifié : 2026-12-05T09:40:06Z
