# Plan d'actions — Task 119 : vérification de l'effet réel d'économie de #token (mesure après modifications P2–P8)

**Horodatage E7-DISP** : 2026-12-06T07:49:51Z — verdict E8 en fin de chaîne.

## Contexte (dérivation disque, KO-L003 — mémoire supposée interdite)
- Garde É1-INSTALL exécutée en tête : `ensure-installed.py --check` **rc=0, INSTALLE** — 0 réinstallation PM INSTALL /1 (règle « jamais sinon »).
- Demande : « faire des tests sur les éléments testés dans la requête précédente afin de vérifier si l'économie en consommation de #token est vraiment effective après ces modifications » — angle non couvert par les harnais task117/task118 (qui ont mesuré des octets et latences, mais pas de **voie de consommation de tokens end-to-end**).
- Découverte clé (disque) : le contenu PRÉ-P2-P8 réel est récupérable depuis le miroir `KNOWLEDGE-repo` @ bd988fbc — SKILL.md v3.49.0 = 46 841 o (SHA `6f906126…` = golden master `scripts/golden-master-p2p8/avant-sha.txt` vérifié) ; PM-INSTALL v1.10.9 = 67 352 o → **mesure sur contenu réel, pas seulement des tailles documentées**.
- Formes courantes mesurées : SKILL.md 30 613 o · PM-INSTALL 40 810 o · SHARED 59 959 o · garde `--quiet` = 24 o sortis (`{"verdict": "INSTALLE"}`) · `--marqueur` = 327 o · `--check` = 347 o · verdict-installation.json = 681 o.
- Méthode d'estimation : **tokens = octets // 4** (méthode du harnais task117 P2, cohérence avant/après — même langue des deux côtés).

## Économies revendiquées à vérifier (source : rapport-application-p2p8.md + worklog + contingences P5)
1. SKILL.md condensé : −34,6 % (46 841 → 30 610/30 613 o).
2. PM-INSTALL condensé + fast-path P1+P8 en tête : −39,4 % (67 352 → 40 810 o) + lecture courte stoppée au fast-path.
3. Garde `--quiet` : sortie ~30 tokens (P3).
4. Contingence reprise de session 300–800 #token vs réinstallation ≈ 50 000 (grille-token.md P5).
5. Disclosure à la demande : tables intégrales déplacées R4 vers references/ (grille-token, protocoles-detailles, journal-versions) — non chargées au chargement de base.

## Groupe 0 — Golden master avant (R2)
- SHA-256 des cibles mesurées (lecture seule) : SKILL.md, PM-INSTALL, SHARED, grille-token.md, protocoles-detailles.md, journal-versions.md, ensure-installed.py, verdict-installation.json → `scripts/golden-master-task119/avant-sha.txt`.

## Groupe 1 — Génère : harnais de mesure tokens (addition pure, B1)
- Nouveau `scripts/task119-verif-economie-tokens.py` (stdlib, ×2 idempotent) — contrôles :
  - (F) garde ×3 modes rc=0 ; formes v3.50.0 présentes ; baseline pré-P2-P8 du miroir SHA-vérifiée ;
    baselines documentées ≥ 2 sources ; contingences P5 présentes ; pointeurs disclosure présents ; fast-path en tête PM-INSTALL.
  - (M) économie SKILL.md ≥ 30 % (revendiqué −34,6 %) ; économie PM-INSTALL ≥ 30 % (revendiqué −39,4 %) ;
    fast-path : économie lecture courte vs lecture complète ≥ 85 % ; garde `--quiet` ≤ 30 tokens ;
    voie de reprise mesurable ≤ 800 tokens (plafond P5) ; ratio réinstallation/reprise ≥ ×60 ;
    disclosure : charge à la demande quantifiée.
  - (R2) 0 mutation des cibles mesurées (SHA avant = après).
- Vérité du contenu « avant » : `git show bd988fbc:…` (miroir), jamais mémoire supposée.

## Groupe 2 — Test ×2 + corrections
- Re-jeu ×2 idempotent ; tout FAIL → correction FAIL-CLOSE §1.18 (journalisation journal-fails.md) puis re-verdict honnête ; aucune latence hors seuil attendue (mesures fichiers).

## Groupe 3 — Clôture + correct-work EN FIN
- Rapport `download/rapport-task119-verif-economie-tokens.json` ; entrée worklog ; SHA après → preuve de non-régression.
- **correct-work (projet) EN FIN de chaîne** : `scripts/verifier-cw-task117.py` rc=0 ×2 (17 contrôles).

## Answer key mécanique (décisions critère/vérification)
| # | Décision | Critère | Vérification |
|---|---|---|---|
| D1 | Mesure sur contenu réel (miroir bd988fbc SHA-vérifié), jamais mémoire supposée | SHA baseline = golden master `6f906126…` | harnais F3 |
| D2 | Méthode tokens = octets // 4 (cohérente avant/après, harnais task117 P2) | méthode appliquée aux deux côtés | harnais M1/M2 |
| D3 | Économie « vraiment effective » = mesurée > 0 ET ≥ seuil revendiqué | gain SKILL.md et PM-INSTALL ≥ 30 % ; fast-path ≥ 85 % | harnais M1-M3 |
| D4 | Reprise vs réinstallation : plafond P5 respecté mesuré | reprise ≤ 800 tokens ; ratio ≥ ×60 | harnais M5/M6 |
| D5 | 0 régression (R2) — les mesures ne mutent aucune cible | SHA avant = après ×2 | golden master G0/G3 |
