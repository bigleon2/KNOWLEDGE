# Plan d'actions — Optimisation gen-plan & prompts génériques de session

> gen-plan v3.49.0 · mode step · 2026-12-05 · trace 1a2456ef4dc59359
> É1-INSTALL : rc=0, INSTALLE-REPARÉ (0 réinstallation — É1-INSTALL consigné, fermeture minimale).
> É1-PROMPT-GATEWAY : demande déjà structurée (syntaxe §A gen-plan) — passage direct journalisé.
> É5-ROUTAGE : COMPLEXE 3/5 (multi_livrables, multi_domaines, integration_externe) — skills mobilisés : prompt-engineering (méthode), correct-work, clone-chat ; disciplines : context-engineering (budget d'attention), harness-engineering (gardes anti-dérive), loop-engineering (critères d'arrêt).
> Estimation #token : ≈ 14 000 (analyse 4 000 / livrables 6 000 / correct-work 2 500 / clone 1 500). Contingence profil frais local non applicable (profil certifié ce jour).

## Groupes

| Groupe | Tâches | #token |
|--------|--------|--------|
| G1 Constat chiffré | T1.1 mesurer les coûts réels (SKILL.md, PM-INSTALL, PM GEN-PLAN, grille row 12) · T1.2 identifier les 5 causes racines | 2 000 |
| G2 Propositions skill gen-plan | T2.1 P1-P8 conformes R2/R4 (propositions, non appliquées — publication = propriétaire) | 2 000 |
| G3 Prompts génériques corrigés | T3.1 réécrire /1-/5 (brut→raw, garde au lieu d'installation, aplatissement) · T3.2 correct-work(projet) sur les livrables | 6 500 |
| G4 Clôture | T4.1 clone-chat · T4.2 worklog + ré-émission login Flowith (T2.1.1 plan flowith, 2/2) | 1 500 |

## Answer key (4 décisions)

| ID | Décision | Vérification exécutable | Priorité | Statut |
|----|----------|------------------------|----------|--------|
| D1 | Coût réel de la réinstallation chiffré depuis le disque (tailles + grille-token row 12) | `wc -c` sur les 3 fichiers + lecture grille-token.md | P1 | verified |
| D2 | 8 propositions gen-plan, zéro modification des formes installées (R2 — publication propriétaire) | `git status --porcelain` = 0 mutation skills/ | P1 | verified |
| D3 | 5 prompts génériques optimisés livrés, prêts à coller | fichier PROMPTS-GENERIQUES-OPTIMISES.md, 5 sections /1-/5 | P1 | verified |
| D4 | correct-work(projet) : verdict par bloc consigné | rapport-correct-work-projet.md, verdict global | P1 | verified |

## Orchestration des disciplines

- **context-engineering** : curation du contexte — lecture ciblée (blocs) de gen-plan/SKILL.md, PM-INSTALL §2/§2bis, grille-token ; aucun fichier intégral inutile.
- **harness-engineering** : gardes — É1-INSTALL rc=0 avant exécution ; vérification mécanique des livrables (placeholders, structure, idempotence du message d'accompagnement).
- **loop-engineering** : critère d'arrêt — 4 groupes, correct-work(groupe) après chaque groupe (max 2 rounds), correct-work(projet) en fin de chaîne.
- **Évolution** : aucune requête E13 en vol ; re-injection des résultats vérifiés aux frontières de groupes (scan disque KO-L003).
