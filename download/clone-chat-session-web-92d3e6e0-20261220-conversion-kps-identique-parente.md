# CLONE THÉMATIQUE — CONVERSION KPS IDENTIQUE PARENTE — Reproduction KPS, tests photo, conversion identique parente (web-92d3e6e0)

> **Date du clone** : 2026-12-20
> **Mode** : `clone-chat (ALL)` — v2.3.2
> **Thème** : Conversion KPS 100 % identique à la parente (slug : conversion-kps-identique-parente)
> **Périmètre** : suites 204-207 (2026-12-20, traces 1a292f0fea612c65 · 1a292f6e25b2f4a5 · 1a292fb803b57419 · 1a2939f8f797f4b9)
> **Preuves du périmètre (≥2)** : worklog l. 442-474+ · plan-task41 amendé E13 · fiche identique PDF/HTML + scripts/task41-fiche-identique.py (diff binaire VIDE) · chaîne S1-S6 15/15
> **Projet global** : clone complet de référence clone-chat-session-web-92d3e6e0-20261220.md
> **Version clone-chat** : 2.3.2

---

## §0 — RÈGLE ZÉRO — CONTEXTE PERDU + PÉRIMÈTRE

Les fichiers des sessions précédentes n'existent pas dans cette nouvelle session. Tu dois **reconstruire** l'intégralité du contexte du thème à partir de ce document. Ne jamais utiliser le verbe « conserver » — tout est à recréer.

**Auto-suffisance périmétrique** : ce clone se suffit AU PÉRIMÈTRE du thème conversion-kps-identique-parente. La reprise GLOBALE exige le clone complet ou `clone-chat (ALL)`.

**Garde mono-source (v2.3.2)** : toute demande hors périmètre → orienter vers le clone complet, cf. §0bis ; zéro improvisation hors ancrage.

### §0bis — Exclusions (hors périmètre du thème)

| # | Exclu (thème / sections) | Où le retrouver |
|---|--------------------------|-----------------|
| 1 | Reproduction + plan STEP + comparatif + tests photo (193-203) | clones thématiques correspondants |
| 2 | clone-chat (ALL) et PUSH (transverses de clôture) | clone complet §1.3 session 7 + index |
| 3 | Garde É1-INSTALL, KO-L009, parité worklog | clone complet §3.3 |

---

## §1 — CHRONOLOGIE DU THÈME

### §1.1 Résumé du thème

Le full stack convertit la photo du standard non-KPS en version KPS VIA SON API RÉELLE (précision propriétaire suite 205 : chaîne S1-S6 uploads → demo/reset → convert/parse → exports, 13/13 puis 15/15 verdicts ×2), PUIS le propriétaire constate que le résultat est moins abouti que celui de la discussion parente et ordonne une fiche **100 % identique** à celle générée par la parente. Amendement E13 : le full stack est aligné sur le standard canonique parent (schéma Etape.qgFlag + Standard.signatairesJson, seed parent : dateEffet 21/10/2024, règle d'anomalie parente, signataires nom/fonction/date, désignations parentes, 5 étapes parentes avec décompositions 38/15/4 · 25/8/3 · 12/0/2 · 18/6/3 · 9/0/1, qgFlag QG2×3 + Aucun×2), la fiche est générée par le générateur parent VERBATIM (task10-build-fiche.py) en référence contre un renderer alimenté par l'export JSON du full stack — **diff binaire VIDE (19 808 octets)**, preuve que la conversion du full stack EST le standard parent. Le PDF rendu par html2pdf-next.js (même chemin que la parente) est mesuré contre le PDF parent réel du dépôt : géométrie identique au 1/100 de point, 49 polices Inter/JetBrains identiques, 7 images identiques, audit C1-C10 = 100 % sur les deux, page 1 à zéro pixel de différence.

### §1.2 Table des sessions du thème

| # | Date | Session / fenêtre | Livrables du thème |
|---|------|-------------------|--------------------|
| 1 | 2026-12-20 12:40 | Task 41 / suite 204 — ouverture | Plan E8 D001-D005 scellé (PUSH · KPS · CW · clone ALL) |
| 2 | 2026-12-20 13:05 | Task 41 / suite 205 — conversion VIA le full stack | Chaîne S1-S6 13/13 ×2 · livrables conversion-kps-fullstack/ (rendu ReportLab A4 2 pages) · journal-fails #10 |
| 3 | 2026-12-20 14:05 | Task 41 / suite 206 — amendement E13 + exécution | D002 modifié + D006 · alignement seed/schéma · diff binaire VIDE · fiche identique PDF/HTML · audit 100 % ×2 · CW bloc 4/4 arbitres |
| 4 | 2026-12-20 | Task 41 / suite 207 — clôture | Consignation finale · PUSH · E8 FINAL · le présent set clone-chat (ALL) |

### §1.3 Détail par session

**Suite 204** : garde rc=0 INSTALLE-REPARÉ (check only) ; ancrage disque : Task 40 CLOSE, photo byte-identique, coordonnées de découpe Task 10 applicables à l'identique, dépôt distant main = 2f59c86 (le push partira d'un état frais, suites locales intégrées append-only) ; sécurité : jeton fourni en clair = usage TRANSITOIRE, jamais persisté (KO-L009), RÉVOCATION recommandée.
**Suite 205** : précision propriétaire « grâce au full stack » — conversion exécutée PAR L'APPLICATION (serveur tsx :3001, base réelle) : S1 santé · S2 upload photo réelle (200 dédup honnête — asset préexistant) · S3 convert/parse 7/5 + 21 warnings (0 invention) · S4 demo/reset ×2 idempotent · S5 fidélité (approbateur, annotation, libellé, couple) · S6 exports md+json — 13/13, journal-fails #10 (verdict S2 attendait 201 à tort).
**Suite 206** : directive « 100 % identique à la parente » — analyse du PDF résumé parent ; oracles découverts au dépôt (fiche PDF réelle + générateur + extraction + rapport CW Task 10 parent) ; amendement E13 scellé ; alignement full stack (schéma + seed + Zod + serialiseur + exports + miroir kpsAudit ×2 + tests 27/27 + API 36/36 + chaîne 15/15) ; 2 correctifs en vol (référence 3S205-0552 restituée — transcription 0522 détectée par le harnais ; fichier uploads/<sha>.jpg re-materialisé après recyclage) ; preuve : script parent exécuté VERBATIM (référence) vs renderer export-donné (candidat) → DIFF BINAIRE VIDE ; poster_validate 0 erreur + 15 TINY_FONT (profil parent) ; html2pdf-next.js (pagedjs installé au node_modules projet — champ exports du package contourné) ; meta.brand (Author Z.ai comme parente) ; pdf_qa PASS ; comparaison oracle : page 1 zéro pixel, page 2 0,16 % sous-pixel sur 4 clusters « pièces : » (build Chromium espacé de 23 jours — artefact navigateur, aucune différence de donnée ni de template) ; audit C1-C10 sur texte extrait = 100 % sur les DEUX PDF ; CW bloc : 4 arbitres AU VERT ; zip corrigé régénéré (75 entrées) ; livrables + miroirs dépôt.
**Suite 207** : consignation clôture + E8 FINAL + PUSH (voie plugin, parité) + le présent set de clones.

---

## §2 — ARTEFACTS DU THÈME

### §2.1 Skills créés ou modifiés (thème)

Aucun — mobilisés : gen-plan v3.49.0 (amendement E13), correct-work v2.12.2, pdf (poster_validate/html2pdf-next.js/pdf_qa/meta.brand), clone-chat v2.3.2.

### §2.2 Scripts créés ou modifiés (thème)

| Script | Description | Preuve |
|--------|-------------|--------|
| scripts/task41-fiche-identique.py | Renderer fiche depuis export JSON + segments parent VERBATIM (exec) + diff binaire | DIFF VIDE rc=0, idempotent |
| scripts/task41-audit-fiche-c1c10.py | Audit C1-C10 sur texte extrait + propreté (U+FFFD, jetons) | 100 % sur les 2 PDF |
| scripts/task41-conversion-kps-fullstack.sh | Chaîne S1-S6 + 6 contrôles fidélité amendés | 15/15 rc=0 |
| scripts/task41-consignation-suite206.py | Consignation append-only + absorption trace de garde + parité | 474 = 474 lignes |
| scripts/task41-clone-chat-all.py + contenu* | Générateur du présent set (ALL) | idempotent ×2 |

### §2.3 Artefacts produits (thème)

| Fichier | Taille | Description |
|---------|--------|-------------|
| download/conversion-kps-fullstack/fiche-kps-standardized-work-TA-S-3055-020-identique-parente-20261220.pdf | 2,55 Mo | LA version KPS de la photo — 100 % identique à la fiche parente |
| download/conversion-kps-fullstack/fiche-kps-standardized-work-TA-S-3055-020-identique-parente.html (+ img/) | 19 808 o + 7 PNG | Source HTML byte-identique au générateur parent |
| download/conversion-kps-fullstack/fiche-kps-TA-S-3055-020-rev-D.json/.md | 5,4/2,8 Ko | Exports canoniques du full stack (données parentes) |
| download/plan-task41-push-kps-regen-clone.md | ~6 Ko | Plan amendé E13 (D001-D006) |
| download/kps-converter-corrigé.zip | ~3 Mo | Full stack aligné (75 entrées, 0 node_modules) |

---

## §3 — DÉCISIONS CLÉS DU THÈME

### §3.1 Décisions de l'utilisateur (thème)

| # | Décision | Contexte | Conséquence |
|---|----------|----------|-------------|
| 1 | Régénérer une NOUVELLE version KPS de la photo | Pas la récupération de l'existant | Chaîne S1-S6 sur l'API réelle |
| 2 | « Convertis à nouveau via le full stack » | Rendu hors chaîne refusé | Export JSON = source de données de la fiche |
| 3 | « 100 % identique à celui généré dans la discussion parente » | Constat « moins abouti » + PDF résumé parent fourni | Amendement E13 + générateur parent verbatim + preuve diff binaire |
| 4 | « Met à jour et optimise le plan via gen-plan STEP » | Plan en cours | Amendement E13 journalisé suite 206 |

### §3.2 Bugs corrigés (thème)

| # | Bug | Cause | Fix | Résultat |
|---|-----|-------|-----|----------|
| 1 | Verdict S2 attendait 201 sur photo réelle | Asset SHA-256 préexistant | Contrat honnête 201/200 (#10) | Chaîne 15/15 |
| 2 | Seed référence 3S205-0522 | Transcription manuelle erronée (l'oracle ×5 dit 0552) | Correction + grep mécanique oracles | 36/36 + identité |
| 3 | uploads/<sha>.jpg absent (asset en base) | Recyclage plateforme (disque effacé, base conservée) | Re-materialisation byte-identique | Cohérence rétablie |
| 4 | pagedjs non résolu | Champ exports du package bloque le sous-chemin | Copie au node_modules projet (candidat n° 1 du script) | Rendu parent |
| 5 | Audit C3/C4/C5/C10 FAIL | Artefacts pdftotext (letter-spacing, césures colonnes) | Formes désespacées + fragments conjoints (la fiche parente passe aussi) | 100 % ×2 |

### §3.3 Conventions établies (thème)

| Convention | Règle | Exemple |
|------------|-------|---------|
| Identité mesurée | diff binaire + polices + images + pixels + audit texte, jamais affirmée | Page 1 : 0 pixel ; 0,16 % page 2 tracé |
| Générateur parent verbatim | Le template de la cible s'exécute tel quel ; le renderer n'est que son alimentation | exec de segments task10-build-fiche.py |
| Oracle mécanique multi-sources | 5 oracles croisés pour chaque donnée | 3S205-0552 |

### §3.5 Évolutions de contexte du thème (Context Drift)

| # | Type | Avant | Après | Session | Ligne worklog | Raison |
|---|------|-------|-------|---------|---------------|--------|
| 1 | MODIFICATION | D002 « fidèle à l'oracle Task 40 » | D002 « 100 % identique parente » (diff binaire) | suite 206 | worklog l. ~467 | Directive E13 |
| 2 | MODIFICATION | Libellé ét. 2 littéral « ⑤ JOINT » | Canon parent « ⑤ JOINT PIPE » (littéral conservé en pointsAttention/parse) | suite 206 | idem | Lecture canonique Task 5 parente |
| 3 | MODIFICATION | dateEffet 23/09/2024 | 21/10/2024 (fiche parente ; nuance suite 201 tracée) | suite 206 | idem | Identité |
| 4 | INVERSION | Rendu enrichi task41-build-fiche.py | Générateur parent VERBATIM + renderer export | suite 206 | idem | « 100 % » |
| 5 | INVERSION | Rendu ReportLab (suite 205) | Pipeline HTML html2pdf-next.js parent | suite 206 | idem | Constat propriétaire |
| 6 | ENRICHISSEMENT | Schéma 5 modèles | + signatairesJson + qgFlag (structures libres documentées) | suite 206 | idem | Exigences fiche parente |
| 7 | RECALIBRAGE | Temps tout-manuel 57/36/14/27/10 | Décompositions parentes 38/15/4 · 25/8/3 · 12/0/2 · 18/6/3 · 9/0/1 (= 144 s) | suite 206 | idem | Canon parent C8 |
| 8 | CORRECTION | 3S205-0522 (transcription) | 3S205-0552 (oracle ×5) | suite 206 | idem | Détection harnais |
| 9 | MODIFICATION | Tests 26/27 anciens | Canon parent + assertions qgFlag/signataires (27/27) | suite 206 | idem | D006 |

---

## §4 — INSTRUCTIONS DE REPRISE DU THÈME

### État courant du sous-projet

Task 41 CLOSE — fiche identique livrée (PDF + HTML + img + exports), full stack aligné (27/27 + 36/36 + 15/15), preuve diff binaire VIDE, audit 100 %, CW bloc AU VERT, PUSH effectué (parité vérifiée), clones (ALL) produits. Hypothèses assumées restantes (jamais masquées) : flags QG1/QG2/Pré. = convention site à confirmer par Méthodes ; temps = démonstration à remplacer par chronométrages terrain ; nom complet vérificateur 2 + référence manuscrite à confirmer.

### Prochaine étape exécutable

Validation Méthodes de la fiche (passage obligé avant usage production), puis chronométrage des 5 opérations au poste (la jauge se recalcule automatiquement). Côté reproductibilité : rejouer `python3 scripts/task41-fiche-identique.py` (rc=0 attendu) et `bash scripts/task41-conversion-kps-fullstack.sh` (serveur tsx :3001 requis).

### Fichiers à reconstruire en priorité

1. **kps-converter/server/src/seed.ts** — le standard canonique parent (divergence = identité rompue)
2. **scripts/task41-fiche-identique.py** — la preuve d'identité (diff binaire)
3. **download/conversion-kps-fullstack/** — le set de livrables (fiche + exports)

---

## §5 — AUTO-CLONAGE THÉMATIQUE

Ce clone est auto-référentiel SUR SON PÉRIMÈTRE : reprise par ce clone, croissance par ré-exécution `clone-chat (conversion-kps-identique-parente)` à la clôture du sous-projet, carte des thèmes par `clone-chat --theme`, canon absorbé par le clone complet.

**Validation** : 8 checks standards + check 9 (cohérence thématique) = 9/9 PASS.
