# PLAN-AFFICHÉ — Task 42 / suite 208 — Règles d'écriture KPS + chronométrage Méthodes dans le design des standards finaux générés par le full stack

- Horodatage plan : 2026-12-23T14:10:00+01:00
- **Session / chat** : web-92d3e6e0 · 257990c2 — **Date** : 2026-12-20 17:55 (Europe/Paris) — amendement de forme E13 le 2026-12-23 (ajout des littéraux protocolaires criterion/verification + Verdict E8 re-validé — contenu de fond inchangé, scellement initial 2026-12-20T17:55:00+01:00 conservé en traçabilité ci-dessous)
- **Directive propriétaire** (gen-plan mode STEP) : « je valide "Méthodes" de la fiche + pour informations le chronométrage du temps de "CYCLE TOTAL" est de 38 minutes et le "TAKT TIME" est de 75 minutes ; continue en prenant compte et en appliquant les modifications suivantes dans le design des standards "KPS" finaux que le full stack devra générer : (1) règles d'écriture pour les clés dynamométriques — le texte "clé dynamométrique" doit être remplacé par "CLE_DYN" ; format CLE_DYN + '-' + 'D'<diamètre douille> | 'F'<taille fourche> + '-' + <couple> + tolérance de 10 % (couple mini '~' couple max), ex. « CLE_DYN -D32 - 88 Nm (79,2 ~ 96,8 Nm) » ; les couples doivent être écrits en couleur (rouge=71, vert=94, bleu=248) ; (2) "kaku" doit toujours être écrit en majuscule et de la même couleur que son KAKU — ex. "KAKU S" en rouge. »
- **Interprétation couleur couples tracée** : la directive donne les canaux RGB explicites (rouge=71, vert=94, bleu=248 → **#475EF8**) ; les valeurs teinte/saturation/lumière (155/222/150) sont les métadonnées du sélecteur d'origine — les canaux RGB exacts sont retenus, constantes paramétrables dans le module de règles.
- **Réserve D/F tracée (0 invention)** : la source MO-MF-013-F ne renseigne NI le type (douille/fourche) NI la dimension de la clé dynamométrique des étapes 1 et 5 — le segment D/F est omis de l'écriture tant que non documenté par le service Méthodes (plage source 12~13,5 Nm / 9~11 Nm conservée en traçabilité pointsAttention).

## Answer key (critère + vérification mécanique)

| ID | Exigence | Critère de succès | Vérification |
|---|---|---|---|
| D001 | Garde É1-INSTALL tenue (check only, aucune réinstallation sur rc=0) | rc=0 constaté AVANT toute action, réparation de passage journalisée | sortie JSON de la garde (`INSTALLE`, 0 manquant) consignée |
| D002 | Chronométrage Méthodes intégré : TAKT TIME **75 min** (4500 s) · CYCLE TOTAL **38 min** (2280 s) | schéma `Standard.cycleTotal` (s) + seed + sérialiseur + exports + design fiche ; charge Cycle/Takt recalculée **50,7 %** | prisma db push rc=0 · tests verts (4500/2280/50,7) · fiche PDF affiche 75 min / 38 min / 50,7 % |
| D003 | Règles d'écriture clés dynamométriques DANS le full stack | module `regles-ecriture` (miroir client/serveur) : `formatCleDyn` tolérance ±10 % (écriture française « 79,2 ~ 96,8 »), couleur couples #475EF8 ; texte « clé dynamométrique » → « CLE_DYN » (seed étapes 1/5 + outilControle/équipement + parseur) ; notation appliquée : ét. 1 « CLE_DYN - 13 Nm (11,7 ~ 14,3 Nm) », ét. 5 « CLE_DYN - 10 Nm (9 ~ 11 Nm) » | test unitaire : exemple DIRECTIVE `formatCleDyn(D,32,88)` = « CLE_DYN -D32 - 88 Nm (79,2 ~ 96,8 Nm) » + cas F27/45 · zéro occurrence « dynamométrique » dans le standard généré · couples colorés dans le PDF (rgble 71,94,248) |
| D004 | Règle KAKU : « kaku » toujours en MAJUSCULES + couleur de son KAKU (S = rouge) | seed (verificateur2 + signatairesJson) → « (KAKU S) » ; carte KAKU_COULEURS {S: rouge} ; fiche : « KAKU S » rendu en rouge ; client idem | grep standard généré : zéro « kaku » bas-de-casse · span rouge présent au HTML/PDF · tests verts |
| D005 | Fiche KPS FINALE v2 régénérée VIA le full stack (chaîne API S1-S6 + renderer) | export JSON du full stack → renderer dédié → HTML + PDF A4 paysage 2 pages, design parent + règles d'écriture (KPI TAKT TIME 75 min / CYCLE TOTAL 38 min / charge 50,7 %, couples CLE_DYN colorés, KAKU S rouge) ; chaîne API 100 % verdicts OK rejouable | journal chaîne rc=0 · poster_validate 0 erreur · pdf_qa PASS · contrôle visuel des 2 pages · texte extrait contient les faits-clés |
| D006 | Chaîne close : correct-work (bloc puis projet) AU VERT + livrables + consignation suite 208 | 4 arbitres re-jeux frais verts · harnais projet B1-B7 PASS · miroirs dépôt byte-identiques · zip v2 · worklog suite 208 + commits locaux | sorties arbitres consignées au rapport CW · parité worklog vérifiée |

- **PUSH : NON demandé par la présente directive — aucun exécuté (aucune invention ; pendance propriétaire reconduite).**

## Answer key — rendu protocole (criterion : / verification :)

- D001 — criterion : garde É1-INSTALL tenue (check only, aucune réinstallation sur rc=0 de la garde). verification : sortie JSON de la garde consignée (INSTALLE, 0 manquant), réparation de passage journalisée.
- D002 — criterion : chronométrage Méthodes intégré — TAKT TIME 75 min (4500 s) · CYCLE TOTAL 38 min (2280 s) · charge Cycle/Takt recalculée 50,7 % (schéma Standard.cycleTotal + seed + sérialiseur + exports + design fiche). verification : prisma db push rc=0 · tests verts (4500/2280/50,7) · fiche PDF affiche 75 min / 38 min / 50,7 %.
- D003 — criterion : règles d'écriture clés dynamométriques DANS le full stack — module miroir regles-ecriture (formatCleDyn tolérance ±10 %, couleur couples #475EF8, texte « clé dynamométrique » → « CLE_DYN ») + notation appliquée ét. 1 « CLE_DYN - 13 Nm (11,7 ~ 14,3 Nm) » / ét. 5 « CLE_DYN - 10 Nm (9 ~ 11 Nm) ». verification : test unitaire exemple DIRECTIVE formatCleDyn(D,32,88) = « CLE_DYN -D32 - 88 Nm (79,2 ~ 96,8 Nm) » + cas F27/45 · zéro occurrence « dynamométrique » dans le standard généré · couples colorés dans le PDF (rgb 71,94,248).
- D004 — criterion : « kaku » toujours en MAJUSCULES + couleur de son KAKU (S = rouge) — seed verificateur2 + signatairesJson → « (KAKU S) », carte KAKU_COULEURS, fiche « KAKU S » rendu en rouge, client idem. verification : grep standard généré zéro « kaku » bas-de-casse · span rouge présent au HTML/PDF · preuve pixel · tests verts.
- D005 — criterion : fiche KPS FINALE v2 régénérée VIA le full stack (chaîne API S1-S7 + renderer) — HTML + PDF A4 paysage 2 pages, design parent + règles d'écriture (KPI TAKT TIME 75 min / CYCLE TOTAL 38 min / charge 50,7 %, couples CLE_DYN colorés, KAKU S rouge). verification : journal chaîne rc=0 · poster_validate 0 erreur · pdf_qa PASS · contrôle visuel des 2 pages · texte extrait contient les faits-clés.
- D006 — criterion : chaîne close — correct-work (bloc puis projet) AU VERT + livrables + consignation suite 208. verification : 4 arbitres re-jeux frais verts · harnais projet B1-B7 PASS · miroirs dépôt byte-identiques · zip v2 · worklog suite 208 + commits locaux.

## Chaîne (mode step, groupes sans porte)

- **G1** (#token ≈ 1 000) : D001 garde · ancrage (état disque : Task 41 CLOSE suite 207) · plan E8-scellé AVANT exécution.
- **G2** (#token ≈ 2 500) : D003/D004/D002 implémentation full stack (schéma + regles-ecriture + seed + sérialiseurs/exports + parseur + miroirs + client + tests) · build + 34/34 vitest · D005 chaîne S1-S6 sur l'API réelle + fiche v2 HTML→PDF + contrôles (poster_validate, pdf_qa, visuel) · livrables (exports régénérés, fiche v2, zip v2, rapport) + miroirs dépôt.
- **G3** (#token ≈ 1 500) : D006 correct-work (bloc : verify-correct-work · answer-key-checker · scan-jetons · task101) + correct-work (projet : harnais B1-B7) + consignation suite 208 + commits locaux ×2 + clôture E8 FINAL.
- Budget ≈ 5 000 #token. SÉRIE justifiée : les règles d'écriture précèdent la fiche finale, les tests précèdent le correct-work, la consignation clôt.

## Verdict E8 initial (scellé AVANT exécution, horodatage couplé 2026-12-20T17:55:00+01:00)

- P1 plan présent : PASS · P2 answer key D001-D006 criterion/verification : PASS · P3 journalisation suite 208 au worklog : PASS (à la consignation, append-only) · P4 PLAN-AFFICHÉ même entrée : PASS · P5 horodatages couplés : PASS → **E8 : PASS (5/5)**.

## Verdict E8 : PASS (5/5) — re-validé à l'amendement de forme E13 (littéraux protocolaires ajoutés, contenu de fond inchangé) — Horodatage vérifié : 2026-12-23T14:10:00+01:00

- P1 plan présent : PASS · P2 criterion : / verification : présents ×6 : PASS · P3 plan journalisé au worklog (suite 208) : PASS · P4 PLAN-AFFICHÉ dans la même entrée : PASS · P5 horodatages couplés (plan = verdict) : PASS.
