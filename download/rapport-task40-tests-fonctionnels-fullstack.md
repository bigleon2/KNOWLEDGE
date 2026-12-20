# Rapport Task 40 — tests fonctionnels cohérents avec la photo source → full stack corrigé, fonctionnel et optimisé

- **Session / chat** : web-92d3e6e0 · 257990c2 — **Date** : 2026-12-20 (Europe/Paris)
- **Directive propriétaire** (traces 1a28d668b6fbdcb9 + 1a292d0a9350c095) : « grâce à la photo que je viens de t'envoyer, fais des tests fonctionnels cohérents sur le full stack généré dans la discussion en cours dans l'objectif que tu me livre un full stack totalement corrigé, fonctionnel et optimisé » ; correct-work ; correct-work (projet) en fin de chaîne.
- **Plan E8-scellé AVANT exécution** : download/plan-task40-tests-fonctionnels-fullstack.md (answer key D001-D008, check_plan_protocol PASS 5/5 + re-validations)
- **Garde É1-INSTALL** : AMNESIE détectée (ensure-installed.py absent du profil) → repli bootstrap canonique PM-INSTALL §3.2-c → INSTALLE-REPARÉ rc=0 · certification ALL PASS 6/6 · aucune réinstallation sur rc=0.

## 1. Source de vérité — la photo envoyée par le propriétaire

`upload/réservoir standard_2.jpg` (2 397 513 octets) = **le document papier MO-MF-013-F « Assemblage Standard — Sous assemblage du tank fuel », TA-S-3055-020, rév. D**, page QA 6-425/430, Modèle S/P/H, cachet de réception rouge « 21 OCT. 2024 ».

Constat mécanique majeur (ancrage de tout le cycle de tests) : **la photo envoyée est byte-identique à la photo du document source déjà archivée dans le projet** `kps-converter/docs/source/standard-non-KPS-MO-MF-013-F.jpg` (sha256 `3d4d5109847d9f519c4ed9d83834699083e569edc0a6819eed70c02684e611df` — cmp silencieux). Le full stack a donc été testé contre SON document source exact, dans sa version la plus à jour (signatures datées + annotation manuscrite).

Faits extraits de la photo (utilisés comme oracle de fidélité) :

| Zone de la fiche | Faits vérifiables |
|---|---|
| Cartouche | Réf. MO-MF-013-F · Opération « Sous assemblage du tank fuel » · N° TA-S-3055-020 · Modèle S/P/H · Page QA 6-425/430 |
| Signataires (4 cases) | Rédacteur Maxence DEGROOTE (Floteur qualité, 23 SEP. 2024) · **Approbateur Fabien BERNAERT (Team leader, 23 SEP. 2024)** · Vérificateur 1 Camille DEBRUGNE (18 OCT. 2024) · Vérificateur 2 Kazumi D. FUKU… (21 OCT. 2024) |
| Révisions A-D | A 23/06/2022 Initialisation Bruno.W · B 10/01/2024 ECN 3597 · C 22/02/2024 Clarification suite défaut · D 23/09/2024 Ajout d'informations outillage |
| Nomenclature (7) | ① 3J070-1002- VALVE(COOLANT) ×1 · ② 3J099-2737-1 BOLT(EN 1665,M8-60,C8.8) ×3 · ③ 3J037-3096- HOSE ×1 · ④ 3J033-9475- CLAMP ×2 (ligne surlignée vert) · ⑤ 3S205-0552- JOINT PIPE ×2 · ⑥ 3J037-3093- HOSE ×1 · ⑦ 3J099-0000-3 SCREW M5 ×1 |
| Étapes 1-5 | Couples 12~13,5 Nm (13 Nm) et 9~11 Nm (10 Nm) · visseuse 12V / visseuse 12V marquage jaune puissance 20 (surlignée orange, ét. 2 et 4) / clé dynamo · douille ø 7 · clé dynamométrique · check sheet X en Pré. ×5 |
| Annotation manuscrite | Étape 2 : « ④ CLAMP **→ 3J09900182** » (ajout à la main, hors impression) |

## 2. G1 — environnement, build, suite existante

| Étape | Résultat |
|---|---|
| npm install racine + client + serveur | rc=0 (Node v24.23.0, npm 11.21.3) |
| `npx prisma db push` | rc=0 — base en sync, client généré |
| `npx tsx src/seed.ts` | rc=0 — TA-S-3055-020 rév. D, **count=1** (idempotence seed) |
| `npm run build` (client tsc -b + vite ; serveur tsc) | rc=0 — bundle client 165,66 Ko (gzip 52,83 Ko), 40 modules |
| Suite Vitest AVANT correctifs | **26/26 PASS** rc=0 (api 22 + audit 3 + miroir 1) |

## 3. G2 — fidélité photo : écarts détectés → correctifs appliqués (16 éditions chirurgicales count==1)

| Écart | Correctif appliqué |
|---|---|
| **E-a : champ Approbateur absent** (modèle, seed, API, exports, UI) alors que la fiche porte 4 cases signature | `approbateur String?` ajouté : schema.prisma → seed (« Fabien BERNAERT (Team leader) ») → Zod → serialiser → PUT → export JSON → export markdown (bloc signatures Rédacteur/Approbateur/Vérificateurs) → interface Standard (miroir kpsAudit serveur+client **byte-identique re-vérifié**) → UI VueKps (« Approuvé : … ») |
| **E-b : annotation manuscrite « ④ CLAMP → 3J09900182 » absente** du seed étape 2 | consignée dans pointsAttention de l'étape 2 (mention explicite « annotation manuscrite sur la source… hors impression » — fidélité sans invention) |
| **E-c : libellé étape 2 « ⑤ JOINT PIPE »** au lieu du littéral source « ⑤ JOINT » | texte étape 2 ramené au littéral (l'étape 4 était déjà littérale) |
| **BUG fonctionnel découvert par test** : `demo/reset` ne restaurait PAS les champs d'en-tête (upsert `update: {}` — seule la nomenclature/étapes étaient rejouées) | upsert `update:` porte désormais toutes les valeurs démo — reset réellement idempotent et restaurateur (count reste 1, relancer ×N ne duplique jamais) |
| **Test de fidélité dédié ajouté** (27ᵉ) | approbateur + annotation + libellé littéral vérifiés au GET après reset |

Après correctifs : `prisma db push` (colonne ajoutée) → build rc=0 → **27/27 PASS** (api 23 + audit 3 + miroir 1, miroir kpsAudit toujours byte-identique).

## 4. G2 — tests fonctionnels API en direct (scripts/task40-tests-api.sh) : 36/36 verdicts OK

| Bloc | Vérifications (toutes OK) |
|---|---|
| Contrats de lecture | health 200 {status:ok} · liste 200 triée · fiche complète 7 pièces / 5 étapes enfants triés (ordres 1-5) · 404 id inconnu |
| Fidélité photo au GET | approbateur = « Fabien BERNAERT (Team leader) » · annotation « ④ CLAMP → 3J09900182 » · références nomenclature = les 7 de la photo |
| Contrats d'écriture | création 201 · doublon (docNumber,revision) 409 + existingId · PUT remplacement transactionnel (1 pièce / 1 étape après) · DELETE {deleted:true} puis {deleted:false} |
| Idempotence (4 règles) | demo/reset ×2 → count=1 · Idempotency-Key : 201 → rejeu **200** même id (cache 2xx) · même clé + corps différent → **409 AVANT toute écriture** (0 fiche créée) · ré-import d'un export → 409 par (docNumber,revision), count démo = 1 (zéro duplication) |
| Upload photo RÉELLE | création 201 (état frais, re-jeu suite 202) · stockée sous `<sha256>.jpg` sur disque · sha256 = `3d4d5109…` = celui de l'archive source · ré-upload → 200 `deduplique:true`, même MediaAsset, aucune réécriture · **re-jeu idempotent ×N (suite 203)** : contrat 201→200 vérifié à chaque exécution sur un contenu unique par re-jeu ; la photo connue répond 200 `deduplique:true` — 36 verdicts, 0 échec, rejouable sans base fraîche |
| convert/parse dérivé de la photo | texte extrait de la photo (7 NOMENC + 5 ETAPE) → 7 pièces / 5 étapes parsées · temps absents = **0** (jamais d'invention) · warnings « à compléter manuellement » présents |
| Capacités explicites | vision/extract → **501** explicite (« Extraction vision non câblée ») · validation 400 contrat unifié `{ error, details:[{path,message}] }` |
| Exports | markdown contient « Approbateur : Fabien BERNAERT » (bloc signatures) · export JSON re-importable sans duplication |

Échec intermédiaire consigné (journal-fails, cause → correctif → re-jeu, jamais masqué) : la première exécution du script a FAIL 22/36 — les chemins `$API/<route>` omettaient le préfixe `/api` (erreur de transcription du script de test, PAS de l'application ; T1-T7 déjà verts) + garde idem-meme-id vulnérable aux ids vides. Correctif : préfixes `/api` rétablis (14 remplacements countés) + garde `-n "$ID1"`. Re-jeu : **36/36 OK, 0 échec**.

## 5. Optimisation et mesures (fonctionnel et optimisé)

- Latences API mesurées en direct : health 1,2 ms · liste 1,7 ms · fiche 1,6 ms · export markdown 1,6 ms — aucune régression introduite par les correctifs.
- Bundle client inchangé structurellement : 165,66 Ko (gzip 52,83 Ko) ; build 1,1 s.
- Aucune capacité simulée ajoutée ; aucune valeur fabriquée : le champ approbateur et l'annotation viennent de la photo, les temps restent des valeurs de DÉMONSTRATION signalées comme telles.
- État de base après chaîne : uniquement la fiche démo (toutes les fixtures TEST-* supprimées) — re-jeu propre pour le prochain usage.

## 6. Écarts d'environnement consignés (non bloquants)

- Node v24.23.0 au lieu de Node 20 (Dockerfile) : builds et 27 tests verts ; l'image Docker reste Node 20 Alpine.
- Prisma client résolu en v6.19.3 (plage ^6.11.1 du package.json).
- Nom d'archive sans variation : `download/kps-converter-corrigé.zip` (source corrigée, hors node_modules/dist/uploads/base).

## 7. Livrables

| Livrable | Chemin |
|---|---|
| Full stack corrigé (arbre complet) | /home/z/my-project/kps-converter/ |
| Archive source corrigée | download/kps-converter-corrigé.zip |
| Rapport de tests fonctionnels (le présent) | download/rapport-task40-tests-fonctionnels-fullstack.md |
| Plan E8-scellé | download/plan-task40-tests-fonctionnels-fullstack.md |
| Script de tests API re-jouable | scripts/task40-tests-api.sh |
| Script de correctifs chirurgicaux | scripts/task40-applique-correctifs.py |

## 8. Verdicts de chaîne

- correct-work (bloc) : verify-correct-work **16/16 ALL PASS** rc=0 · answer-key-checker **16/16 ALL PASS** rc=0 · scan-jetons **rc=0** (0 jeton réel, 3 580 fichiers, 22 faux positifs structurels) · task101 re-scan **rc=0, verdict 0_DIFFERE_CORRECTABLE** · check_plan_protocol **PASS** au re-jeu.
- correct-work (projet) : harnais scripts/verifier_cw_task40.py — verdict au rapport download/rapport-cw-task40-projet.md (idempotence ×2).
- Français exclusif (règle d'or n°6) · PUSH NON demandé par la directive → aucun exécuté (KO-L009).
