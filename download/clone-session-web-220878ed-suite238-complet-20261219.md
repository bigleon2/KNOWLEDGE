# CLONE COMPLET — Session web-220878ed · suites 233-238 (au 2026-12-19) — 19ᵉ génération

> meta : session_id=web-220878ed-c362-40f9-b12a-5aa08335c14d · chat_id=11059801-f545-4b90-993f-ee8388b25b2b · channel=zai-web · trace de clonage=1a28d278f6ab62d9 · owner=bigleon2 · dépôt=/home/z/my-project/KNOWLEDGE-repo (remote bigleon2/KNOWLEDGE) · mode=ALL (clone complet canonique) · cache §1.13 : §1-§3 des suites 233-236 réutilisés byte-stables depuis le complet suite 236 (trace 1a28d0b1049e1f3d), delta 237-238 re-analysé — le cache n'accélère jamais la validation.

## §0 — Règle zéro (contexte perdu)

- SKILLS_ROOT=skills/ · KB=skills/KNOWLEDGE.md · langue=FRANÇAIS exclusif (règle d'or n°6).
- Référence canonique : « mon skill X » = `skills/X/SKILL.md` installé, JAMAIS le PM du corpus `@mon-ecosysteme/`.
- $FACON = « de façon cohérente, optimisée et fonctionnelle » · $FACON2 = « (cohérent, optimisé et fonctionnel) ».
- Conventions : kebab-case | semver | #token | {{VARIABLE}} | @historique/ (archive R4) · éditions chirurgicales count==1 · idempotence ×2 · arbres hôte/dépôt en parité (sandbox : arbre unique = dépôt).
- PAT : PUSH uniquement, jamais stockés ni affichés (env var éphémère, sorties masquées), pas de transcription MCP (journal-fails #4/#5), push = re-jeu exact (`-X ours`).
- Leçon suite 237 (clone-chat) : le mode (ALL) ne doit JAMAIS perdre la table héritée des thèmes — l'index réintègre systématiquement les thèmes byte-stables.

## §1 — Chronologie de la discussion

### §1.2 Table des sessions (233-236 byte-stables cache · 237-238 delta)

| # | Suite/trace | Date | Objet |
|---|---|---|---|
| 1 | suite 233 · 1a289bc1c0924be5 | 2026-12-18 | Tests $FACON2 fonctionnels+perf « gen-plan (step) »/gen-plan → v3.53.0 100 % ; re-exécution requête gen-link 99 % ; FL-1/FL-2 bootstrap corrigées ; PAT n°1 rejeté (401) |
| 2 | suite 234 · 1a289d95849f9255 | 2026-12-18 | Directive « utilise ma clé » (PAT n°1, préfixe 11AJSTJXQ0TdTkPHVIJGof) : re-test 401 sous 4 formes — jeton mort confirmé ; commit 70d0ee68 ; dépôt 20 commits devant |
| 3 | suite 235 · 1a28cff9b6b75a09 | 2026-12-18 | gen-plan (step) : NOUVELLE clé PAT valide (préfixe 11AJSTJXQ0qN0T0bsj6RaD) → PUSH RÉUSSI 7e69a1c2..70d0ee68 (20 commits) ; correct-work 16/16 ; archive périmée détectée → rescellement v2.5 → arbitres verts ; commit e3d2b310 poussé ; main==origin/main |
| 4 | suite 236 · 1a28d0683553b4d5 | 2026-12-18 | gen-plan (step) : « regénère mes PMs + correct-work + corrige tous les WARN, les différés consignés et toutes erreurs non bloquantes » — clôturé G1-G5 : PMs no-op ×2 prouvé, 3 WARNs résorbés PASS STRICT (première fois), 0 différé ouvert, correct-work 16/16 |
| 5 | suite 237 · 1a28d21629ccab5d | 2026-12-19 | Directive « je ne vois pas le thème KPS dans l'index des clones » : VERDICT — le (ALL) suite 236 n'avait PAS cloné l'intégralité (trou 221-232, héritage perdu, hérités hors dépôt) → delta suites 221-232 + index consolidé 10 thèmes + 3 clones byte-stables 20261129 commis ; push 05251c3d..699e0abb |
| 6 | suite 238 · 1a28d278f6ab62d9 | 2026-12-19 | Directive « clone-chat (ALL) » : leçon suite 237 appliquée — complet 19ᵉ (cache §1.13 : 233-236 byte-stables, delta 237-238) + 4 deltas thématiques + index 10 thèmes + jumeau YAML + vérificateur dédié |

### §1.3 Faits par session

- **suites 233-236 (byte-stables — cache complet suite 236)** : v3.53.0 100 % (étape 0 SEEDS-FIRST + préflight non destructif, cascade KO-L004, perfs garde 43 ms/bootstrap 1,6-1,8 s/SKILL.md 30 036 o) ; PAT n°1 mort 401 sous 4 formes ; PAT n°2 valide → push 20 commits + rescellement v2.5 ; suite 236 : INCIDENT FL-2 worklog (entrées 234/235 perdues au recyclage → restaurées depuis git show HEAD AVANT tout append) ; PMs no-op ×2 (déterminisme delta-semver, --check 4/4 COHERENT) ; 3 WARNs résorbés (arbitre ignore auto-références c==a ; clone-chat + livraison-garantie déclarent gen-link >= v2.1.0) → coherence 61 PASS / 0 WARN / 0 FAIL **PASS STRICT première fois** ; scanner différés RESORBE_RX étendu (selftest 54 cas) → 0_DIFFERE_CORRECTABLE ; correct-work 16/16 ; commits ba0b5d7f/70d0ee68/e3d2b310 + clones suite 236 (6 fichiers).
- **suite 237** : directive propriétaire « je ne vois pas le thème KPS dans l'index des clones » — VERDICT de couverture 3 fautes : (1) trou 221-232 (complet 236 = 233-236 ; 18ᵉ = 1-219 ; rien entre les deux) ; (2) héritage perdu (index suite 236 sans les 7 thèmes ni les 3 byte-stables — KPS invisible) ; (3) hérités hors dépôt (kps-conversion/ecosysteme-gif-photo/caches-semantiques 20261129 host-only). Complétion : delta `clone-session-web-220878ed-suite237-delta-suites221-232-20261219.md` (§0-§5, suites 221-224/226/231-232, §0bis anti-duplication) + index consolidé `…suite237-themes-index-20261219.md` (10 thèmes, carte union ≡ 1-237, convention de reprise avec leçon) ; hérités commis (SHA-256 kps-conversion 0f264abf…) ; scans jetons ciblés 0 occurrence (KO-L009) ; copies hôte byte-identiques ; arbitres fresh : correct-work 16/16, integrity 122/122, coherence PASS STRICT, 0_DIFFERE_CORRECTABLE ; push `05251c3d..699e0abb` PAT n°2 masqué, parité main==origin/main vérifiée.
- **suite 238 (tour présent)** : directive « clone-chat (ALL) » — leçon suite 237 appliquée dès l'ouverture (lecture SKILL.md v2.3.2 §1.12, héritage 10 thèmes préservé) ; cache §1.13 : suites 233-236 byte-stables (§1.2/§1.3 du complet suite 236), delta 237-238 re-analysé ; set produit : complet 19ᵉ (ce fichier) + 4 deltas thématiques (installation-ecosysteme, gen-plan-optimisation, chaine-push-pat, clone-chat-archivage) + index 10 thèmes + jumeau YAML 9 clés + vérificateur `scripts/verifier-clones-suite238.py` (S1-S8 ×2, idempotence SHA-256) ; thèmes sans delta régénérés à l'identique (écrasement à l'identique, SHA ×2) ; worklog suite 238 + commit + push attendus en clôture.

## §2 — Écosystème de skills (fichiers, scripts, artefacts)

| Fichier/Script | Version/état | Rôle |
|---|---|---|
| skills/gen-plan/SKILL.md | v3.53.0 (100 %) | Protocole plan/step, garde É1, hooks E1-E15, seeds-first |
| skills/gen-link/SKILL.md | v2.1.0 (99 %) | Favori gen-link (POST /api/v1/chats/{id}/share, kit v4) |
| skills/clone-chat/SKILL.md | v2.3.2 | Clones ALL/thématiques, garde mono-source, jumeau YAML, cache §1.13 |
| skills/correct-work/SKILL.md | v2.12.2 | Vérification/consolidation PROJET (verify-correct-work.py 16/16) |
| skills/livraison-garantie/SKILL.md | v1.1.1 (+ dep gen-link >= v2.1.0) | Livraison boucle fermée |
| scripts/generer-pm-skill.py | courant | PMs --generate/--check/--refresh-ctx (no-op déterministe) |
| scripts/bootstrap-ecosysteme.py | v1.10.8 | Chaîne consolidée 6 étapes + étape 0 SEEDS-FIRST + stash non destructif |
| scripts/task-f5-seal-archive-v25.py | canonique | Rescellement archive d'intégrité (corpus 9 + piliers 6, 15 entrées) |
| scripts/verifier-clones-suite238.py | NOUVEAU suite 238 | Vérification S1-S8 du set ALL (secret, sections, garde, check 9, idempotence, héritage) |
| scripts/task101-scan-differes.py | canonique (RESORBE_RX étendu, selftest 54) | Scanner des différés → 0_DIFFERE_CORRECTABLE |
| scripts/test-coherence-interactions.py | patché suite 236 | Arbitre bidirectionnalité KB — PASS STRICT |
| download/mon-ecosysteme_archive.zip | v2.5 scellée suite 236 (G2) | Véhicule d'intégrité |
| Clones (ALL) | complet 18ᵉ (1-219) · delta suite 237 (221-232) · complet suite 236 (233-236) · complet 19ᵉ (233-238) + 10 thèmes indexés | Lignée de couverture 1-238 |
| PMs corpus @mon-ecosysteme/ | gen-plan v3.53.0 · correct-work v2.12.2 · clone-chat v2.3.2 · refactor-guard v1.8.2 · SHARED v1.7.52 · INSTALL v1.10.13 | 4/4 COHERENT |

## §3 — Décisions clés

- **Règle PAT** : PUSH uniquement, jamais stockés ni affichés, re-jeu exact `-X ours` (PAT n°2 courant, préfixe 11AJSTJXQ0qN0T0bsj6RaD — les PATs des traces 7ᵉ/8ᵉ/9ᵉ et le n°1 sont révolus).
- **Règle archive** : toute édition du corpus/piliers → rescellement canonique v2.5 + re-verdicts (integrity 122/122 attendu).
- **Leçon suite 237 (consolidée suite 238)** : (ALL) régénère un clone PAR thème de la table héritée — thème sans delta = écrasement à l'identique (SHA ×2), jamais un index réduit aux seuls thèmes nouveaux.
- **Défaut de chemin ≠ défaut de contenu** : tout livrable propriétaire doit exister dans download/ hôte ET dépôt (copies byte-identiques).
- **Cache §1.13** : le clone antérieur canonique sert de cache sémantique (§1-§3 byte-stables pour les sessions couvertes) ; seule la delta worklog est re-analysée ; le cache n'accélère jamais la validation.
- **Différés propriétaire-seul reconduits** : n°3 Flowith (installation côté Flowith), n°5 GIF (recodage GIF) ; pendance n°1 CRITIQUE révocation/rotation PATs ×10 traces.

## §3.5 — Évolutions de contexte (Context Drift)

| # | Type | Avant | Après | Session/ligne |
|---|---|---|---|---|
| 1 | Clones | trou de couverture 221-232 + héritage KPS invisible | delta suite 237 + index consolidé 10 thèmes, KPS de retour | suite 237 |
| 2 | Dépôt | hérités 20261129 host-only | commis au dépôt (kps-conversion 0f264abf…) | suite 237 |
| 3 | Clonage | (ALL) risquait de perdre la table héritée | leçon consignée : héritage 10 thèmes obligatoire | suites 237/238 |
| 4 | État push | main==origin/main=e3d2b310 | main==origin/main=699e0abb (suite 237) → HEAD suite 238 | suites 237/238 |

## §4 — Instructions d'utilisation

Pour reprendre après la suite 238, exécuter dans l'ordre (reprise exacte) :

1. Garde É1-INSTALL + `python3 scripts/bootstrap-ecosysteme.py --quiet` (attendu INSTALLE-REPARÉ/INSTALLE rc=0, seeds-first).
2. Arbitres fresh : verify-correct-work (16/16) · task101-scan-differes (0_DIFFERE_CORRECTABLE) · check-ecosysteme-integrity (122/122 — resceller si piliers édités) · test-coherence-interactions (PASS STRICT).
3. Clonage : suivre l'index `clone-session-web-220878ed-suite238-themes-index-20261219.md` (10 thèmes) — reprise d'un sous-projet = clone thématique ; reprise globale = présent complet 19ᵉ + delta suite 237 (221-232) + complet 18ᵉ (1-219) selon la carte de couverture.
4. Push : PAT n°2 en env var éphémère, sortie masquée, re-jeu exact, puis `git rev-parse HEAD == origin/main`.
5. Différés propriétaire-seul à LISTER honnêtement : n°3 Flowith, n°5 GIF ; pendance n°1 révocation/rotation PATs.

## §5 — Auto-clonage

- Mode ALL exécuté ce tour (trace 1a28d278f6ab62d9) : 1 complet 19ᵉ + 4 deltas thématiques + 1 index 10 thèmes + 1 jumeau YAML + vérificateur S1-S8 ×2 ; héritage byte-stable vérifié SHA ×2 (kps-conversion, ecosysteme-gif-photo, caches-semantiques, gen-plan-suite236, gen-link-optimisation, git-pendances 20261213).
- Garde mono-source v2.3.2 : toute demande hors périmètre d'un thème → orienter vers le présent clone complet (cf. §0bis du thème), zéro improvisation hors ancrage.
- Prochain clonage : répéter avec les nouvelles traces ; l'index (ALL) doit TOUJOURS réintégrer la table héritée (leçon suite 237).
