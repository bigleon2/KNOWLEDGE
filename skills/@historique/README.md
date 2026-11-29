# @historique/ — Archive documentaire des versions des prompts maîtres et des skills

> **Version** : 1.2.0
> **Date** : 2026-10-11 (Task 17-B, session web-b93f42fa — directive propriétaire « je voulais qu'il ait un historique par skill et qu'il y ait un fichier historique pour les autres éléments de @mon-ecosysteme/ » ; structure initiale v1.0.0 Task 16)
> **Nature** : dossier d'infrastructure documentaire — **pas un skill, pas de SKILL.md** (convention SHARED §1.2 v1.6.8 : préfixe `@` = ASCII 64, dossier non-skill en tête du listing `skills/`, précédent `@mon-ecosysteme/`)

## 1. Objet

Ce dossier conserve l'**historique des versions** des prompts maîtres de l'écosystème et des skills, afin que le corpus canonique `skills/@mon-ecosysteme/` ne porte plus que la **dernière version** de chaque prompt maître. Il satisfait la contrainte propriétaire : l'historique n'augmente **ni la taille des prompts maîtres** (les PMs sources ne sont jamais édités — byte-identité prouvée), **ni celle du dossier `@mon-ecosysteme/`** (les versions antérieures y sont retirées, pas copiées).

Structure dirigée par le propriétaire (Task 17-B) : **un historique par skill** (`historiques-par-skill/` — un fichier dédié par famille à PM) et **un fichier historique pour les autres éléments** du socle `@mon-ecosysteme/` (`historique-autres-elements.md`).

## 2. Contenu

| Élément | Rôle |
|---------|------|
| `historiques-par-skill/gen-plan.md` | Historique dédié du skill gen-plan — 25 versions (v2.0.0 → v3.23.0), tables migrées verbatim de l'ex-distillation globale (Task 17-B) |
| `historiques-par-skill/correct-work.md` | Historique dédié du skill correct-work — 12 versions (v1.0.0 → v2.9.0) + révisions documentaires de la famille |
| `historiques-par-skill/clone-chat.md` | Historique dédié du skill clone-chat — 11 versions (v1.0.0 → v2.3.2) + révisions documentaires (PROMPT 1.0.1-1.0.3) |
| `historiques-par-skill/dessin-technique.md` | Historique dédié du skill dessin-technique — 2 versions (v1.0.0 → v1.1.0), créé Task 10 (2026-10-18, session web-da654199) ; v1.0.0 vit en git dépôt (b944a27 → 26de6c1), SHA-256 scellé au journal |
| `photos/` | 4 PMs @photos historiques (iphone17 v2.0, iphone18 v1.0, iphone19 v0.9.0/v0.10.0) — extraits git byte-identiques (e62f354, 29e2de1), scellés SHA-256 dans `photos/INDEX.md` (créé Task 48, 2026-10-21) |
| `@Alias/aliases.json` | **Registre VIVANT** du système d'alias `$<ALIAS>` (skill alias-eco v1.0.0, Task 18 2026-10-23) — phrases récurrentes triées alphabétiquement, dédupliquées ; ÉTAT VIVANT non scellé (mis à jour à chaque scan/analyse correct-work PROJET) — les règles de conservation R2/R4 du présent dossier ne s'y appliquent PAS (il n'est pas une archive scellée) |
| `historique-autres-elements.md` | Historique du socle sans famille à PM : SHARED (v1.4.0 → v1.7.2), SYNC-CONTEXT (v1.4.0 → v1.4.5), README (v2.1.0 → v2.1.3), ULTRA (généré), PM-INSTALL (v1.1.0 → v1.6.2), registre KB (instantané 28 skills) |
| `prompts-maitres/gen-plan/` | 52 PMs GEN-PLAN historiques (v3.6.1 → v3.47.0 — comptage mécanique Task 11) — comptage mécanique recalibré cascade v3.26.0 (label stale « 18 » hérité documenté worklog) puis v3.37.0 (lags « 36 »/« 39 » résorbés), déplacés du corpus `git mv` — byte-identité prouvée SHA-256 contre les blobs du commit de référence (b36f177, rapport Task 16) |
| `prompts-maitres/correct-work/` | 6 PMs CORRECT-WORK historiques (v2.4.0 → v2.8.0), mêmes garanties |

Vue d'ensemble des 3 familles (héritée de l'ex-distillation) :

| Famille | Skill installé | Versions documentées | Fichiers archivés ici | Version vivante (corpus) |
|---------|----------------|---------------------|----------------------|--------------------------|
| GEN-PLAN | gen-plan — planification de tâches (4 modes, 15 étapes E1-E15) | 51 (v2.0.0 → v3.47.0) | 52 (v3.6.1 → v3.47.0) | v3.49.0 |
| CORRECT-WORK | correct-work — vérification/correction (5 étapes, 4 modes) | 22 (v1.0.0 → v2.11.0) | 7 (v2.4.0 → v2.9.0) | v2.12.2 |
| CLONE-CHAT | clone-chat — archivage de session (7+1 étapes, 8 checks + checks 9-10 thématiques/YAML) | 11 (v1.0.0 → v2.3.2) | 3 (v2.0.0, v2.0.1, v2.0.2) | v2.3.2 |
| REFACTOR-GUARD | refactor-guard — garde-fous de refactoring (H01-H15, échelle rollout) | 4 (v1.7.0 → v1.8.1) | 3 (v1.7.0, v1.7.1, v1.8.0) | v1.8.2 |

Versions documentées SANS fichier archivé : GEN-PLAN v2.0.0 → v3.6.0 (antérieures à la matérialisation du corpus, perdues aux wipes inter-sessions — changements tracés par les §7 successifs) et v3.20.0 (remplacée le jour même par v3.21.0) ; CORRECT-WORK v1.0.0 → v2.3.0 (même cause) ; CLONE-CHAT v1.0.0 → v1.2.0 (même cause). Les PMs CORRECT-WORK v2.6.0/v2.7.0 sont des RECONSTITUTIONS par diffs chirurgicaux (méthode B1, Task 16 session web-8a7e5653 — provenance tracée en tête de chaque PM, aucun faux lignage).

## 3. Règles de conservation

1. **Byte-identité (R2)** : les fichiers archivés ici ne sont JAMAIS édités. Leurs blocs `CONTEXTE SYSTÈME` figés et leurs §7 d'époque restent intacts (statut « non-cibles de resynchronisation », SYNC-CONTEXT — rétro-compatibilité R2).
2. **Unicité (R4 anti-duplication)** : un fichier archivé ici est RETIRÉ du corpus `@mon-ecosysteme/` (déplacement, pas copie) — aucun homonyme ne peut exister des deux côtés. Ce dossier n'est pas un doublon du corpus : c'est l'archive des versions supprimées. Dans le même esprit, la distillation globale unique (`historique-versions-prompts-maitres.md`) a été RETIRÉE après migration verbatim de ses tables vers les historiques par skill (Task 17-B — une information, une source).
3. **Jamais source d'installation (garde R2 PM-INSTALL §3.2)** : les étapes 3-5 du pipeline d'installation ne mobilisent que le PM le plus récent du corpus (dérivation dynamique KO-L003). Les fichiers de ce dossier sont consultatifs.
4. **Source de foi** : la table §7 de chaque PM le plus récent reste la source de vérité de l'historique de sa famille ; les historiques par skill et le fichier des autres éléments sont les archives documentaires (instantanés datés) — en cas de divergence, les en-têtes vivants (§7 du PM, en-tête Révision du socle) font foi.

## 4. Procédure de mise à jour

À chaque montée de version d'une famille (règle KO-L004 — génération automatique du PM par `scripts/generer-pm-skill.py §2quater PM-INSTALL`) :

1. Le nouveau PM est généré dans `skills/@mon-ecosysteme/` (recalibrage croisé inclus) ;
2. Le PM supplanté est déplacé ici par `git mv` (`prompts-maitres/<famille>/`), byte-identité prouvée SHA-256 avant/après ;
3. Une ligne est ajoutée à la table de la famille dans `historiques-par-skill/<skill>.md` (source : §7 du nouveau PM) ;
4. À chaque révision d'un élément du socle (SHARED, SYNC-CONTEXT, README, PM-INSTALL, registre KB) : une ligne est ajoutée à la table correspondante de `historique-autres-elements.md` ;
5. La présente table §2 est rafraîchie et l'index §5 mis à jour ;
6. Recalibrage croisé KO-L004 standard (CORPUS_ATTENDU, manifeste integrity, archive, orchestrateur ULTRA) et sweep arbitres avant tout commit.

## 5. Index des fichiers sources archivés (58 PMs — sceau SHA-256 ; comptage mécanique recalibré Task 77, complément Task 84)

Déplacés du corpus `skills/@mon-ecosysteme/` vers le présent dossier par `git mv` (Task 16, 2026-10-11) — byte-identité prouvée contre les blobs du commit de référence `b36f177` (script `/home/z/my-project/scripts/task16-move-pms.py`, all-or-nothing, garde anti-homonyme R4). Table complète au rapport `download/rapport-task16-corpus-pms-historique-reinstallation.md`. Complément cascade Task 24 (2026-10-23, session web-fdf5963c — directive « révisez les §1.9bis des 16 éléments ») : `PROMPT-MAITRE-REFACTOR-GUARD-v1.8.0.md` archivé par `git mv` byte-identité (R4 — SHA-256 scellé ci-dessous ; fichier suivi au dépôt depuis le commit des couches 18/20/22). Complément cascade Task 22 (2026-10-23, session web-fdf5963c — directive « disciplines/techniques », veille 2025-2026) : `PROMPT-MAITRE-REFACTOR-GUARD-v1.7.1.md` archivé par `mv` byte-identité (fichier non suivi — jamais commité, adaptation règle d'or n°1 journalisée ; SHA-256 scellé ci-dessous ; provenance : le fichier corpus v1.7.1 était la source de l'archive scellée Task 20 — même octets). Complément cascade gen-plan v3.22.1 (2026-10-11, session web-b4d7dd19) : `PROMPT-MAITRE-GEN-PLAN-v3.22.0.md` archivé par `mv` byte-identité (fichier non suivi — jamais commité ; adaptation règle d'or n°1 journalisée, SHA-256 scellé ci-dessous). Complément cascade Task 72 (2026-11-08, session web-ecef7f80 — Chantier R1 re-curation progressive disclosure gen-plan v3.39.0) : `PROMPT-MAITRE-GEN-PLAN-v3.38.0.md` archivé par `mv` byte-identité R4 (round-trip SHA-256 vérifié par scripts/task72-cascade.py ; sceau ci-dessous). Complément cascade Task 77 (2026-11-08, session web-ecef7f80 — protocole d'émission parallèle gen-plan v3.40.0, directive trace 1a1ba66f3aff26e9) : `PROMPT-MAITRE-GEN-PLAN-v3.39.0.md` archivé par `git mv` byte-identité R4 (SHA-256 scellé ci-dessous). Complément cascade Task 78 (2026-11-08, session web-ecef7f80 — règle de sondage borné gen-plan v3.41.0, directive trace 1a1bbf9f403a2865) : `PROMPT-MAITRE-GEN-PLAN-v3.40.0.md` archivé par `git mv` byte-identité R4 (SHA-256 scellé ci-dessous). Complément cascade Task 84 (2026-11-09, session web-ecef7f80 — inscription socle discipline n°56, gen-plan v3.42.0, directive trace 1a1bed51ccaf78f1) : `PROMPT-MAITRE-GEN-PLAN-v3.41.0.md` archivé par `git mv` byte-identité R4 (SHA-256 scellé ci-dessous). Complément cascade Task 11 (2026-11-26, session web-f68de5ac — port règle FAIL-CLOSE §1.18 gen-plan v3.48.0, directive trace 1a218bf09bb0cfd1) : `PROMPT-MAITRE-GEN-PLAN-v3.47.0.md` archivé par `git mv` byte-identité R4 (SHA-256 scellé ci-dessous ; garde anti-perte re-scellement 1/1).

| Fichier archivé | SHA-256 |
|-----------------|---------|
| gen-plan/PROMPT-MAITRE-GEN-PLAN-v3.41.0.md | f0a44d495519c3df8d6ec9ac8309264786ddeb6ea13a66eeb9f4032e9cac6c53 |
| gen-plan/PROMPT-MAITRE-GEN-PLAN-v3.47.0.md | e21f868c4d48547239cce7805d50d859b3df663dfee319a017d3c39b11036a89 |
| gen-plan/PROMPT-MAITRE-GEN-PLAN-v3.40.0.md | 8fa129f99892c83edcb9da5e33a7f7055bd01a9b71845416cc21e00d639c972b |
| gen-plan/PROMPT-MAITRE-GEN-PLAN-v3.39.0.md | 918bc6925dab6b16a55f228791b039454f74b524e6984b2d9bb4f42c8fb01395 |
| gen-plan/PROMPT-MAITRE-GEN-PLAN-v3.37.1.md | 003018f36bcb8316374afddae8b1578c62b96aed24a2130e5164f2f5a7d28318 |
| gen-plan/PROMPT-MAITRE-GEN-PLAN-v3.37.2.md | 0cf85b050be5674e99cd5b4d979eba9fbc8a2d2549a7489ab06e526fe0cb98a4 |
| correct-work/PROMPT-MAITRE-CORRECT-WORK-v2.9.0.md | 69625c5675dfd7413318edb13c402abb68b2c280b33a5bbe32d9aef93a80391d |
| clone-chat/PROMPT-MAITRE-CLONE-CHAT-v2.0.0.md | 403435c9c351abebf716f21b5368b768ba4fd3b9bfa3781df7e7821af2edbbc3 |
| gen-plan/PROMPT-MAITRE-GEN-PLAN-v3.38.0.md | 4c05a74e7b6205db6379dca02d6d6f9678754620e4710d6835bc009a3481e618 |
| gen-plan/PROMPT-MAITRE-GEN-PLAN-v3.25.0.md | cc6cdcdf8cb89bd6da03552dc7e57d0b8c8d1681ec957ce8fa315823c1e95197 |
| gen-plan/PROMPT-MAITRE-GEN-PLAN-v3.24.0.md | 31ed1a5250fbadcdf91ee4fedd911439c1de4282d7a1104e850a1e57004f241a |
| gen-plan/PROMPT-MAITRE-GEN-PLAN-v3.23.1.md | 02002b98586fbe38b45a760748b94a226846da527264fa3331c9dd31984ba59c |
| correct-work/PROMPT-MAITRE-CORRECT-WORK-v2.7.0.md | dcecb4d62228cef38106e8770aeabf6b8ff5e33372f6992f1529575790196e01 |
| clone-chat/PROMPT-MAITRE-CLONE-CHAT-v2.0.1.md | 1e8bcb65667a52a902d6010c210dcec9b3ac6c7c71e1b5d16101925992435c80 |
| clone-chat/PROMPT-MAITRE-CLONE-CHAT-v2.0.2.md | 3be1ce9f95f83bdf9caca20115403a21548834ae14f9912090f22cfb29235d77 |
| refactor-guard/PROMPT-MAITRE-REFACTOR-GUARD-v1.7.0.md | 74438d695d2fb7b4d7b406f576b16d7fa2706d0b4113183ea6e55fb84215e62e |
| refactor-guard/PROMPT-MAITRE-REFACTOR-GUARD-v1.7.1.md | 8fceb8c1ac1dbb2848b87a8d154d9970a5b6418551898065caee56f9392de33e |
| refactor-guard/PROMPT-MAITRE-REFACTOR-GUARD-v1.8.0.md | 907f899247ff5a087c781275223bfcacd779df3bc20a6734b9f34ef1dc1bbb54 |
| gen-plan/PROMPT-MAITRE-GEN-PLAN-v3.6.1.md | 6356ae3efe09522a8c6802147cfc88b0e0e58875b2dd3443d84a378395565ef6 |
| gen-plan/PROMPT-MAITRE-GEN-PLAN-v3.7.0.md | e053f0ae7ccde425f7f15d84ab263738637a442e48c9e245824a9b32656b8880 |
| gen-plan/PROMPT-MAITRE-GEN-PLAN-v3.8.0.md | 25ee244df6a790c02366a57617f2b5ee8ba80b2e3b931d963b7e06b53beef190 |
| gen-plan/PROMPT-MAITRE-GEN-PLAN-v3.8.1.md | 69addcc9b1ef060ed348022b4753eccf2a160c6b66b38d946b8f5e49dd144ad9 |
| gen-plan/PROMPT-MAITRE-GEN-PLAN-v3.9.0.md | a3c2fafaae6167b7a971a3120029349fca53f3d77c9eb9c3451108c597d82aee |
| gen-plan/PROMPT-MAITRE-GEN-PLAN-v3.10.0.md | aade3e718746827c4a0380d7e2a07bfa40cc4a07d989053f9c8b4696e485613d |
| gen-plan/PROMPT-MAITRE-GEN-PLAN-v3.11.0.md | bde9d5b5fab39647c78c020ef959640e17b52dd6d7a33d6844de1eda8e1c5a94 |
| gen-plan/PROMPT-MAITRE-GEN-PLAN-v3.12.0.md | 55cb53dd8871a8bbfb2935976927d8232a79197610fcdae690d57869551f2a81 |
| gen-plan/PROMPT-MAITRE-GEN-PLAN-v3.13.0.md | e9bdcfa56570a499a6ac35f0e40beb2b31d25db7ca5fa8c323137f48cdd08d97 |
| gen-plan/PROMPT-MAITRE-GEN-PLAN-v3.16.0.md | 9baf0a2f10b4e0bf07d469ade7b9a23917974f3fb2b1d5c922e04787cf696aec |
| gen-plan/PROMPT-MAITRE-GEN-PLAN-v3.17.0.md | 1188c0ea067de8fbaa6e420268464f021014948a2cecfa1cb8ebdb1300d3b692 |
| gen-plan/PROMPT-MAITRE-GEN-PLAN-v3.17.1.md | 31139a0738dcdc4faf513a28626d60a789dd2db88493e5931ccc99e645cda44d |
| gen-plan/PROMPT-MAITRE-GEN-PLAN-v3.17.2.md | 45f7e71989f44b85530a689580b969c78b6b33d009d9ab5e910c839f86d5dbe6 |
| gen-plan/PROMPT-MAITRE-GEN-PLAN-v3.18.0.md | 65b68b2d7f423e280fa6353dd375e6d8b512043299166491a3cbbf8d44d32cc9 |
| gen-plan/PROMPT-MAITRE-GEN-PLAN-v3.19.0.md | df6a59c04d02bc932ceb2d9bac48629ea073f8ca788df2e3af5fbf3a1db5103b |
| gen-plan/PROMPT-MAITRE-GEN-PLAN-v3.21.0.md | 0eab284a6c0a06d798856ff3300c09c6229ea898b19a55a503853e7a5fd64bec |
| gen-plan/PROMPT-MAITRE-GEN-PLAN-v3.22.0.md | 07118d824393b6464170f77669eabf5e262d2fbecd67fbe3ad136beab8300a4c |
| gen-plan/PROMPT-MAITRE-GEN-PLAN-v3.22.1.md | 45a01c3c90ec1eeb17bd602fa323b38c7e2c7804ec0796b5da539134959c0db5 |
| gen-plan/PROMPT-MAITRE-GEN-PLAN-v3.23.0.md | bba1b9c40dda47936fa9a1317897b99680c851f2cf4bf20e675a954da10e724b |
| gen-plan/PROMPT-MAITRE-GEN-PLAN-v3.23.1.md | 02002b98586fbe38b45a760748b94a226846da527264fa3331c9dd31984ba59c |
| gen-plan/PROMPT-MAITRE-GEN-PLAN-v3.23.2.md | 768e339840b7743b0d6f037b31b0c9687ecce4097e3a81e95115e8bc2b366bb4 |
| gen-plan/PROMPT-MAITRE-GEN-PLAN-v3.24.0.md | 31ed1a5250fbadcdf91ee4fedd911439c1de4282d7a1104e850a1e57004f241a |
| gen-plan/PROMPT-MAITRE-GEN-PLAN-v3.25.0.md | cc6cdcdf8cb89bd6da03552dc7e57d0b8c8d1681ec957ce8fa315823c1e95197 |
| gen-plan/PROMPT-MAITRE-GEN-PLAN-v3.26.0.md | 8d2a0fef281e1677796f9086dfa2de1dd49bf5f7347d1011e82736568679e5fe |
| gen-plan/PROMPT-MAITRE-GEN-PLAN-v3.27.0.md | 3e95949d8508d365803b4a31e9ebe5179678744fc0efe25cb2e97700ed119c98 |
| gen-plan/PROMPT-MAITRE-GEN-PLAN-v3.28.0.md | df8d43c1a5cb1301310f357ac51f43b9bdb057d79d9236d6f7d3159a5bebdc42 |
| gen-plan/PROMPT-MAITRE-GEN-PLAN-v3.28.1.md | 8d4ae99fd2bd074487df8c648eefcbfc0a6a1f92cabf98b0832e8ca3e6f93501 |
| gen-plan/PROMPT-MAITRE-GEN-PLAN-v3.28.2.md | 5282084fc092b174c4f781846f0c88c3a284b9cc8dc28f203e7b9d1a2594b05f |
| gen-plan/PROMPT-MAITRE-GEN-PLAN-v3.29.0.md | 2a13f47de60e272f7de16a2b889f1aa17758b81ffa95212ac10cd876a478345f |
| gen-plan/PROMPT-MAITRE-GEN-PLAN-v3.30.0.md | 40baba35daab12f15d2d2cb92dbeeba1ae4884b3d38634810a4efdddf91cb375 |
| gen-plan/PROMPT-MAITRE-GEN-PLAN-v3.31.0.md | 16e8b913babce0c6ea261f19261800444e156423fd5531cbfb7947b4e77a7d23 |
| gen-plan/PROMPT-MAITRE-GEN-PLAN-v3.32.0.md | 109f7bfade2a63a6241e13e86b8dea2c7fedc0fd706269dfc1018798c1cd2fdd |
| gen-plan/PROMPT-MAITRE-GEN-PLAN-v3.33.0.md | a9999c7ab1f5da035bcd21bc19a68b9138b59521e88a3a6a916212d527419926 |
| gen-plan/PROMPT-MAITRE-GEN-PLAN-v3.33.1.md | 01a57da54b8d0ea81abd623d7cb08a19c8299dde53c5abb97524f2d2d927c5fb |
| gen-plan/PROMPT-MAITRE-GEN-PLAN-v3.34.0.md | ac9de1747cd99cd7908d381ad5c4932f078391a200858847371b2f0a434d64c4 |
| gen-plan/PROMPT-MAITRE-GEN-PLAN-v3.35.0.md | ff0e091e5f95e68374a2f0a0d71130fb213b84116d47397bc2ae3d6844ad3869 |
| gen-plan/PROMPT-MAITRE-GEN-PLAN-v3.35.1.md | 6f489242011d3c06f91f80c4b10288bff16b768bb9efe27b1572f27df3bb5305 |
| gen-plan/PROMPT-MAITRE-GEN-PLAN-v3.35.2.md | 7f3a2cbc44ee967107fcc5e8505f367d17c409a3d4960067d6ff9c0cf1f4ab17 |
| gen-plan/PROMPT-MAITRE-GEN-PLAN-v3.36.0.md | bab8777ccdce0a94b46c737e01ec2a0a97cab6d34f28f5ad2461ff6dcc4bcd4c |
| gen-plan/PROMPT-MAITRE-GEN-PLAN-v3.37.0.md | d002ba409ebc4890a3a54c2bfe82ce34efd9556d0bfc23ed1d228b6d8fa6707b |
| correct-work/PROMPT-MAITRE-CORRECT-WORK-v2.4.0.md | 16f82edb358ce36cfffbbfb9058ffda4d1d8a1e7d144791f11cbc82f67b60063 |
| correct-work/PROMPT-MAITRE-CORRECT-WORK-v2.5.0.md | 8dfc29a77633502609abc7a1d68a73cf53be40be7a7d5a6fd2670d1a40bfb8cf |
| correct-work/PROMPT-MAITRE-CORRECT-WORK-v2.5.1.md | 9b3fad20a188aeb95a21cf251fb71a36a9a4b038bbb8a1fff96599f4adfba0b5 |
| correct-work/PROMPT-MAITRE-CORRECT-WORK-v2.6.0.md | 45dfedb4812e74304310300947bfe2bca65b4da3f3c94c01d58c18b9a9c15209 |
| correct-work/PROMPT-MAITRE-CORRECT-WORK-v2.8.0.md | 6ab07329fb9a21ef10b755cf91c2efd2279c28dd9a229b906c7147e38cb16cbe |
