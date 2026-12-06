# INDEX DES CLONES THÉMATIQUES — Task 121 (clone-chat ALL, v2.3.1/v2.3.2)

> **Clone complet canonique** : `mon-ecosysteme-task121-clone-2026-12-06.md` (clone n°4 — 11 sessions)
> **Date** : 2026-12-06 · **Génération** : Task 121 G5 (trace 1a24a88856c78885)
> **Règle** : chaque clone thématique est mono-source (§0 garde) — toute demande hors périmètre → clone complet.

## Clones thématiques

| # | Thème | Fichier | Sessions couvertes |
|---|-------|---------|--------------------|
| 1 | bootstrap-certification | mon-ecosysteme-task121-clone-theme-bootstrap-certification-2026-12-06.md | 1 |
| 2 | flowith-install (pendance propriétaire) | mon-ecosysteme-task121-clone-theme-flowith-install-2026-12-06.md | 2 |
| 3 | optimisation-gen-plan | mon-ecosysteme-task121-clone-theme-optimisation-gen-plan-2026-12-06.md | 3 |
| 4 | application-p2-p8-reapplication | mon-ecosysteme-task121-clone-theme-application-p2-p8-reapplication-2026-12-06.md | 4, 6, 7 |
| 5 | tests-economie-tokens | mon-ecosysteme-task121-clone-theme-tests-economie-tokens-2026-12-06.md | 5, 8, 9 |
| 6 | publication-push | mon-ecosysteme-task121-clone-theme-publication-push-2026-12-06.md | 10, 11 |

## Faits transverses (attribués à l'index — carte globale de la discussion)

- **Chaîne de versions** : gen-plan v3.49.0 (bootstrap) → v3.50.0 (P2-P8, session 4) → réapplication post-S3 (session 7) → **+ correctif garde --quiet isolé (session 11, commit 14a63864)** — aucune version inventée (0 v3.51, TA).
- **Économie #token (mesurée, SHA-ancrée)** : SKILL.md −34,6 % (11 710 → 7 653 tokens) ; PM-INSTALL −39,4 % (16 838 → 10 202) ; fast-path −96,6 % (569 vs 16 838) ; garde --quiet 5-6 tokens (P3) ; reprise 199-261 ≤ 800 (P5) ; ratio vs réinstallation ×192 ; verdict d'optimisation résiduelle : NON-OPTIMISABLE SANS DÉGRADATION (candidats O1-O8).
- **Redondances d'exécution gen-plan (task121, 19/19 ×2)** : garde idempotente en session (0 réparation répétée), `--reinstall` no-op, `--marqueur` sans lecture lourde, 0 bump, propagate idempotent au 2e passage, zéro lecture SHARED/PM corpus/PM-INSTALL en voie normale.
- **Publication** : consignation plugin 6b623368 (suite 200) → commit publication 72bfdd22 (439 chemins) → **push effectif 6b623368..14a63864 (clé transitoire) — parité HEAD=origin/main confirmée** ; KO-L009 fermé.
- **Pendances ouvertes** : Flowith login (ré-émission 1/1 restante, présence propriétaire navigateur 2,5 min — commande de relance au journal-fails) ; pérennité S3 (le miroir publié est désormais la source durable).
- **Défauts corrigés en chaîne (§1.18)** : 7 FAILs P2-P8 (session 4) ; AMNÉSIE/rc S3 (session 6) ; ABANDONs B1 ancres (session 7) ; §0 stale récidivant ×2 (task118/120 — cause racine close par publication) ; stdout bytes (task119) ; `--quiet` isolé + 5 calibrages harnais (task121).
- **Mécanisme auto-clonage** : le prochain clone (n°5) supersede le n°4 en enrichissant §1-§3 ; les sections §0/§4-§5 sont régénérées à l'identique.
