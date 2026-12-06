# Analyse gen-plan — Optimisation des coûts en tokens

> Projet : éliminer les redondances inutiles et coûteuses en tokens, en particulier tout ce qui concerne la réinstallation de l'écosystème.
> Méthode : gen-plan v3.49.0 (mode step), disciplines context-engineering (curation, budget d'attention) + harness-engineering (gardes) + loop-engineering (critères d'arrêt).
> Périmètre : PROPOSITIONS — aucune forme installée modifiée (R2). L'application éventuelle relève du propriétaire (règle d'or n°4 : publication jamais par l'agent).
> Date : 2026-12-05 · Constats mesurés sur le disque (KO-L003) : `wc -c` + grille-token.md.

---

## §1 — Constat chiffré : où partent les tokens

| Élément | Taille réelle | Coût en tokens | Fréquence de lecture | Verdict |
|---|---|---|---|---|
| `gen-plan/SKILL.md` | 46 841 octets | ≈ 11 700 | À CHAQUE invocation gen-plan | **Limite auto-déclarée « < 30 Kio » (§2.2) dépassée de +52 %** |
| PM-INSTALL (PROMPT-MAITRE-INSTALL-ECOSYSTEME.md) | 67 352 octets | ≈ 16 800 | À chaque réinstallation dirigée | Étape 0 du pipeline : + lecture PM-SHARED (58 292 octets, ≈ 14 600) |
| PM GEN-PLAN v3.49.0 | 238 304 octets | ≈ 59 600 | Usage externe uniquement (KO-L004 : dérivé mécanique) | Hors coût de session — aucun soin à prévoir |
| `gen-plan/references/` (14 fichiers) | 181 683 octets | ≈ 45 400 | À la demande (progressive disclosure R1) | Conforme — pas de lecture intégrale par défaut |
| Garde É1-INSTALL (`ensure-installed.py --check`) | sortie JSON ≈ 150 tokens | < 1 s | À chaque invocation (v3.49.0) | Conforme — pas chère, auto-réparante (INSTALLE-REPARÉ, rc=0) |

**La preuve chiffrée du gaspillage est déjà dans l'écosystème** : `references/grille-token.md`, historique de calibration, ligne 12 :

| Exécution | Date | Type tâche | #token estimé | #token réel | Écart |
|---|---|---|---|---|---|
| 12 | 2026-10-25 | Audit écosystème complet (profil frais local) | 12 200 | ≈ 52 000 | **×3-4 (326 %)** — recalibration complète |

Une session qui commence par « installe mon écosystème personnel… » paie : lecture PM-INSTALL (≈ 16 800) + lecture PM-SHARED (≈ 14 600) + exécution du pipeline en 11 étapes (clone, sync union 58 SHA, certification 6 arbitres) + re-génération du plan — soit **de l'ordre de 50 000 tokens réels, alors même que l'écosystème est déjà présent et certifié** (garde rc=0, verdict INSTALLE-REPARÉ constaté ce jour sur ce profil).

---

## §2 — Cinq causes racines

**C1 — Les prompts génériques ordonnent une INSTALLATION au lieu d'appeler la GARDE.**
Les prompts /2, /3, /4 et /5 commencent tous par « installe mon écosystème personnel… grâce à mon fichier <URL> ». Or gen-plan v3.49.0 contient DÉJÀ le bon mécanisme : É1-INSTALL (garde à toute invocation, `ensure-installed.py --check`, rc=0 → no-op, réinstallation de fermeture MINIMALE seulement si rc≠0, verdict INSTALLE-POUR-PLAN). La directive verbatim du propriétaire (prioritaire) court-circuite cette garde et force le pipeline complet. C'est la cause n°1, de loin la plus coûteuse (~50 000 tokens/session évitables).

**C2 — URLs blob au lieu d'URLs raw.**
Les prompts donnent des URLs `github.com/.../blob/<sha>/...` (page HTML). L'agent tente d'abord la page HTML (WebFetch), constate l'échec ou le wrapper, convertit en `raw.githubusercontent.com`, puis refetch. 1 à 3 tours perdus à chaque session — tokens + latence.

**C3 — Le corps de gen-plan/SKILL.md dépasse sa propre limite.**
La structure §2.2 déclare « SKILL.md # < 30 Kio — progressive disclosure » ; le fichier réel fait 46 841 octets (+52 %). Le surpoids vient de l'historique inliné : §5.6 journal des versions (entrée v3.49.0 intégrale : ≈ 660 tokens), citations verbatim des directives propriétaire dans §1.16/§1.18, description frontmatter très longue. Ce poids est payé à CHAQUE invocation.

**C4 — Double chemin garde/pipeline.**
Le prompt ordonne l'installation, PUIS gen-plan exécute É1-INSTALL : les deux se chevauchent (installation dirigée + garde + re-scan post-installation). Redondance structurelle.

**C5 — Sémantique creuse et imbrications.**
« en tant que mon écosystème personnel sur mon profil local » (répété dans chaque prompt, déjà défini par le PM-INSTALL), « de façon cohérente, optimisée et fonctionnelle » répété 2-3 fois (alors que l'alias $FACON existe nativement, glossaire §A), imbrications de blocs cités à 3 niveaux, double invocation de gen-plan (« prends en compte mon skill gen-plan… pour générer le plan » ET « gen-plan (step) : {…} »), « fraichement installé » (faux dès la deuxième session — pousse l'agent à croire qu'une installation vient d'avoir lieu).

---

## §3 — Propositions (P1-P8), conformité R2/R4/KO-L004

### P1 — Basculer les prompts génériques sur la garde É1-INSTALL (gain majeur : ~50 000 → ~200 tokens/session)
- **Constat** : C1 + C4.
- **Proposition** : réécrire les prompts /1-/5 (voir livrable associé `PROMPTS-GENERIQUES-OPTIMISES.md`) : « garde É1-INSTALL (réinstalle via le PM INSTALL seulement si rc≠0 — jamais sinon) » au lieu de « installe mon écosystème personnel ».
- **Garde de défense en profondeur** : ajouter en TÊTE du PM-INSTALL un avertissement fast-path : « Toute exécution de ce pipeline commence OBLIGATOIREMENT par `ensure-installed.py --check` ; rc=0 → NO-OP immédiat, ne pas relire ce fichier au-delà du présent avertissement » — protège même contre une future directive d'installation abusive.
- **Conformité** : purement additif (R2), ne touche aucun déclencheur (§A inchangé).

### P2 — Ramener gen-plan/SKILL.md sous 30 Kio (gain ≈ 3 500-4 500 tokens à chaque invocation)
- **Constat** : C3.
- **Proposition** : (a) migrer l'entrée v3.49.0 du §5.6 vers `references/journal-versions.md` (qui existe déjà pour ça — garder 1 ligne résumé) ; (b) condenser §1.16/§1.18 : conserver la règle normative, archiver les citations verbatim des directives propriétaire (déjà consignées dans @historique et le worklog — R4, pas de perte) ; (c) condenser la description frontmatter (les détails de lignage appartiennent au journal).
- **Conformité** : refactoring documentaire — verdicts d'arbitres inchangés (R2), pas de section supprimée (R6 fusion), cascade KO-L004 à la montée de version suivante si appliqué.

### P3 — Mode silencieux de la garde (gain ≈ 140 tokens/invocation)
- **Proposition** : `ensure-installed.py --check --quiet` : sortie réduite à `rc` + verdict (`INSTALLE`, `INSTALLE-REPARÉ`) — le JSON complet (≈ 150 tokens) reste disponible sans `--quiet`. Script Python stdlib (N3), idempotent.
- **Conformité** : addition pure.

### P4 — Sortie rapide « déjà-normalisé » du PROMPT-GATEWAY (gain ≈ 500-1 500 tokens sur les demandes structurées)
- **Constat** : É1-PROMPT-GATEWAY (v3.46.0) réécrit les demandes complexes AVANT E1 ; or les prompts génériques réécrits (format `gen-plan (step) : {…}`) suivent DÉJÀ la grammaire du §A.
- **Proposition** : si le prompt matche la grammaire de déclencheur §A (mode + bloc d'instructions), le gateway journalise « déjà-normalisé » et passe direct (phases C-D by-passées) — le by-pass existe déjà pour les demandes courtes ; l'étendre aux demandes structurées.
- **Conformité** : aligné sur l'existant (même mécanisme que le passage court/simple).

### P5 — Rendre le coût VISIBLE dans la grille #token (E4)
- **Constat** : la grille ne distingue pas « reprise de session avec garde OK » de « réinstallation dirigée » ; la ligne 12 (×3-4) a été recalibrée mais la leçon n'est pas actionnable côté planification.
- **Proposition** : deux lignes explicites : `reprise de session (garde rc=0) : 300-800 #token` ; `réinstallation dirigée (pipeline complet) : ≈ 50 000 #token (profil frais local ×3-4)`. E4 estimera alors honnêtement, et E6 (profils) pourra signaler la réinstallation comme dépassement de budget.
- **Conformité** : addition à `references/grille-token.md` (table de contingences).

### P6 — Nettoyer le PM-INSTALL (gain ≈ 4 000-5 000 tokens quand le pipeline DOIT être exécuté)
- **Constat** : le fichier contient des doublons structurels : deux sections §0 (« Règle zéro (Contexte commun) » ligne 16 et « Objet et règle zéro » ligne 54) et deux sections §1 (« Conventions écosystème » et « Pourquoi cet ordre ») ; notes historiques longues (décisions D006-D010, traces) à la suite des tables d'exécution.
- **Proposition** : fusionner les doublons (R4), déplacer les notes de lignage vers l'historique §7 (déjà prévu pour), viser < 40 Kio, en tête le fast-path de P1.
- **Conformité** : refactoring documentaire R2/R6 ; l'invariant CORPUS_ATTENDU du checker devra être recalibré à la montée de version (KO-L003 : invariants dynamisés, pas figés).

### P7 — Marqueur de session consultable en une lecture
- **Constat** : la preuve d'installation (bootstrap-ecosysteme-rapport.json, SHA tête, verdict certification) existe déjà, mais la réponse à « l'écosystème est-il à jour ? » exige aujourd'hui la garde complète (scan 58 entrées).
- **Proposition** : consolider un marqueur `verdict-installation.json` (date, SHA tête dépôt, SHA tête profil, verdict, empreinte certification) écrit à chaque certification, lu en ~30 tokens par la garde pour répondre sans re-scan quand les SHA concordent ; le scan complet reste la voie de divergence.
- **Conformité** : addition pure ; ne remplace AUCUNE preuve (la certification ×2 demeure la norme de preuve — frontière R2-CACHE correct-work §1.4bis respectée : un verdict figé n'est jamais une preuve en soi, seulement un raccourci de garde).

### P8 — Graver le point d'entrée unique d'installation
- **Constat** : v3.49.0 rend É1-INSTALL obligatoire à toute invocation, mais rien n'interdit explicitement d'exécuter le pipeline PM-INSTALL en direct sur directive — c'est exactement ce que les anciens prompts faisaient.
- **Proposition** : une phrase normative dans SHARED (§1.2/§3.2) et le PM-INSTALL : « toute demande d'installation de l'écosystème passe par la garde É1-INSTALL ; le pipeline PM-INSTALL ne s'exécute JAMAIS en direct sans verdict de garde rc≠0 ».
- **Conformité** : cohérent avec la règle d'or n°9 (voie complète seulement si absent/endommagé) et la précision trace 1a21e38435b96641 (fermeture MINIMALE sinon).

---

## §4 — Priorisation

| Priorité | Action | Gain | Effort | Cascade |
|---|---|---|---|---|
| 1 (immédiat, zéro risque) | P1 côté prompts : adopter les prompts optimisés | ~50 000 tokens/session | Coller les nouveaux prompts | Aucune (usage) |
| 2 | P3 + P4 + P5 | ~2 000 tokens/invocation + lisibilité E4 | Petits scripts/tables locaux | Montée PATCH gen-plan (3.49.1) |
| 3 | P2 + P6 | ~7 500-9 000 tokens (invocation + exécutions pipeline) | Refactoring documentaire + recalibrage invariants | Montée MINOR + KO-L004 (PM régénérés, archive R4) |
| 4 | P7 + P8 + fast-path PM-INSTALL | Défense en profondeur | Scripts + SHARED | Montée MINOR + cascade |

## §5 — Non-régression : ce qu'il ne faut PAS toucher

- Les déclencheurs verbatim du §A (règle d'or n°3 et contrats de mode) — les prompts optimisés les réutilisent à l'identique.
- Les preuves d'idempotence ×2 et le verdict producteur (frontière R2-CACHE — un verdict figé n'est jamais une preuve).
- La cascade KO-L004 : toute montée de version effective des skills → recalibrage des outils dépendants + régénération mécanique des PM + archive @historique (R4).
- La publication : toute application de P2-P8 se fait sur validation du propriétaire, jamais poussée par l'agent (règle d'or n°4, KO-L009).
