# Procédure de Synchronisation du Contexte Système

> **Version** : 1.5.11
> **Date** : 2026-11-09
> **Objet** : Maintenir la cohérence entre `PROMPT-MAITRE-SHARED.md` (source de vérité) et les blocs `## ⚙️ CONTEXTE SYSTÈME` embarqués dans les prompts maîtres.
> **Révision v1.5.11 (2026-11-09, resync d'état — couverture Task 84 [campagne tests chronologique 52/52 + inscription socle n°56 + gen-plan v3.42.0] — session web-ecef7f80, gen-plan NULL, directive 1a1bed51ccaf78f1)** : état du corpus recalibré SANS changement de procédure : **GEN-PLAN v3.42.0** (Task 84 G3 — INSCRIPTION SOCLE n°56 [pendance P1 Task 83 éteinte] : SHARED §7 [définition + registre] + gen-plan §1.6/§3 — PM v3.42.0 généré mécaniquement [delta verrouillé scripts/delta-genplan-v3420.json], v3.41.0 archivé R4 sceau f0a44d49…), **SHARED v1.7.37** (§7 n°56 + §6.1 recalibrés), **PM-INSTALL v1.9.14**, CORRECT-WORK v2.11.0, CLONE-CHAT v2.0.2, REFACTOR-GUARD v1.8.1, README corpus v2.1.22 ; **campagne tests $FACON2 chronologique Task 84 G2 : 52/52 PASS** (round 1 : 40/51 MESURÉS → 3 failles réelles corrigées [propagation §0 en retard 11 scripts + gabarit n°56 ; invariants périmés T4b/T6 task82-tests-conversions dynamisés KO-L003 ; ordre interne pipeline] + 7 calibrages harnais ; arbiters 5/5 ; parité zip 9c9237c0 ×2) ; **KB 55 entrées** (gen-plan v3.42.0 + n°56 mobilisation gen-plan §1.6/§3 DÉCLARÉE — arête bidirectionnelle complète, interactions STRICT 55/55 · 0 WARN) ; ULTRA régénéré SHA 2ed4ec470abc ×2 idempotent ; 9 citations vives disciplines recalées v3.42.0 ; **SKILL.md porteurs 120/120** (inchangé — blocs §0 à v1.7.37) ; **agents .agent 4** ; **scripts porteurs 200/200 MESURÉS** (motif canonique ⚙️ CONTEXTE SYSTÈME — **couverture TOTALE** : la campagne G2 a absorbé 11 scripts en attente [Tasks 78-82] + la cascade G3 ses 3 scripts propres [task84-socle-n56, task84-cascade-socle, task84-sweep-citations] — l'écart 191/196 v1.5.10 ÉTEINT) ; corpus 9 fichiers ; lignée Task 72→84 (gen-plan −71,2 % puis socle n°56, version-management −45,4 %, iphone19 −27,3 %, iphone18 −11,3 %, création n°56 Task 83, inscription socle Task 84).
> **Révision v1.5.10 (2026-11-09, resync d'état — couverture Task 83 [création discipline agent-engineering + PUSH chaîne] — session web-ecef7f80, gen-plan step, directive 1a1beaee032b5aa5)** : état du corpus recalibré SANS changement de procédure (SHARED inchangé v1.7.36) : **Task 83** — réinstallation post-coupure 54/54 (profil partiellement wiped — règle d'or n°9) + hygiène mode-bits 23 fichiers (100755→100644 byte-identique, arbre propre) + **PUSH Task 82 CLOSE 95fef2b** (délégation PAT explicite de la directive — fast-forward pur 5859566..95fef2b, zéro-persistance prouvée avant/après, E15 6ᵉ exposition — révocation/rotation recommandée) ; **CRÉATION discipline agent-engineering v1.0.0 (n°56)** — forme SKILL DISCIPLINE (motifs answer key D003), englobante ABE/AE/MASE (cadrer/router/outiller/veiller), 15,9 Kio / 4 080 #token INTERMÉDIAIRE, frontière R4 fleet-engineering explicite (routage vers détenteurs, zéro duplication de méthode) ; cascade KO-L004 locale : **KB 55 entrées** (entrée n°56 + 4 arêtes bidirectionnelles ajouts purs) + ECO_SKILLS integrity **114/114** (112→114, manifeste DUALS) + **ULTRA 13ᵉ voie** (routage agent-engineering n°56 — régénéré par générateur idempotent ×3, SHA 4276550e7756b0d5) + historiques-par-skill/agent-engineering.md CRÉÉ + projection hôte **55/55** (54→55, kb_eco_skills() dérivation dynamique) + parité zip hôte==dépôt cae9d8d118eda8a7 ×2 ; arbitres 5/5 (verify-cross 100,0 % · interactions STRICT 55/55 · doublons 0 · corpus PM 4/4 COHERENT) ; selftest harnais protocole-test 15/15 ×2 ; durées mesurées (integrity 0,05 s · verify-cross 0,03 s · interactions 0,14 s) ; **pendances structurées** : inscription socle SHARED §7 + gen-plan §1.6 de la n°56 (précédents v1.7.0 n°54 / Task 7-8 n°55 — tâche dédiée) + file re-curation P2-P4 (skill-creator → web-reader → cahier-des-charges → iphone17) + PUSH final Task 83 à la clôture du commit ; **SKILL.md porteurs 119→120** (agent-engineering) ; **agents .agent 4** (inchangé — correction du tableau hérité v1.5.9 : « 3 fichiers » omis lors de la mise à jour Task 82) ; **scripts porteurs 191/196 MESURÉS** (motif canonique ⚙️ CONTEXTE SYSTÈME — écart vs 189 v1.5.9 consigné : reprise de mesure au motif exact, les 2 scripts task82 non-porteurs confirmés inchangés) ; corpus 9 fichiers (ULTRA régénéré — SHA 4276550e…) ; lignée Task 72→83 (gen-plan −71,2 %, version-management −45,4 %, iphone19 −27,3 %, iphone18 −11,3 %, + création n°56).
> Historique intégral des révisions : `skills/@historique/historique-autres-elements.md` (section dédiée — compaction D6, 2026-12-30 ; les 2 dernières révisions demeurent ici).

## Contexte

Le bloc `## ⚙️ CONTEXTE SYSTÈME` présent dans chaque prompt maître actif est une **copie figée** des sections §0, §1.1 et §1.2 du fichier `PROMPT-MAITRE-SHARED.md` à la version courante du socle à chaque cascade de resynchronisation.

Si le SHARED évolue (nouvelles conventions, nouvelles variables, correction de règles), les blocs embarqués doivent être resynchronisés.

### État du corpus (mis à jour 2026-11-09 — v1.5.10 : resync d'état Task 83)

- **Corpus canonique `skills/@mon-ecosysteme/`** : l'invariant `CORPUS_ATTENDU` de `scripts/check-ecosysteme-integrity.py` fait foi (dérivation dynamique — KO-L003) ; dernier recalibrage : **9 fichiers** (4 PMs sources — GEN-PLAN v3.41.0, CORRECT-WORK v2.11.0, CLONE-CHAT v2.0.2, REFACTOR-GUARD v1.8.1 — + socle SHARED/INSTALL/ULTRA/README/SYNC-CONTEXT ; les PMs historiques sont archivés en `skills/@historique/prompts-maitres/` — historique : 21 @6ea0e0c, 22 @v3.17.1, 21 après fusion, 22 avec PM v3.17.2, 23 avec ultra-PM, 24 avec le clone -f, 26 avec la lignée CORRECT-WORK complétée, 27 après suppression d72226a, 8 après dédup Task 16, 8 avec GEN-PLAN v3.22.0 @v1.4.4, 9 avec REFACTOR-GUARD v1.8.1 + lignée Task 72→81 @v1.5.8).
- Dernier changement : resync d'état v1.5.10 — couverture Task 83 (création discipline agent-engineering v1.0.0 [n°56, englobante ABE/AE/MASE] + PUSH Task 82 CLOSE 95fef2b [délégation PAT explicite] + ULTRA 13ᵉ voie SHA 4276550e… + KB 55 entrées + integrity 114/114 + miroir hôte 55/55 + parité zip cae9d8d1…) ; l'état détaillé de la lignée Task 72→83 (re-curation progressive disclosure gen-plan −71,2 %, version-management −45,4 %, iphone19 −27,3 %, iphone18 −11,3 %, suite tests 3 familles, correctifs harnais v3 → v1.2.2, conversion knowledge-observer → agent autonome, création discipline n°56) est porté par le registre KB et les historiques par-skill — une information, une source (R4).
- **Une voie de diffusion byte-identique** (le corpus fait foi, sens de réplication corpus → archive) :
  1. **Archive** `download/mon-ecosysteme_archive.zip` — véhicule d'intégrité v2.2 (corpus byte-identique + extras sous `homologues/` uniquement).
- **Rappel anti-doublons (v2.2)** : aucun fichier du corpus `@mon-ecosysteme/` ne doit exister en copie dans `download/` — un fichier y résidant sous le même nom avec un contenu byte-identique est un doublon (critère « même nom, même contexte, idempotent ») ; vérification : `python3 scripts/task14-scan-doublons.py` (0 doublon attendu). Les artefacts de session NON corpus (clones, rapports, plans — noms distincts) restent légitimes dans `download/`.

## Fichiers concernés par la synchronisation

| # | Fichier | Niveau | Emplacement du bloc |
| :--- | :--- | :---: | :--- |
| 1 | `PROMPT-MAITRE-CLONE-CHAT-v2.0.0.md` | N1 | Après le frontmatter |
| 2 | `PROMPT-MAITRE-INSTALL-ECOSYSTEME.md` | N1 | Après le frontmatter |
| 3 | Tous les `SKILL.md` porteurs (120 fichiers de `skills/`) | N2 | §0 — Contexte Système |
| 4 | Tous les fichiers `.agent` (4 fichiers actifs) | N2 | Après le titre |
| 5 | Scripts `.py` porteurs du bloc en docstring (200 fichiers sur 200 dans `scripts/` — **couverture TOTALE** mesurée Task 84, écart 191/196 v1.5.10 éteint) | N3 | Docstring en en-tête |

> **Note N1 (v1.4.2, Task 16)** : les PMs GEN-PLAN v3.11.0 et CORRECT-WORK v2.5.1 (porteurs N1 d'époque) sont archivés en `skills/@historique/prompts-maitres/` — byte-identité historique assumée (R2), non-cibles de resynchronisation. `scripts/sync-context-block.py` cible exactement les 2 fichiers du tableau (recalibré Task 16). Le PM CORRECT-WORK v2.7.0 porte le bloc figé hérité de v2.5.1 (reconstitution méthode B1) — non-cible (bloc gelé R2).
> **Rétro-compatibilité R2** : les versions antérieures (PM GEN-PLAN v3.6.1 → v3.19.0, PM CORRECT-WORK v2.4.0 → v2.6.0) sont archivées en `skills/@historique/prompts-maitres/` — byte-identité historique assumée (§11b) — elles ne sont PAS des cibles de resynchronisation. Les PMs CORRECT-WORK v2.6.0/v2.7.0 (reconstitués Task 16, méthode B1) portent le bloc figé hérité byte-identique de v2.5.1 — mêmes statut et traitement (non-cibles, bloc gelé R2, divergence documentée au §7 de chaque PM).

## Procédure étape par étape

### Étape 1 : Modifier la source de vérité
Éditer `PROMPT-MAITRE-SHARED.md` avec les nouvelles informations.

### Étape 2 : Incrémenter la version
Mettre à jour le champ `Version` dans l'en-tête du SHARED.
Exemple : `v1.5.2` → `v1.6.0` (si nouvelle convention), `v1.5.3` (si correction mineure).

### Étape 3 : Exécuter les scripts de synchronisation
```bash
python scripts/sync-context-block.py --level all   # bloc figé N1 (2 porteurs vivants)
python scripts/propagate-context.py                # N2 skills + N3 scripts
```

### Étape 4 : Resceller l'archive (unique voie de diffusion)
```bash
python3 scripts/task14-scan-doublons.py   # garde anti-doublons download/ (0 attendu)
```
Puis régénérer l'archive dès que le corpus lui-même a changé (round-trip v2.2 vérifié par l'arbitre integrity).

### Étape 5 : Vérifier
```bash
python scripts/verify-cross.py --check-context     # cohérence des blocs embarqués
python scripts/check-ecosysteme-integrity.py       # corpus 21 + miroir + canal + archive
python scripts/test-coherence-interactions.py      # cohérence inter-fichiers
```

### Étape 6 : Commit
```bash
git add .
git commit -m "chore(shared): synchronisation Contexte Système v[X.Y.Z]"
git push origin main
```

## Fréquence recommandée

- **À chaque modification du SHARED** : Synchronisation immédiate requise.
- **À chaque changement du corpus** (ajout/retrait de fichier, montée de version) : recalibrage L004 des arbitres (`CORPUS_ATTENDU`, garde anti-doublons) + mise à jour de la présente section « État du corpus ».
- **Audit trimestriel** : Vérifier que les blocs embarqués correspondent toujours à la version courante du SHARED.

## Commandes rapides

```bash
# Synchroniser uniquement les prompts maîtres (Niveau 1)
python scripts/sync-context-block.py --level all   # 2 porteurs vivants (Task 16)

# Synchroniser uniquement les skills (Niveau 2)
python scripts/propagate-context.py

# Garde anti-doublons du canal download/ (décision v2.2 — 0 doublon attendu)
python3 scripts/task14-scan-doublons.py
```

## En cas de conflit

Si la synchronisation automatique échoue :
1. Identifier le fichier problématique
2. Supprimer manuellement l'ancien bloc Contexte Système
3. Réexécuter le script de synchronisation
4. Vérifier avec `verify-cross.py`
5. Si le miroir diverge du corpus : `python scripts/restore-miroir.py` (sens corpus → miroir fait foi, invariant SHARED §1.2)
