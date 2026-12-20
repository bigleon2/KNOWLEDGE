# PLAN-AFFICHE — Task 41 / suite 204 — PUSH + régénération version KPS de la photo + correct-work + clone-chat (ALL)

- **Session / chat** : web-92d3e6e0 · 257990c2 — **Date** : 2026-12-20 (Europe/Paris) — **Trace directive** : 1a292f0fea612c65 (+ précision régénération : 1a292f6e25b2f4a5)
- **Directive propriétaire** : « PUSH avec ma clé ; fournis-moi la version "KPS" de la photo que je t'ai envoyée pour les tests précédents ; correct-work ; clone-chat (ALL) » — précision : **régénérer une NOUVELLE version KPS** de la photo (pas la récupération de l'existant).

## Answer key (critère + vérification mécanique)

| ID | Exigence | Critère de succès | Vérification |
|---|---|---|---|
| D001 | Garde É1-INSTALL tenue (check only, aucune réinstallation sur rc=0) | rc=0 constaté AVANT toute action | sortie JSON de la garde consignée |
| D002 | Version KPS RÉGÉNÉRÉE à neuf depuis la photo upload/réservoir standard_2.jpg | crops régénérés + HTML régénéré + PDF A4 paysage 2 pages produit ce jour, fidèle à l'oracle Task 40 (approbateur · libellé littéral « ⑤ JOINT » ét. 2 · annotation manuscrite « ④ CLAMP → 3J09900182 ») | fichiers horodatés 2026-12-20 + rendu visuel pages + faits présents au texte du PDF |
| D003 | PUSH effectif avec la clé propriétaire | commit poussé sur origin/main (bigleon2/KNOWLEDGE), parité HEAD = origin/main vérifiée post-push | git fetch post-push + diff VIDE + sha d'un fichier témoin lu en ligne |
| D004 | correct-work (bloc) AU VERT | arbitres de piliers re-jeux frais : verify-correct-work 16/16 · answer-key-checker 16/16 · scan-jetons rc=0 (0 jeton réel — jeton propriétaire JAMAIS persisté) · scan task101 rc=0 | sorties des 4 arbitres consignées au rapport |
| D005 | clone-chat (ALL) livré selon skill v2.3.2 | complet + thèmes + index + jumeau YAML produits au set canonique, vérificateur S1-S8 PASS ×2 | scripts/verifier exécuté ×2, verdicts consignés |

## Chaîne (mode step, groupes sans porte)

- **G1** (#token ≈ 1 000) : garde D001 · ancrage (dernier état disque : Task 40 CLOSE suite 203) · plan E8-scellé AVANT exécution · ouverture journalisée suite 204.
- **G2** (#token ≈ 2 500) : D002 régénération KPS (crops → HTML → PDF → contrôle visuel) · D005 clone-chat (ALL) · consignation suite 204.
- **G3** (#token ≈ 1 500) : D004 correct-work (bloc) · D003 PUSH + parité · rapport + clôture E8 FINAL.
- Budget ≈ 5 000 #token. SÉRIE justifiée : la régénération précède le PUSH (livrables inclus), le correct-work arbitre l'ensemble, la clôture suit les verdicts.

## Verdict E8 initial (scellé AVANT exécution, horodatage couplé 2026-12-20T12:40:00+01:00)

- P1 plan présent : PASS · P2 answer key D001-D005 criterion/verification : PASS · P3 journalisé suite 204 au worklog : PASS · P4 PLAN-AFFICHE même entrée : PASS · P5 horodatages couplés : PASS → **E8 : PASS (5/5)**.

---

# AMENDEMENT suite 206 (E13 — règle d'or n°3 gen-plan, directive propriétaire du 20/12/2026)

- **Directive propriétaire** (trace 1a2939f8f797f4b9) : « continue mais avant analyse le PDF que je viens de t'envoyer car c'est le résumé du full stack créé dans la discussion parente. je trouve que le résultat généré par le full stack "kps-converter" de la discussion parente est beaucoup plus abouti […] modifie le full stack de notre discussion en cours dans l'objectif final qu'il convertisse la photo que je t'ai fournie pour les tests […] en standard "KPS" 100 % identique à celui généré dans la discussion parente. […] met à jour et optimise le plan d'actions encore en cours grâce à mon skill "gen-plan" en mode STEP. »
- **PDF analysé** : `upload/resume-conversion-kps-bluetech (1).pdf` — résumé illustré de la conversion Task 10 parente (audit source 40 % → fiche 100 %, cycle 144 s / takt 150 s = 96 %, mapping donnée par donnée §04, contrôles §05, réserves §06).
- **Oracles de la discussion parente découverts au dépôt** (KO-L003 — dérivés du disque) : `KNOWLEDGE-repo/download/fiche-kps-standardized-work-TA-S-3055-020.pdf` = la fiche PDF RÉELLE livrée par la parente (2 pages A4 paysage, 7 crops embarqués, Inter + JetBrains Mono embarquées, texte intégral extrait) · `scripts/task10-build-fiche.py` = son générateur exact (template HTML + données canoniques) · `KNOWLEDGE-repo/download/rapport-cw-task10-conversion.md` + `extraction-standard-non-KPS-MO-MF-013-F.json`.

## Answer key amendée

| ID | Exigence | Critère de succès | Vérification |
|---|---|---|---|
| D002 (modifié) | Version KPS de la photo = fiche **100 % identique à celle de la discussion parente** (remplace « fidèle à l'oracle Task 40 » pour le RENDU ; la fidélité photo reste portée par les données du full stack) | HTML candidat généré DEPUIS L'EXPORT JSON du full stack, **diff binaire VIDE** contre le HTML de référence du script parent `task10-build-fiche.py` ; PDF rendu par `html2pdf-next.js` (même chemin que la parente) | `diff` HTML vide · pdftotext identique au PDF parent (2 pages A4 paysage, mêmes chaînes) · pdffonts = Inter/JetBrains Mono embarquées · 7 images embarquées · poster_validate check-html 0 erreur · pdf_qa créative PASS · audit C1-C10 du texte = 100 % |
| D006 (nouveau) | Full stack MODIFIÉ : il convertit la photo en le standard canonique de la parente | schéma étendu (Etape.qgFlag, Standard.signatairesJson — structures libres documentées au schéma) + seed aligné sur les données de la fiche parente (dateEffet 21/10/2024 · règle d'anomalie parente · signataires nom/fonction/date · désignations parentes · 5 étapes parentes avec décompositions 38/15/4 · 25/8/3 · 12/0/2 · 18/6/3 · 9/0/1 · qgFlag QG2×3 + Aucun×2) + exports enrichis + tests verts | 27/27 vitest + 36/36 API en direct · chaîne S1-S6 re-jeuée rc=0 · export JSON == données de la fiche parente (vérifié par la preuve D002) |
| D001/D003/D004/D005 | Inchangés | voir answer key initiale | idem |

## Réserves tracées (jamais effacées)

- L'annotation manuscrite « ④ CLAMP → 3J09900182 » et les surlignages source restent portés par les champs `pointsAttention`/`note` du full stack et par l'extraction structurée (fidélité Task 40 conservée) — la fiche parente ne les affiche pas ; la fiche identique ne les affiche pas non plus (identité avant tout, écarts consignés).
- Le libellé littéral photo « JOINT » (ét. 2) cède la place à la lecture canonique parente « JOINT PIPE » (consignée au résumé parent §04 comme lecture validée Task 5) ; le littéral demeure dans le texte source parsé.
- Nuance Task 40 « cachet 21/10/2024 = réception, non date d'effet » : la fiche parente affiche « Date d'effet 21/10/2024 » — l'identité retient la valeur parente ; la nuance reste consignée au worklog suite 201.

## Chaîne amendée (mode step, groupes sans porte — suite 204 prolongée)

- **G2 (amendi)** : D006 alignement full stack (schéma + seed + Zod + exports + miroir kpsAudit + tests) · installs & build & tests · D002 conversion via full stack (S1-S6) → fiche identique (crops parents → script parent = référence → renderer export = candidat → diff VIDE → poster_validate → html2pdf-next.js → pdf_qa + comparaison oracle PDF parent) · livrables + zip corrigé régénéré + miroirs dépôt.
- **G3 (inchangé)** : D004 correct-work (bloc) · D003 PUSH + parité · D005 clone-chat (ALL) · rapport + E8 FINAL.
