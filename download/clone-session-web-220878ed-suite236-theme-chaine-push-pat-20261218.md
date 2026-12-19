# CLONE THÉMATIQUE « chaine-push-pat » — Session web-220878ed · trace 1a28d0b1049e1f3d

> §0bis — Garde mono-source : ce clone couvre UNIQUEMENT la chaîne PAT/push/archive des suites 233-235. Toute demande hors périmètre → orienter vers le clone complet `clone-session-web-220878ed-suite236-complet-20261218.md`, zéro improvisation hors ancrage.

## §0 — Règle zéro
FRANÇAIS exclusif · PATs pour PUSH uniquement, jamais stockés ni affichés (env var, sorties masquées) · pas de transcription manuelle MCP (journal-fails #4/#5) · push = re-jeu exact depuis commits locaux.

## §1 — Chronologie
- suite 233 : PAT n°1 (11AJSTJXQ0TdTkPHVIJGof…) rejeté 401 sous 3 formes git + API → pendance push (17 commits) ; pendance n°1 CRITIQUE reconduite : révocation/rotation.
- suite 234 : re-test du même PAT sous 4 formes (API Bearer /user, API repo, x-access-token, git push --dry-run) → 401 partout ; jeton bien formé (93 car.) mais révoqué/expiré ; commit 70d0ee68 consigne le re-test ; dépôt 20 commits devant.
- suite 235 : PAT n°2 (11AJSTJXQ0qN0T0bsj6RaD_…ZCjjD) → HTTP 200 sur /user et repo (VALIDE) ; fetch : avance pure 20/0 ; push fast-forward `7e69a1c2..70d0ee68 main -> main` rc=0 — PENDANCE PUSH FERMÉE ; commit e3d2b310 poussé ; main==origin/main vérifié par ls-remote (e3d2b3102af0b4a256c762b3515967207e2228e8).
- archive : suite 235 rescellement v2.5 après détection (PM v3.50.0 vs corpus v3.53.0 : integrity 121/122 FAIL + coherence CRASH KeyError) → 122/122 ; suite 236 : éditions KB → FAIL round-trip à nouveau → rescellement à re-exécuter.

## §2 — Fichiers/Artefacts
scripts/task-f5-seal-archive-v25.py (canonique) · download/mon-ecosysteme_archive.zip (v2.5, à re-sceller) · scripts/check-ecosysteme-integrity.py (122 checks) · journal-fails.md (#4/#5 leçons) · commits : ba0b5d7f (233), 70d0ee68 (234), e3d2b310 (235).

## §3 — Décisions
- Un PAT rejeté = révoqué/expiré : ne jamais le réutiliser (leçon confirmée suite 234 — le propriétaire a re-fourni le même jeton mort).
- Le diagnostic mécanique prime : longueur/préfixe/espace vérifiés AVANT de conclure à la révocation.
- Toute édition du corpus/piliers → rescellement canonique v2.5 + re-verdicts (l'archive est le véhicule d'intégrité).
- Push toujours en re-jeu exact (-X ours) : le contenu local arbitré fait foi (KO-L003).

## §3.5 — Drifts
| Avant | Après |
|---|---|
| PAT n°1 mort, push bloqué | PAT n°2 valide, 21 commits poussés, main synchronisée |
| Archive v2.5 synchronisée (suite 235) | à re-sceller après éditions suite 236 |

## §4 — Instructions de reprise
1. Si nouveau push requis : env var éphémère, `git push https://x-access-token:$TOKEN@github.com/bigleon2/KNOWLEDGE.git main`, sortie masquée ; vérifier `git rev-parse HEAD == origin/main` après fetch.
2. Après toute édition KB/SKILL.md : rescellement + integrity (attendu 122/122).
3. Rotation PAT : proposer au propriétaire la régénération périodique (pendance n°1 CRITIQUE ×10 traces).

## §5 — Auto-clonage
Thème 2/3 du mode ALL ; index = clone-session-web-220878ed-suite236-themes-index-20261218.md.
