# CLONE THÉMATIQUE « chaine-push-pat » — Session web-220878ed · trace 1a28d278f6ab62d9 · session web-220878ed-c362-40f9-b12a-5aa08335c14d · chat 11059801-f545-4b90-993f-ee8388b25b2b

> §0bis — Garde mono-source : ce clone couvre UNIQUEMENT la chaîne PAT/push/archive (suites 233-236 héritées du clone 20261218 + delta suite 237). Toute demande hors périmètre → orienter vers le clone complet `clone-session-web-220878ed-suite238-complet-20261219.md`, zéro improvisation hors ancrage.

## §0 — Règle zéro
FRANÇAIS exclusif · PATs pour PUSH uniquement, jamais stockés ni affichés (env var éphémère, sorties masquées `sed s/$TOKEN/***MASQUE***/`) · pas de transcription manuelle MCP (journal-fails #4/#5) · push = re-jeu exact depuis commits locaux (`-X ours`, contenu local autoritatif).

## §1 — Chronologie (delta suite 237 ; 233-236 = hérité byte-stable)
- suites 233-235 (héritées) : PAT n°1 mort 401 sous 4 formes ; PAT n°2 (préfixe 11AJSTJXQ0qN0T0bsj6RaD_…ZCjjD) validé 200 /user + repo → push fast-forward `7e69a1c2..70d0ee68` rc=0 (PENDANCE PUSH FERMÉE) + commit e3d2b310 ; rescellement archive v2.5 (suite 235) puis re-scellement suite 236 après éditions piliers.
- suite 236 (héritée, clôture) : commits atomiques G1-G5 poussés (correctifs arbitres + déclarations KB/YAML + rescellement 15 entrées + clones suite 236 + scanner + restauration worklog) → HEAD 05251c3d.
- **suite 237 (1a28d21629ccab5d, delta)** : commit `699e0abb` (delta clones 221-232 + index consolidé 10 thèmes + 3 hérités byte-stables commis + worklog) → push one-shot PAT n°2, sorties masquées, `05251c3d..699e0abb main -> main` rc=0 ; parité vérifiée post-push (HEAD == origin/main == 699e0abb) ; scans jetons ciblés sur les 4 fichiers produits : 0 occurrence de jeton PAT (KO-L009) ; arbitres fresh post-commit : correct-work 16/16, integrity 122/122, coherence PASS STRICT, 0_DIFFERE_CORRECTABLE.
- pendance n°1 CRITIQUE reconduite : révocation/rotation immédiate des PATs ×10 traces (1a265f58ddeed79d … 1a28d21629ccab5d) — le PAT n°2 a de nouveau servi (pushes suites 235/236/237).

## §2 — Fichiers/Artefacts
scripts/task-f5-seal-archive-v25.py (canonique) · download/mon-ecosysteme_archive.zip (v2.5, 15 entrées) · scripts/check-ecosysteme-integrity.py (122 checks) · journal-fails.md (#4/#5) · commits : 70d0ee68 (234), e3d2b310 (235), 05251c3d (236), 699e0abb (237).

## §3 — Décisions
- PAT révoqué = jamais réutilisé ; le diagnostic mécanique (longueur/préfixe/401 ×N formes) prime avant toute conclusion.
- Tout push est suivi d'une double vérification : `git rev-parse HEAD == origin/main` après fetch + scan jetons rc=0 sur les fichiers poussés.
- Les clones et livrables produits sont committés AUSSI côté dépôt (pas de host-only — leçon suite 223 appliquée aux clones suite 237).

## §3.5 — Drifts
| Avant | Après |
|---|---|
| archive périmée détectée suite 235 | v2.5 scellée et maintenue (suites 235/236) |
| HEAD 05251c3d (236) | HEAD 699e0abb (237) — parité 0/0 |
| hérités 20261129 host-only | commis au dépôt (suite 237) |

## §4 — Instructions de reprise
1. Nouveau push : env var éphémère, `git push https://x-access-token:$TOKEN@github.com/bigleon2/KNOWLEDGE.git main`, sortie masquée ; vérifier HEAD == origin/main après fetch.
2. Après toute édition piliers/corpus : rescellement v2.5 + re-verdicts (integrity 122/122 attendu).
3. Rotation PAT : proposer au propriétaire la régénération périodique (pendance n°1 CRITIQUE ×10 traces — à reconduire tant que non faite).

## §5 — Auto-clonage
Thème 9/10 (chaine-push-pat, ACTIF) ; index = clone-session-web-220878ed-suite238-themes-index-20261219.md ; hérité courant = clone-session-web-220878ed-suite236-theme-chaine-push-pat-20261218.md (préservé) ; git-pendances (thème 6) reste le thème parent hérité sans delta propre ce tour.
