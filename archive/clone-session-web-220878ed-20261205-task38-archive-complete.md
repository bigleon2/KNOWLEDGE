# CLONE DE DISCUSSION — TASK 38 : EXÉCUTION DU SKILL CLONE-CHAT — SESSION WEB-220878ED (14ᵉ GÉNÉRATION)

> **Date du clone** : 2026-12-05
> **Source** : Discussion entre le propriétaire (Leon, bigleon2) et l'assistant (Z.ai, GLM)
> **Sessions couvertes** : session web-220878ed — suites 169-197 (Tasks 12→38), héritage du clone 13ᵉ génération (Task 36, coupe suite 192), lignée de 13 clones complets antérieurs (2026-11-23 → 2026-11-30)
> **Version clone-chat** : 2.3.2 (modes thématiques + cache d'analyse §1.13 + jumeau YAML + faits transverses v2.3.1 + garde mono-source v2.3.2)
> **Trace directive courante** : 1a242729c1d7e005
> **État git à la coupe** : dépôt `github.com/bigleon2/KNOWLEDGE` HEAD = origin/main = ba6840a0 (Task 37quater, suite 196), arbre propre 0 porcelain — avant le commit de consignation de la présente suite 197

---

## §0 — RÈGLE ZÉRO — CONTEXTE PERDU

Les fichiers des sessions précédentes n'existent pas dans cette nouvelle session.
Tu dois **reconstruire** l'intégralité du contexte à partir de ce document.
Ne jamais utiliser le verbe « conserver » — tout est à recréer.

Contexte matériel cible :
- Sandbox Linux `/home/z/my-project/` (working root) ; écosystème installé à `skills/` (85 entrées racine, 80 SKILL.md) ; dépôt GitHub `github.com/bigleon2/KNOWLEDGE` cloné à `/home/z/my-project/KNOWLEDGE-repo/` (branche main).
- Session : `web-220878ed-c362-40f9-b12a-5aa08335c14d`, chat : `11059801-f545-4b90-993f-ee8388b25b2b`, canal : `zai-web`. Fuseau propriétaire : Europe/Paris.
- Langue des échanges avec le propriétaire : FRANÇAIS exclusif (règle d'or n°6) — dès le premier mot, jamais de dérive même si le message ou les métadonnées sont dans une autre langue.
- Le jeton GitHub du propriétaire sert aux pushs (URL directe avec jeton embarqué, SORTIE TOUJOURS MASQUÉE par filtre `github_pat_[A-Za-z0-9_]*` → `[MASQUE]`) ; mention tronquée scellée : `github_pat_…` ; sa révocation reste la pendance n°1 CRITIQUE propriétaire-seul (voir §4).
- Cron `553419` actif (3×/jour 09:52/14:52/19:52 Europe/Paris, lié au chat courant) ; traces de continuation `-cron-agent-loop-<horodatage>`.
- **NOTE D'EXPLOITATION (Tasks 34-37quater)** : le sandbox subit une DÉRIVE HÔTE RÉCURRENTE à CHAQUE activation — `skills/correct-work` disparaît, des skills retombent en version périmée (9 occurrences confirmées, Tasks 34→38). PROTOCOLE OBLIGATOIRE à chaque activation : exécuter `python scripts/bootstrap-ecosysteme.py` (INSTALLE-RÉPARÉ rc=0 en ~1,5-3 s : preflight → dry-run → installation → sweep §0 → certification 6/6) AVANT toute action, puis arbitres IMMÉDIATEMENT avant tout commit (leçon suite 192 INCIDENT).
- Le propriétaire pousse parfois DIRECTEMENT sur origin (ex : Task 37, commit 28c0c887) — un `git fetch origin` systématique en tête de tour est obligatoire pour détecter les pushs concurrents ; réconciliation par fast-forward si l'arbre local est propre.
- Règles d'or actives : R2 anti-rétrogradation, R4 « une information une source », KO-L003 ancrage disque avant toute action, KO-L004 recalibrage croisé hôte/dépôt, KO-L009 ÉTEINTE, worklog append-only ×2 (dépôt puis `cp` vers hôte), arbitres avant tout commit/push.
- Arbitres mécaniques : `skills/correct-work/scripts/verify-correct-work.py` (16/16 PASS attendu), `scripts/task15-scan-jetons.py` (rc=0, ~3 674 fichiers, 22 faux positifs structurels), batterie task27 `task27-tests-clone-chat` (77/77 ×2 attendu), `check-ecosysteme-integrity.py` (120/120), bootstrap certification (6/6).

---

## §1 — CHRONOLOGIE DE LA DISCUSSION

### §1.0 — Héritage (fenêtres 1→17 + Tasks 11-36, du clone 13ᵉ — compressé)

| # | Date | Fenêtre/Task | Livrables principaux |
|---|------|--------------|----------------------|
| 1-10 | 2026-11-23→27 | F1-F10 (KPS, GIF, conversion) | Skills iphone17/18/19, gif-animator(+pro) |
| 11 | 2026-11-28 | Task 11 (10ᵉ fenêtre) | plan-task11-partage-push-cw-clone.md, clone 6ᵉ |
| 12 | 2026-11-28 | Task 12 (suite ~168) | Optimisation gen-plan (rapport-cw-task12-projet.md, clone 7ᵉ) |
| 13 | 2026-11-28 | Task 13 (suite 169) | 22/22 PASS, différés D010, clone 8ᵉ, journal-fails 6/6 |
| 14 | 2026-11-28 | Task 14 (suite 170) | PUSH final 711c39c7 (fusion -s ours), KO-L009 fermée |
| 15 | 2026-11-28 | Task 15 (11ᵉ fenêtre, suite 171) | Installation écosystème 58 SHA, scan jetons |
| 16 | 2026-11-28 | Task 16 (12ᵉ fenêtre, suite 172) | PUSH c0ee1213 parité 0/0, cron 553419 (recréé) |
| 17 | 2026-11-28 | Task 17 (13ᵉ fenêtre, suite 173) | Constat de clôture mécanique, résiduels propriétaire-seul |
| 18 | 2026-11-28 | Task 18 (14ᵉ fenêtre, suite 174) | clone-chat v2.1.0 modes thématiques `--theme` |
| 19 | 2026-11-28 | Task 19 (15ᵉ fenêtre, suite 175) | 4 failles certification corrigées, clones thématiques |
| 20 | 2026-11-28 | Task 20 (suite 176) | Tests + exécution `clone-chat (ALL)` : batterie 30/30 ×2 |
| 21 | 2026-11-28 | Task 21 (suite 177) | clone-chat v2.3.0 jumeau YAML (`--yaml`/`--yalm`, R-1..R-6) |
| 22 | 2026-11-28 | Task 22 (suite 178) | Constat de clôture mécanique : toutes directives CLOS |
| 23 | 2026-11-28 | Task 23 | correct-work (projet) post-suite 178 : 6 blocs B1-B6 |
| 24 | 2026-11-29 | Task 24 (suite 179) | Continuation cron : parité, consignation |
| 25 | 2026-11-29 | Task 25 (suite 180) | PM INSTALL épinglé 673382bc — partie 1 |
| 26 | 2026-11-29 | Task 26 (suite 181) | « continue » — passage direct |
| 27 | 2026-11-29 | Task 27 (suite 182) | Tests fonctionnels clone-chat : batterie 66/70→(T4 écarts), clone 12ᵉ (coupe suite 181) |
| 28-36 | 2026-11-29→30 | Tasks 28-36 (suites 183-192) | Cf. clone 13ᵉ §1.2/§1.3 (héritage byte-stable : v2.3.1 T4, v2.3.2 garde, parapluie Task 32, PERSONA v2.4.0, crons 190-191, clone 13ᵉ + verdict comparaison) |

### §1.2 — Table des sessions du delta (Tasks 28→38, suites 183→197)

| # | Date | Session | Tâche | Résultat |
|---|------|---------|-------|----------|
| 1 | 2026-11-29 | Task 28 (suite 183) | Analyse idée « prompt négatif » clone-chat (ALL) | Rapport `analyse-idee-prompt-negatif-clone-chat-20261129.md`, recommandations n°1 (T4) et n°2 |
| 2 | 2026-11-29 | Task 29 (suite 184) | Implémentation recommandation T4 | clone-chat v2.3.1 PATCH §1.12.1, batterie 76/76, T4 70/70 |
| 3 | 2026-11-29 | Task 30 (suite 185, régularisée) | correct-work (projet) post-suite 184 | PASS 6/6, rapport-cw-task30-projet.md |
| 4 | 2026-11-29 | Task 31 (suites 186-187) | Recommandation n°2 + PM INSTALL partie 2 | clone-chat v2.3.2 garde mono-source, batterie 77/77, pin 673382bc |
| 5 | 2026-11-29 | Task 32 (suite 188) | Parapluie : pendances + différés + erreurs non bloquantes | 0_DIFFERE_CORRECTABLE, bootstrap INSTALLE 6/6, propagation §0 v1.7.48 (123 SKILL.md), commit 93f8dca3 |
| 6 | 2026-11-29 | Task 33 (suite 189) | prompt-engineering : préambule PERSONA d'expert | v2.4.0 + detecteur-persona.py v1.0.0, commit 2396efca (non poussé) |
| 7 | 2026-11-29 | Task 34 (suite 190) | Cron 14:52 : réparation hôte + push | Bootstrap INSTALLE-RÉPARÉ 58 SHA, push 2396efca, commit 41640193 |
| 8 | 2026-11-30 | Task 35 (suite 191) | Cron 19:52 : régression hôte récurrente | Bootstrap ×2, note d'exploitation, commit 4b5afbd9 |
| 9 | 2026-11-30 | Task 36 (suite 192) | Mise à jour archive complète + comparaison archive/clone | Clone 13ᵉ + verdict : clone 13ᵉ le plus complet, les deux gardés |
| 10 | 2026-11-30 | Task 36bis (suite 193) | Directive « met à jour le dépôt grâce à ma clé » (1a22ab3483e3e60d) | Bootstrap 1,53 s (5ᵉ occurrence), push fb3ac1c0, livraison archive confirmée (directive 1a22ab0523a3212d CLÔTURÉE) |
| 11 | 2026-11-30 | Task 37 (push propriétaire) | Commit direct origin : nettoyage marqueur de test | 28c0c887 — suppression `.task37-push-marqueur` (auteur bigleon2, 06:16 +0100) |
| 12 | 2026-11-30 | Task 37bis (suite 194) | Cron 09:52 : push concurrent détecté | Bootstrap 2,84 s (6ᵉ occurrence), fast-forward fb3ac1c0→28c0c887, resync worklog ×2, commit 85bccf00 |
| 13 | 2026-11-30 | Task 37ter (suite 195) | Cron 14:52 : constat clôture | Bootstrap 2,44 s (7ᵉ occurrence), parité 85bccf00, commit 328085db |
| 14 | 2026-12-01 | Task 37quater (suite 196) | Cron 19:52 : constat clôture | Bootstrap 2,64 s (8ᵉ occurrence), parité 328085db, commit ba6840a0 |
| 15 | 2026-12-05 | Task 38 (suite 197, COURANTE) | Directive « exécute mon skill clone-chat » (1a242729c1d7e005) | Ce clone 14ᵉ génération (coupe suite 197) |

### §1.3 — Détail des sessions du delta

- **Task 28 (suite 183)** — Directive gen-plan trace 1a2263f8002afc81 (« analyse de l'idée du prompt négatif pour clone-chat (ALL) »). Rapport produit : `download/analyse-idee-prompt-negatif-clone-chat-20261129.md`. Constats : les clones thématiques perdent les faits transverses (écarts T4 4/70) ; deux recommandations — n°1 = règle d'attribution des faits transverses (T4), n°2 = phrase de garde mono-source au §0 du theme-template (optionnelle).
- **Task 29 (suite 184)** — Directive trace 1a2264508bc0ffdd (« implémente d'abord la recommandation T4 »). Commit abc6b808 : clone-chat v2.3.1 PATCH §1.12.1 « Attribution des faits transverses » — tout fait clé sans thème porté par l'index (ALL) avec preuves ≥2 (R4), garde union {clones} ∪ {index} ≡ faits clés du clone complet, jamais injecté dans un clone thématique (check 9(a)), clone complet seul canonique (§1.12.2). PREUVES : batterie 76/76 ×2, T4 70/70, intégrité 120/120, verify-correct-work 16/16, scan rc=0. Rapport : `rapport-task29-t4-faits-transverses.md`.
- **Task 30 (suite 185, régularisée Task 31)** — correct-work (projet) `--bloc` post-suite 184, trace 1a226508d60e0bb5. Verdict PASS 6/6. Rapport : `rapport-cw-task30-projet.md`.
- **Task 31 (suites 186-187)** — Directive trace 1a226547e6492c71 (« enchaine les deux actions suivantes »). Partie 1 : commit 32478ebe — clone-chat v2.3.2 PATCH garde mono-source §0 theme-template (« toute demande hors périmètre → orienter vers le clone complet, cf. §0bis ; zéro improvisation hors ancrage »), cascade C6 (SKILL.md ×2 parité, KB v2.3.2 ×2, invariant ECO_SKILLS 2.3.2 ×2, archive rescellée, arbitre task27 recalibré +1 check). PREUVES : batterie 77/77 ×2, T4 70/70 maintenu (R2). Partie 2 : re-exécution directive 1a2261864690fd21 — PM INSTALL épinglé pin 673382bc (= HEAD exact à ce moment).
- **Task 32 (suite 188)** — Parapluie trace 1a2266133142ee65 (« exécutes les pendences restantes et corriges les différés consignés et les erreurs non bloquantes restantes »). Commits cfeda1ad + 93f8dca3 : différés PM corpus R2 + @historique RÉSORBÉS (cascade KO-L004, couverture PM intégrale) ; erreurs non bloquantes CORRIGÉES (scanner faux positifs, ULTRA/README régénérés, selftest 36→42 PASS, verdict 0_DIFFERE_CORRECTABLE ×2 idempotent) ; propagation §0 v1.7.48 dépôt (123 SKILL.md via sweep --root ×2 idempotent) ; archive rescellée ×2 (7 substitutions, round-trip OK) ; certification bootstrap INSTALLE 6/6 (2ᵉ passage) ; pendances restantes = propriétaire-seul (n°1 révocation PATs CRITIQUE, n°4 lien de partage plateforme, n°5 GIF). Rapports : `rapport-task32-pendances-differes.md`, plan-task32-pendances-differes.md.
- **Task 33 (suite 189)** — Directive trace 1a22680730660b45 : analyse du skill prompt-engineering au commit cf055039 + idée PERSONA. Verdict JUDICIEUSE. Commit 2396efca : prompt-engineering MINOR v2.3.1→v2.4.0 — §1.6 PERSONA + §1.2 Rédaction + §2 outil/sorties + `scripts/detecteur-persona.py` v1.0.0 (registre unique R4 de 15 domaines, selftest 18/18 ×2, rc 0/1/2, garde anti-invention de métiers) + evals 1.0.1→1.1.0 + trigger_evals 7→8 + KB v2.4.0 + plan D001-D008 + rescellement archive ×2. Rapports : `rapport-task33-analyse-persona.md`, `rapport-task33-persona-prompt-engineering.md`, `plan-task33-analyse-persona-prompt-engineering.md`. **Push non effectué à ce commit** (repris Task 34).
- **Task 34 (suite 190)** — Cron trace 1a22180f31f0d481-cron-agent-loop-202611292152. File directives ENTIÈREMENT CLOS par les fils concurrents Tasks 27-33 ; commit 2396efca non poussé. Réparation hôte (KO-L004) : `skills/correct-work` ABSENT + prompt-engineering hôte v2.2.0 périmé → bootstrap canonique INSTALLE-RÉPARÉ rc=0 en 2,29 s (58 divergences → 58 SHA 0 divergence, sweep §0 ×5, certification 6/6). Arbitres AU VERT (16/16, scan rc=0 3 673 fichiers). Push 2396efca + consignation suite 190 ×2 → commit 41640193.
- **Task 35 (suite 191)** — Cron trace 1a22180f31f0d481-cron-agent-loop-202611300252. Aucune directive nouvelle. RÉGRESSION HÔTE RÉCURRENTE confirmée (3ᵉ occurrence) : correct-work à nouveau absent + prompt-engineering retombé v2.2.0 sans scripts/. Bootstrap INSTALLE-RÉPARÉ ×2 (58 SHA 0 divergence, certification 6/6). NOTE D'EXPLOITATION consignée : rejouer le bootstrap à chaque activation cron tant que la dérive persiste. Consignation suite 191 ×2 → commit 4b5afbd9 (HEAD = origin/main).
- **Task 36 (suite 192)** — Directive gen-plan trace 1a22aab0b7aa341d : ① mise à jour de l'archive complète, ② via clone-chat, ③ comparaison archive vs clone. Livrables : clone 13ᵉ génération (`clone-session-web-220878ed-20261130-task36-archive-complete.md`, 241 lignes / 24,1 Ko, coupe suite 192) + verdict de complétude : **clone 13ᵉ le plus complet** (worklog entier couvert, coupe fraîche, 6 drifts typés), archive 12ᵉ plus dense historiquement — les deux gardés (R2). INCIDENT RÉGULARISÉ (4ᵉ occurrence dérive hôte, première intra-session) : arbitre canonique absent au moment de la certification du commit f34f2c95 poussé SANS verify fresh → bootstrap réparateur + re-certification fresh (16/16 + rc=0) + amendement append-only ; LEÇON : exécuter les arbitres IMMÉDIATEMENT avant le commit. Commits f34f2c95 + 65a62869.
- **Task 36bis (suite 193)** — Directive propriétaire trace 1a22ab3483e3e60d « met à jour le dépôt grâce à ma clé ». Bootstrap INSTALLE-RÉPARÉ 1,53 s (5ᵉ occurrence). Constat : arbre propre, contenu déjà à jour (HEAD = origin/main = 65a62869) — seul delta = consignation du tour. Parité worklog hôte ↔ dépôt vérifiée byte-identique ; archive clone 13ᵉ présente (24 137 octets). Arbitres fresh AU VERT (16/16 + rc=0 3 674 fichiers). Consignation suite 193 ×2 → commit **fb3ac1c0**. Livraison de l'archive (directive 1a22ab0523a3212d) confirmée au propriétaire avec proposition de re-clone post-suite 192.
- **Task 37 (push propriétaire direct)** — Commit origin `28c0c887` « Task 37 — nettoyage marqueur de test (poussé par erreur) » : suppression du fichier `.task37-push-marqueur` (1 ligne), auteur bigleon2, 2026-11-30 06:16 +0100. Détecté au tour cron suivant via `git fetch`.
- **Task 37bis (suite 194)** — Cron trace 1a22180f31f0d481-cron-agent-loop-202611301652 (créneau 09:52). Bootstrap INSTALLE-RÉPARÉ 2,84 s (6ᵉ occurrence, sweep §0 ×5). Push concurrent détecté : origin = 28c0c887 ≠ HEAD local fb3ac1c0 → réconciliation **fast-forward** (aucun conflit, arbre propre). Parité worklog hôte ↔ dépôt divergée post-ff → `cp` resynchronisation → byte-identique vérifié. Arbitres fresh AU VERT (16/16 + rc=0). Constat clôture : file Tasks 27-37 vide, 0 pendance exécutable côté assistant. Consignation suite 194 ×2 → commit **85bccf00**.
- **Task 37ter (suite 195)** — Cron trace 1a22180f31f0d481-cron-agent-loop-202611302152 (créneau 14:52). Bootstrap INSTALLE-RÉPARÉ 2,44 s (7ᵉ occurrence). Parité HEAD = origin/main = 85bccf00 — aucun push concurrent. Arbitres fresh AU VERT. Constat clôture identique. Consignation suite 195 ×2 → commit **328085db**.
- **Task 37quater (suite 196)** — Cron trace 1a22180f31f0d481-cron-agent-loop-202612010252 (créneau 19:52). Bootstrap INSTALLE-RÉPARÉ 2,64 s (8ᵉ occurrence). Parité HEAD = origin/main = 328085db — aucun push concurrent. Arbitres fresh AU VERT. Constat clôture identique. Consignation suite 196 ×2 → commit **ba6840a0**.
- **Task 38 (suite 197, COURANTE)** — Directive propriétaire trace 1a242729c1d7e005 « exécute mon skill clone-chat » (2026-12-05). Bootstrap INSTALLE-RÉPARÉ 2,93 s (9ᵉ occurrence). Exécution clone-chat v2.3.2 mode Complet (7+1 étapes) : cache d'analyse §1.13 = clone 13ᵉ (§1-§3 byte-stables pour suites 183-192, delta suites 193-197 re-analysé) ; livrable = ce clone 14ᵉ génération. Push concurrent d'un fil gen-plan parallèle détecté au push (4 commits 2026-12-04 : b9c498a6 consignation Task 37, 65c66e7d/fda26e50/2bc08a0f Task 38 gen-plan lots 1-3, touchant scripts/ et livrables, SANS en-têtes worklog `## [`) → rebase propre sans conflit → parité rétablie. Datation initiale erronée (2026-12-01 par héritage de fenêtre) corrigée : fichier renommé 20261205 + amendement suite 197bis.

---

## §1bis — TABLE DES THÈMES DE LA DISCUSSION (modes `--theme`/`(ALL)`, actualisée 2026-12-01)

| # | Date | Fenêtre/Task | Livrables principaux |
|---|------|--------------|----------------------|
| 1-23 | 2026-11-23→28 | F1-F17 + Tasks 11-23 | Cf. clone 12ᵉ §1bis (héritage byte-stable, 23 lignes) |
| 24 | 2026-11-29 | Task 24-26 (suites 179-181) | Cron + PM INSTALL pin 673382bc + clôtures |
| 25 | 2026-11-29 | Task 27 (suite 182) | Tests fonctionnels clone-chat (batterie task27, clone 12ᵉ) |
| 26 | 2026-11-29 | Task 28 (suite 183) | Analyse prompt négatif (rapport, reco T4 + n°2) |
| 27 | 2026-11-29 | Task 29 (suite 184) | clone-chat v2.3.1 faits transverses (T4 70/70) |
| 28 | 2026-11-29 | Task 30-31 (suites 185-187) | correct-work PASS 6/6 + clone-chat v2.3.2 garde mono-source + PM INSTALL |
| 29 | 2026-11-29 | Task 32 (suite 188) | Parapluie : différés résorbés, 0_DIFFERE_CORRECTABLE, bootstrap INSTALLE |
| 30 | 2026-11-29 | Task 33 (suite 189) | prompt-engineering v2.4.0 PERSONA + detecteur-persona.py |
| 31 | 2026-11-29→30 | Task 34-35 (suites 190-191) | Crons : réparation hôte ×2, push 2396efca, note d'exploitation |
| 32 | 2026-11-30 | Task 36 (suite 192) | Archive complète 13ᵉ génération + comparaison archive/clone |
| 33 | 2026-11-30 | Task 36bis (suite 193) | Mise à jour dépôt via clé + livraison archive confirmée |
| 34 | 2026-11-30 | Task 37 + 37bis (suite 194) | Push propriétaire 28c0c887 + fast-forward réconcilié |
| 35 | 2026-11-30→12-01 | Task 37ter-37quater (suites 195-196) | Crons clôture : parité ×2, 0 pendance exécutable |
| 36 | 2026-12-05 | Task 38 (suite 197) | Clone 14ᵉ génération (exécution clone-chat) |

---

## §2 — ÉCOSYSTÈME DE SKILLS

### §2.1 Skills pivots (versions à la coupe, dépôt HEAD ba6840a0)

| Skill | Version | Rôle | État |
|-------|---------|------|------|
| clone-chat | 2.3.2 | Clonage de discussion : 7+1 étapes, `--theme`, `(ALL)`, `--yaml`/`--yalm`, §1.12.1 faits transverses, garde mono-source §0, §1.13 caches sémantiques | stable, batterie 77/77 ×2 |
| gen-plan | 3.49.0 | Exécution de plans (E1-E15), hook É5-DISCIPLINES v3.49.0 | stable |
| correct-work | 2.12.2 | Arbitre de validation écosystème (§1.4/§1.4bis/§1.5/§1.7), selftest 42 PASS | stable, verify 16/16 |
| prompt-engineering | 2.4.0 | Rédaction de prompts ; §1.6 PERSONA : préambule d'expert du domaine détecté | stable, selftest 18/18 |
| scripts/detecteur-persona.py | 1.0.0 (dans prompt-engineering) | Détection du domaine de la requête + désignation de l'expert (registre 15 domaines) | stable |
| pdf / docx | 1.0.0 | Génération documentaire | stable |

### §2.2 Scripts arbitres et outils (scripts/)

- `bootstrap-ecosysteme.py` — ENTRÉE CANONIQUE UNIQUE du bootstrap de session (preflight → dry-run → installation → sweep §0 → certification 6 arbitres 6/6 ; garde E1-INSTALL).
- `verify-correct-work.py` — shim → arbitre canonique `skills/correct-work/scripts/verify-correct-work.py` (16 checks).
- `task15-scan-jetons.py` — scan jetons réels (dépôt + download/ + scripts/ + worklogs hôte ; 22 faux positifs structurels écartés).
- `check-ecosysteme-integrity.py` — intégrité dépôt (manifeste 120/120).
- `task27-tests-clone-chat` — batterie fonctionnelle clone-chat (77/77 ×2, T4 70/70).
- `task33-reseal-archive.py`, `task31-reseal-archive.py`, `task32-reseal-archive.py` — rescellements d'archive ×2 idempotents.
- `generer-pm-skill.py` — PMs éphémères (--check COHERENT ×4 familles).

### §2.3 Artefacts download/ clés du delta

- `analyse-idee-prompt-negatif-clone-chat-20261129.md` (Task 28)
- `rapport-task29-t4-faits-transverses.md` (Task 29)
- `rapport-cw-task30-projet.md` (Task 30)
- `rapport-task31-garde-mono-source.md` (Task 31)
- `rapport-task32-pendances-differes.md` + `plan-task32-pendances-differes.md` (Task 32)
- `rapport-task33-analyse-persona.md`, `rapport-task33-persona-prompt-engineering.md`, `plan-task33-analyse-persona-prompt-engineering.md` (Task 33)
- Clones : `clone-session-web-220878ed-20261129-task27-tests-clone-chat.md` (12ᵉ, coupe suite 181), `clone-session-web-220878ed-20261130-task36-archive-complete.md` (13ᵉ, coupe suite 192, 24 137 octets — livré au propriétaire suite 193), index thématiques 20261129, jumeaux YAML
- **Ce fichier** : `clone-session-web-220878ed-20261205-task38-archive-complete.md` (14ᵉ, coupe suite 197)

### §2.4 Historique des interactions clés (delta)

| Date | Interaction | Résultat |
|------|-------------|----------|
| 2026-11-29 | gen-plan → clone-chat (Task 28, analyse) | 2 recommandations produites |
| 2026-11-29 | gen-plan → clone-chat v2.3.1 (Task 29) | T4 70/70, §1.12.1 |
| 2026-11-29 | gen-plan → clone-chat v2.3.2 (Task 31) | Garde mono-source, batterie recalibrée 77/77 |
| 2026-11-29 | correct-work → bootstrap (Task 32) | INSTALLE 6/6, 0_DIFFERE_CORRECTABLE |
| 2026-11-29 | gen-plan → prompt-engineering v2.4.0 (Task 33) | PERSONA + detecteur-persona.py |
| 2026-11-29→30 | bootstrap ×3 (Tasks 32, 34, 35) | Réparations hôte 58 SHA ×2 + certification initiale |
| 2026-11-30 | clone-chat v2.3.2 (Task 36) | Clone 13ᵉ + verdict comparaison archive/clone |
| 2026-11-30→12-01 | bootstrap ×5 (Tasks 36bis, 37bis, 37ter, 37quater, 38) | Réparations hôte 1,53-2,93 s, certification 6/6 ×5 |
| 2026-12-01 | clone-chat v2.3.2 (Task 38) | Clone 14ᵉ (cache §1.13 : byte-stable 183-192 + delta 193-197) |

---

## §3 — DÉCISIONS CLÉS

### §3.1 Décisions utilisateur (delta)

| Décision | Trace | Conséquence |
|----------|-------|-------------|
| Analyse du prompt négatif pour clone-chat (ALL) | 1a2263f8002afc81 | Rapport Task 28, reco T4 + n°2 en file |
| « Implémente d'abord la recommandation T4 » | 1a2264508bc0ffdd | clone-chat v2.3.1, faits transverses (ALL) |
| Intégrer reco n°2 + PM INSTALL (enchaînement) | 1a226547e6492c71 | clone-chat v2.3.2 + pin 673382bc |
| Exécuter pendances/différés/erreurs non bloquantes | 1a2266133142ee65 | Task 32 : tout résorbé sauf propriétaire-seul |
| Analyser prompt-engineering @ cf055039 + PERSONA si judicieuse | 1a22680730660b45 | Verdict JUDICIEUSE → v2.4.0 + detecteur-persona.py |
| Mettre à jour l'archive complète + comparer archive/clone | 1a22aab0b7aa341d | Clone 13ᵉ + verdict Task 36 |
| Pendance n°4 (lien de partage plateforme) réitérée | 1a22aa5e1ec202d9 | Réponse : bouton plateforme inaccessible à l'assistant ; substitut = clones dans download/ |
| « fournis-moi l'archive de ce chat » | 1a22ab0523a3212d | Livraison clone 13ᵉ confirmée suite 193 (directive CLÔTURÉE) |
| « met à jour le dépôt grâce à ma clé » | 1a22ab3483e3e60d | Suite 193 : push fb3ac1c0, consignation + arbitres fresh |
| Task 37 propriétaire : nettoyage marqueur de test | commit 28c0c887 (direct) | Fast-forward local réconcilié suite 194 |
| « exécute mon skill clone-chat » | 1a242729c1d7e005 | Ce clone 14ᵉ génération (Task 38) |

### §3.2 Bugs corrigés (delta)

| Bug | Cause | Fix | Résultat |
|-----|-------|-----|----------|
| Écarts T4 (4 faits transverses perdus en (ALL)) | Pas de règle d'attribution | §1.12.1 v2.3.1 + garde union ≡ faits clés | T4 70/70 ×2 |
| Clones thématiques : improvisation hors ancrage | Pas de garde au §0 du template | Garde mono-source v2.3.2 | Batterie 77/77 (+1 check) |
| Différés PM corpus R2 + @historique | Couverture PM partielle | Cascade KO-L004 Task 32 | RÉSORBÉS, couverture intégrale |
| Faux positifs scanner + ULTRA/README périmés | Dérive documentaire | Régénération + selftest 42 PASS | 0_DIFFERE_CORRECTABLE |
| Dérive hôte récurrente (correct-work absent, versions périmées) | Sandbox recyclé entre sessions | Bootstrap canonique à chaque activation | INSTALLE-RÉPARÉ, 58 SHA 0 divergence (9 occurrences confirmées) |
| Push impossible via remote HTTPS sans identifiants | origin sans credential | Push URL directe + jeton masqué en sortie + fetch après | Parité rétablie ×2 |
| INCIDENT suite 192 : commit f34f2c95 poussé sans verify fresh | Dérive hôte intra-session (arbitre absent au moment de la certification) | Bootstrap réparateur + re-certification fresh + amendement append-only | Régularisé 65a62869 ; leçon : arbitres IMMÉDIATEMENT avant commit |
| Push concurrent détecté (HEAD ≠ origin/main, Task 37 du propriétaire) | Commit direct propriétaire entre tours cron | `git fetch` systématique en tête de tour + pull fast-forward | Parité 28c0c887 rétablie, aucun conflit |
| Parité worklog hôte ↔ dépôt divergée post-fast-forward | Fast-forward réconcilie le dépôt mais pas la copie hôte | `cp` resynchronisation après chaque ff | Byte-identique vérifié |

### §3.3 Conventions établies (delta, cumul hérité)

1. Push : `git push https://x-access-token:${PAT}@github.com/bigleon2/KNOWLEDGE main` avec sortie filtrée `sed 's/github_pat_[A-Za-z0-9_]*/[MASQUE]/g'`, puis TOUJOURS `git fetch origin` avant de déclarer la parité (leçon : push par URL ne met pas à jour le remote-tracking).
2. Consignation worklog ×2 : append dépôt puis `cp` vers hôte (source unique, copie byte-identique) — resynchronisation `cp` obligatoire après tout fast-forward.
3. Bootstrap systématique en tête de chaque session (garde E1-INSTALL, ~1,5-3 s) — 9 occurrences de dérive confirmées.
4. Arbitres avant tout commit/push : verify-correct-work 16/16 + scan-jetons rc=0 — exécutés IMMÉDIATEMENT avant le commit (leçon suite 192).
5. `git fetch origin` en tête de CHAQUE tour pour détecter les pushs concurrents du propriétaire (leçon suite 194).
6. worklog append-only, entrée mono-paragraph `## <date> (Task N, session web-220878ed, suite N — …) — … — session web-220878ed`.
7. Clone complet seul canonique (§1.12.2 clone-chat) ; les clones thématiques + index = vues dérivées.
8. FRANÇAIS exclusif ; kebab-case ; semver ; R4 jamais dupliquer.

### §3.4 Calibration

- Grille #token clone-chat : discussion longue > 15 sessions → 7250 #token (profil NORMAL, mitigation taille : sessions anciennes 1 ligne, 5-10 dernières détaillées) ; clone incrémental §1.13 → 3000 #token (40-60 % du complet).
- Batterie task27 : 30/30 (Task 20) → 66/70 (Task 27) → 76/76 (v2.3.1) → **77/77 ×2** (v2.3.2, +1 check garde). T4 : 66/70 → **70/70**.
- Bootstrap : 58 SHA installés, durée 1,53-2,93 s (mesurée sur 9 occurrences Tasks 34→38), certification 6/6 à chaque passage.
- Intégrité dépôt : 120/120 (manifeste régénéré Task 32-33). Verify-correct-work : 16/16. Scan jetons : 3 674 fichiers, rc=0, 22 faux positifs structurels.
- Worklog : 32 entrées (Tasks 12→37quater, suites ~168→196) à la coupe, 313 lignes.

---

## §3.5 — ÉVOLUTIONS DE CONTEXTE (CONTEXT DRIFT)

| # | Type | Avant | Après | Session | Ligne worklog | Raison |
|---|------|-------|-------|---------|---------------|--------|
| 1 | ENRICHISSEMENT | clone-chat v2.3.0 sans règle transverses | v2.3.1 §1.12.1 faits transverses | Task 29 (suite 184) | commit abc6b808 | Reco n°1 (T4) — directive 1a2264508bc0ffdd |
| 2 | ENRICHISSEMENT | clone-chat v2.3.1 sans garde template | v2.3.2 garde mono-source §0 theme-template | Task 31 (suites 186-187) | commit 32478ebe | Reco n°2 — directive 1a226547e6492c71 |
| 3 | ENRICHISSEMENT | prompt-engineering v2.3.1 sans PERSONA | v2.4.0 §1.6 PERSONA + detecteur-persona.py v1.0.0 | Task 33 (suite 189) | commit 2396efca | Directive 1a22680730660b45 (idée PERSONA judicieuse) |
| 4 | CORRECTION | Push commit 2396efca resté local (remote-tracking périmé) | Parité rétablie 2396efca = origin/main + fetch systématique | Task 34 (suite 190) | commit 41640193 | Fil cron concurrent avait achevé sans push |
| 5 | RECALIBRAGE | Réparation hôte ponctuelle (Task 34) | Protocole bootstrap SYSTÉMATIQUE à chaque activation cron | Task 35 (suite 191) | commit 4b5afbd9 | Dérive hôte récurrente confirmée (3 occurrences) |
| 6 | MODIFICATION | Couverture PM corpus partielle (différés R2) | Couverture PM intégrale + §0 v1.7.48 ×123 SKILL.md | Task 32 (suite 188) | commit cfeda1ad | Directive parapluie 1a2266133142ee65 |
| 7 | CORRECTION | HEAD local fb3ac1c0 ≠ origin/main 28c0c887 (push direct propriétaire Task 37) | Fast-forward fb3ac1c0→28c0c887 + fetch en tête de chaque tour + resync worklog hôte | Task 37bis (suite 194) | commit 85bccf00 | Commit direct du propriétaire détecté entre tours |
| 8 | RECALIBRAGE | Dérive hôte comptée à 4 occurrences (Task 36) | 9 occurrences confirmées (Tasks 36bis→38) ; protocole bootstrap systématique MAINTENU inchangé | Tasks 36bis-38 (suites 193-197) | commits fb3ac1c0→(suite 197) | Consolidation statistique de la récurrence |
| 9 | CORRECTION | Datation clone 14ᵉ / suite 197 erronée (2026-12-01, héritage de fenêtre) | Datation corrigée 2026-12-05 (fichier renommé + amendement suite 197bis) | Task 38 (suite 197bis) | commit (suite 197bis) | Honnêteté : la directive 1a242729c1d7e005 arrive le 4-5 décembre (commits fil parallèle datés 2026-12-04) |

---

## §4 — INSTRUCTIONS D'UTILISATION (reprise de session)

Ordre de lecture pour un assistant neuf :
1. **Ce clone** (§0 d'abord — règle zéro) ;
2. `worklog.md` (dépôt, 32 entrées Task 12→37quater — source des suites 169-196) ;
3. `git -C /home/z/my-project/KNOWLEDGE-repo log --oneline -8` (commits ba6840a0←f34f2c95) ;
4. Rapports du delta en §2.3 selon le besoin.

Fichiers prioritaires : `scripts/bootstrap-ecosysteme.py` (À EXÉCUTER EN PREMIER), `worklog.md`, arbitres (§2.2).

Règle d'or de reprise : aucune question au propriétaire ; ancrage disque KO-L003 d'abord ; ensuite traiter la directive courante.

Pendances propriétaire-seul restantes : n°1 révocation des PATs (CRITIQUE) — n°4 lien de partage (plateforme) — n°5 GIF mouvement description. Aucune pendance exécutable côté assistant (constat suites 194-196).

---

## §5 — AUTO-CLONAGE

- Mécanisme : à la clôture de chaque fenêtre/task majeure, exécuter clone-chat (7+1 étapes) pour produire le clone de génération N+1 : §1-§3 enrichis, §0/§4-§5 régénérés.
- Lignée : clones 1ᵉ→11ᵉ (2026-11-23→28), 12ᵉ = Task 27 (2026-11-29, coupe suite 181), 13ᵉ = Task 36 (2026-11-30, coupe suite 192), **14ᵉ = ce fichier (Task 38, 2026-12-01, coupe suite 197)**.
- Le clone précédent reste en download/ (R2 jamais détruire) ; le nouveau superse (pas remplace) — le cache d'analyse §1.13 réutilise les sections §1-§3 des clones antérieurs byte-stables.
- Nom : `clone-session-web-220878ed-<date>-task<N>-<sujet>.md`.
- Prochain clonage suggéré : à la clôture de la prochaine directive propriétaire substantive (les tours cron de pure continuation ne nécessitent pas de nouveau clone).

---

## §6 — VALIDATION (Étape 6 — 8 checks)

| # | Check | Verdict |
|---|-------|---------|
| 1 | Auto-suffisance (aucune dépendance externe obligatoire) | PASS |
| 2 | Complétude worklog (Tasks 12→38 représentées : §1.0 héritage + §1.2/§1.3 delta suites 183-197) | PASS |
| 3 | Complétude skills (versions à la coupe §2.1-§2.2) | PASS |
| 4 | Complétude décisions (§3.1 directives 1a2263f8002afc81→1a242729c1d7e005) | PASS |
| 5 | Complétude bugs (§3.2, cause+fix+résultat) | PASS |
| 6 | Complétude drifts (§3.5, 9 entrées typées) | PASS |
| 7 | Exécutabilité (§4 ordre de lecture + fichiers prioritaires) | PASS |
| 8 | Auto-clonage (§5 lignée + mécanisme) | PASS |

**8/8 PASS** — profil NORMAL, mitigation taille appliquée (héritage compressé §1.0, delta détaillé), cache §1.13 réutilisé (suites 183-192 byte-stables du clone 13ᵉ, delta 193-197 re-analysé).
