# CLONE THÉMATIQUE « installation-ecosysteme » — Session web-220878ed · trace 1a28d278f6ab62d9 · session web-220878ed-c362-40f9-b12a-5aa08335c14d · chat 11059801-f545-4b90-993f-ee8388b25b2b

> §0bis — Garde mono-source : ce clone couvre UNIQUEMENT la chaîne d'installation (garde É1-INSTALL, bootstrap, réinstallations post-recyclage, suites 226 + 231-236). Toute demande hors périmètre → orienter vers le clone complet `clone-session-web-220878ed-suite238-complet-20261219.md`, zéro improvisation hors ancrage.

## §0 — Règle zéro
FRANÇAIS exclusif · « mon skill X » = skills/X/SKILL.md installé · règle d'or n°4 (formes certifiées du miroir local) · éditions count==1 · idempotence ×2.

## §1 — Chronologie (delta depuis le clone hérité 20261213)
- suite 226 (trace 1a285326a97c074d) : recyclage sandbox emporté l'installation → garde É1 rc≠0 → PM INSTALL exécuté (bootstrap consolidé 2,44 s, 59 divergences-hôte réparées, sweep §0 RÉPARÉ 5 en-têtes, certification 6/6, verdict INSTALLE-REPARÉ) ; note É1-INSTALL standard : wording reformulé scanner-compatible (« REPORTÉS » sous-chaîne du marqueur « reporté »), restauration position par position des entrées historiques byte-identiques.
- suite 231 (1a2858844aba21c1) : garde É1-INSTALL rc=0 INSTALLE-REPARÉ (version-management auto-réparé depuis le miroir) ; D007 honnêteté : ASR/LLM/TTS/VLM non réparés cette passe (délai volontaire).
- suite 232 (1a2899f709bbce45) : profil hôte amnésique constaté (gen-plan/, correct-work/, KNOWLEDGE.md, agents absents) → réinstallation voie directe FICHIERS_CLES + auto-réparation garde → **FL-1 documentée** : chaîne bootstrap œuf-poule quand corpus absent (sweep §0/certification exigent @mon-ecosysteme/ présent) ; correctif structurel seeds-first proposé en pendance.
- suite 233 (1a289bc1c0924be5) : **FL-1 corrigée** (étape 0 SEEDS-FIRST, bootstrap v1.10.8) + **FL-2 corrigée** (preflight `git reset --hard` destructif → `git stash --include-untracked`) — garde 43 ms, bootstrap 1,6-1,8 s.
- suite 236 (1a28d0683553b4d5) : INCIDENT FL-2 worklog — entrées suites 234/235 perdues au recyclage (append non committé) → restaurées mécaniquement depuis `git show HEAD` AVANT tout nouvel append ; LEÇON : jamais d'append sur un worklog non re-vérifié après recyclage (re-grepper les dernières entrées d'abord) ; garde É1 INSTALLE-REPARÉ rc=0 (1,727 s).
- suite 238 (1a28d278f6ab62d9) : aucun incident d'installation — lecture canonique skills/clone-chat/SKILL.md v2.3.2 depuis le dépôt (parité 0/0 sur 699e0abb).

## §2 — Fichiers/Artefacts
scripts/bootstrap-ecosysteme.py (v1.10.8 : étape 0 SEEDS-FIRST + stash non destructif) · PM INSTALL v1.10.13 · scripts/ensure-installed.py (garde É1 unifiée, note wording scanner-compatible) · skills/KNOWLEDGE.md (registre) · worklog.md (restauration depuis git show HEAD, leçon recyclage).

## §3 — Décisions
- La garde É1-INSTALL s'exécute À L'ENTRÉE de toute directive ; rc≠0 ⇒ PM INSTALL (réinstallation) ; rc=0 idempotent ⇒ aucune réinstallation (garde sans réinstallation).
- Après recyclage sandbox : PROFIL AMNÉSIQUE POSSIBLE — ne jamais présupposer l'état hôte ; dériver l'état du disque (KO-L003) puis réparer depuis le miroir (règle d'or n°4).
- Leçon FL-2 worklog : la source autoritaire d'une entrée perdue = git show HEAD (jamais une reconstruction de mémoire).
- D007 : honnêteté sur les skills non réparés cette passe (délai volontaire), jamais de succès inventé.

## §3.5 — Drifts
| Avant | Après |
|---|---|
| bootstrap ÉCHEC quand corpus absent (œuf-poule) | étape 0 SEEDS-FIRST (v3.53.0/v1.10.8) |
| preflight destructif (git reset --hard) | git stash --include-untracked |
| append worklog après recyclage = perte FL-2 | re-grep + restauration git show HEAD d'abord |

## §4 — Instructions de reprise
1. Toujours : garde É1-INSTALL → si rc≠0, PM INSTALL voie directe (FICHIERS_CLES certifiées du miroir) + sweep §0 + certification 6/6.
2. Après tout recyclage : re-grepper les dernières entrées worklog AVANT append ; restaurer depuis git show HEAD si absentes.
3. Vérifier post-installation : 0 divergence-hôte, SHA ×2, arbitres fresh (integrity 122/122 attendu).

## §5 — Auto-clonage
Thème 4/10 (hérité installation-ecosysteme, ACTIF) ; index = clone-session-web-220878ed-suite238-themes-index-20261219.md ; hérité courant = clone-session-web-220878ed-clone-theme-installation-ecosysteme-20261213.md (préservé).
