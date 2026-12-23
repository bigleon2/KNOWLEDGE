# Rapport Task 42 / suite 208 — Règles d'écriture KPS + chronométrage Méthodes dans le design des standards finaux générés par le full stack

- **Session / chat** : web-92d3e6e0 · 257990c2 — **Date** : 2026-12-23 (Europe/Paris)
- **Directive propriétaire** (gen-plan mode STEP, trace suite 208) : validation « Méthodes » de la fiche — CYCLE TOTAL **38 min**, TAKT TIME **75 min** — + règles d'écriture des standards « KPS » finaux générés par le full stack : (1) « clé dynamométrique » → « CLE_DYN », format `CLE_DYN -D<douille>|-F<fourche> - <couple Nm> (<mini> ~ <maxi> Nm)` tolérance ±10 %, couples écrits en couleur (rouge=71, vert=94, bleu=248 → **#475EF8**) ; (2) « kaku » toujours en MAJUSCULES et de la couleur de son KAKU (« KAKU S » en rouge).
- **Plan scellé E8 PASS (5/5)** : download/plan-task42-regles-ecriture-kps.md (answer key D001-D006).

## D002 — Chronométrage Méthodes intégré

- Schéma : `Standard.cycleTotal` (s) ajouté (nullable — jauge masquée si absent, aucune valeur fabriquée) + `Etape.cleDynJson` (structure libre `{type:"D"|"F", taille, coupleNm}`).
- Seed : `taktTime: 4500` (75 min) · `cycleTotal: 2280` (38 min) — **chronométrages validés service Méthodes** ; décompositions par étape (somme 144 s) conservées comme valeurs de démonstration parentes (tracées en `notes`).
- Charge Cycle/Takt recalculée : `chargeCycleTakt` (miroir client/serveur, 1 décimale) → **50,7 %** (2280/4500).
- Sérialiseur + exports : `cycleTotal`, `chargeCycleTakt`, `reglesEcriture` (le standard généré porte ses règles) ; markdown affiche « Takt Time : 75 min (4500 s) » · « CYCLE TOTAL : 38 min (2280 s) » · « Charge Cycle/Takt : 50,7 % ».
- Preuve : prisma db push rc=0 · tests verts (4500/2280/50.7 — tests 26 et 6 du harnais).

## D003 — Règles d'écriture clés dynamométriques DANS le full stack

- Module `regles-ecriture` (**miroir byte-identique** serveur `server/src/regles-ecriture.ts` ↔ client `client/src/lib/regles-ecriture.ts`, test miroir dédié) : `formatCleDyn` tolérance ±10 % décimales françaises ; `COUPLE_COULEUR = {rouge:71, vert:94, bleu:248}` → `#475EF8` ; `KAKU_COULEURS = {S: rouge}` ; `fmtDuree` (4500 s → « 75 min », 2280 s → « 38 min »).
- `normaliserCleDyn` (regex `cl[ée] dynam(ométrique|o)` → « CLE_DYN ») appliqué : seed (étapes 1/5, `outilControle`, `equipement`) + **parseur** (formats texte/CSV/JSON) + exports markdown.
- Notation appliquée (segment D/F omis — **réserve tracée 0 invention** : la source MO-MF-013-F ne documente ni le type ni la dimension de la clé) :
  - étape 1 : « Visseuse 12V puis **CLE_DYN - 13 Nm (11,7 ~ 14,3 Nm)** » (±10 % de la cible 13 Nm) ;
  - étape 5 : « **CLE_DYN - 10 Nm (9 ~ 11 Nm)** » (±10 % de la cible 10 Nm — plage identique à la source 9~11 Nm) ;
  - plages sources 12~13,5 Nm / 9~11 Nm conservées en traçabilité `pointsAttention`.
- Test unitaire : exemple DIRECTIVE `formatCleDyn(D,32,88)` = « CLE_DYN -D32 - 88 Nm (79,2 ~ 96,8 Nm) » + cas F27/45 → « CLE_DYN -F27 - 45 Nm (40,5 ~ 49,5 Nm) » — PASS.
- Chaîne S1-S7 en direct sur l'API réelle : zéro « dynamom… » dans le standard généré (parse, fiche, exports) — PASS.

## D004 — Règle KAKU

- Seed (`verificateur2` + `signatairesJson`) : « Quality control **(KAKU S)** » — zéro « kaku » bas-de-casse dans tout standard généré (verdict `standard-sans-kaku-minuscule` OK).
- Rendu : « KAKU S » en **rouge** (couleur de son KAKU) — fiche v2 (span `.kaku` #FF0000) + client React (composant `TexteKps`, couleur `KAKU_COULEURS["S"]`).
- Preuve pixel (pdftoppm + échantillonnage) : page 1 = **19 px rouge** détectés (signature Vérificateur 2), page 2 = 0 px rouge — distribution conforme au design.

## D005 — Fiche KPS FINALE v2 régénérée VIA le full stack

- Chaîne API S1-S7 (`scripts/task42-conversion-kps-fullstack.sh`) sur l'API réelle (tsx :3001, base db/custom.db) : santé 200 · upload photo réelle (sha256 3d4d5109847d…, dédup SHA-256 honnête 200) · parse texte dérivé photo 7/5 · démo/reset idempotent count=1 ×2 · fiche audit 100 % · KPI 4500/2280/50,7 · règles CLE_DYN/KAKU · fidélité photo (approbateur Fabien BERNAERT · annotation manuscrite ④ CLAMP → 3J09900182 · ⑤ JOINT) · exports md+json régénérés — **32/32 verdicts OK, re-jeu ×2 rc=0, échecs=0**.
- Renderer dédié `scripts/task42-build-fiche-v2.py` : template parent (task10-build-fiche.py, segments de génération réutilisés verbatim via exec) + diffs chirurgicaux tracés (KPI Méthodes, jauge 50,7 %, classes `.couple`/`.kaku`, note Méthodes, polices **embarquées base64** — 13 woff2 Inter/JetBrains inline, HTML autonome zéro réseau). Données exclusivement de l'export JSON du full stack. Auto-contrôles **8/8 PASS ×2**.
- QA PDF : poster_validate check-html **0 erreur, 0 avertissement** · pdf_qa (créative) **PASS intégral** (9/9, métadonnées Author Z.ai comme la parente) · géométrie 841,92×595,92 pt ×2 pages (gabarit parent A4 paysage) · propreté texte (aucun « 144 s » résiduel de l'ancien standard).
- Trim déterministe de la page blanche traînante (`scripts/task42-post-trim.py`) : cause racine documentée — avec polices inline, Paged.js fragmente avec les métriques réelles d'Inter et émet une 3ᵉ page **strictement vide** (0 % d'encre, aucun texte — les .sheet sont à hauteur fixe overflow:hidden) ; la page est retirée APRÈS vérification mécanique (texte vide + 0 % d'encre + géométrie des pages conservées), trim idempotent (no-op sur PDF 2 pages).
- Preuve pixel couleurs : couples **#475EF8 → 44 px page 2** (zéro page 1), KAKU rouge page 1 uniquement — conforme au design.
- Faits-clés du texte extrait : TAKT TIME 75 min · CYCLE TOTAL 38 min · 50,7 % · CLE_DYN ét.1/ét.5 · KAKU S · Fabien BERNAERT · « 38 min / 75 min » (2 artefacts de lecture de wrap/uppercase nivelés — même classe que les 4 artefacts de la parente).
- Livrable : download/conversion-kps-fullstack/fiche-kps-standardized-work-TA-S-3055-020-v2-regles-ecriture-20261223.pdf (2 pages) + jumeau HTML autonome.

## Tests

- **Vitest : 34/34 PASS** (×2 re-jeux) — 23 API (contrats inchangés, seed nouveau 4500/2280) + 3 audit (test 26 étendu : 4500/2280/50,7 + zéro dynamom/kaku bas-de-casse) + 2 miroirs (kpsAudit + **regles-ecriture**) + 6 règles d'écriture (directive).
- TypeScript : `tsc --noEmit` OK serveur + client.
- Chaîne API S1-S7 directe : 32/32 ×2 rc=0.

## Livrables

- download/conversion-kps-fullstack/ : fiche v2 PDF + HTML autonome (polices base64), exports fiche-kps-TA-S-3055-020-rev-D.{md,json} régénérés (portent cycleTotal 4500/2280 + CLE_DYN + KAKU S), parse-photo-non-kps.json (CLE_DYN au parse), img/ (7 crops source inchangés).
- download/kps-converter-v2-regles-ecriture-20261223.zip : full stack v2 complet (62 fichiers, 0 node_modules).
- Scripts rejouables : task42-conversion-kps-fullstack.sh · task42-build-fiche-v2.py · task42-post-trim.py.

## Réserves tracées (0 invention)

- Segment D/F de la CLE_DYN omis tant que la dimension douille/fourche n'est pas documentée par le service Méthodes (source muette) — plages sources conservées en traçabilité pointsAttention.
- Décompositions de temps par étape (somme 144 s) : valeurs de démonstration parentes, chronométrages terrain requis — le CYCLE TOTAL validé (2280 s) est porté par Standard.cycleTotal, séparé de la décomposition.
- Interprétation couleur tracée : canaux RGB explicites de la directive (71/94/248 = #475EF8) retenus ; teinte/saturation/lumière (155/222/150) = métadonnées du sélecteur d'origine, constantes paramétrables dans le module.

## Pendances propriétaire-seul reconduites (aucune action inventée)

- RÉVOCATION PAT (exposé 3 fois dans les directives — rotation recommandée).
- Lien de partage de discussion (substituts = clones download/).
- PUSH : NON demandé par la présente directive — aucun exécuté.

## Itération suite 209 (directive 2026-12-23 : itérer sur la fiche — D/F si documenté par Méthodes — PUSH · correct-work (projet) · clone-chat ALL)

- **Vérification D/F (conditionnelle)** : lecture directe de la photo source MO-MF-013-F (colonnes Équipement et Outil et outil à utiliser) + oracle d'extraction parent + PDFs parent — **la dimension D/F de la clé dynamométrique n'est PAS documentée** par le service Méthodes sur la source : op 1 = Équipement « Visseuse 12V » / Outil « Clé dynamométrique » (sans mention D/F), op 2 et 4 = « Douille ø 7 » porte sur la **visseuse** (outil de contrôle de la visseuse marquage jaune), op 5 = « clé dynamo » (sans mention D/F). **Verdict : 0 invention — segment D/F maintenu omis**, trace de vérification datée 23/12/2026 portée dans le seed (pointsAttention ét. 1 et 5).
- **Itération fidélité effective** : l'annotation manuscrite op 2 de la photo lit « ④ CLAMP → **3J09900482** » (confirmée au zoom ×2, concordante avec l'oracle d'extraction parent) alors que la fiche portait « 3J09900182 » — erreur de transcription Task 40 corrigée de bout en bout : seed.ts → api.test.ts → chaîne S1-S7 (parse + verdict) → exports régénérés.
- **Re-jeux** : vitest **34/34 PASS** (1 échec en vol corrigé : la trace D/F contenait « dynamométrique », interdit par la règle d'audit zéro-dynamom — réécrite avec la graphie standard « CLE_DYN ») · chaîne S1-S7 **31/31 verdicts OK ×2 rc=0** · renderer 8/8 PASS · poster_validate 0 erreur · pdf_qa (créative) PASS · trim page blanche 3→2 pages · géométrie 841,92×595,92 pt ×2.
- Livrables régénérés (mêmes noms canoniques) : fiche v2 PDF + HTML, exports rev-D md/json, parse-photo-non-kps.json, zip full stack v2 (62 entrées, 0 node_modules) — contenu mis à jour, miroirs dépôt re-synchronisés.
