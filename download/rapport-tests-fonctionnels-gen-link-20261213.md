# Rapport — tests fonctionnels du skill gen-link (Task 59 / suite 224)

Directive gen-plan trace `1a26e184193f8c15` : « génère $FACON des test fonctionnels $FACON2 sur "gen-link" dans l'objectif de me fournir un skill totalement corrigé et fonctionnel, ainsi que son respect des protocoles de mon écosystème. »

## Objet

Batterie de tests fonctionnels complète sur le skill **gen-link v1.0.0** (créé suite 223, trace `1a26e05e3a0d85b9`) : fonctionnel de bout en bout + respect des protocoles de l'écosystème. Bras mécanique : `scripts/test-gen-link-fonctionnel.py` (stdlib, 18 checks F01-F18, rejeu ×2 attendu).

## Verdict global

**PASS 18/18 ×2 idempotent** (après résorption de 3 échecs initiaux : 1 défaut réel du skill + 2 défauts de la batterie elle-même, corrigés).

## Détail des checks

| Check | Objet | Verdict |
|-------|-------|---------|
| F01 | Frontmatter SKILL.md (name, semver, description, tags) | PASS |
| F02 | En-tête §0 Contexte Système SHARED présent | PASS |
| F03 | Sections canoniques SKILL.md (6/6 : Mission, Déclencheurs, Mode unique, Validation, Garde anti-erreur, Limites honnêtes) | PASS |
| F04 | Selftest générateur `--selftest` 6/6 (rc 0) | PASS |
| F05 | Génération E2E : 2 artefacts nommés `chat8` dans un répertoire dédié | PASS |
| F06 | Idempotence ×2 (octets identiques au rejeu, mêmes arguments) | PASS |
| F07 | Contenu snippet : chat-id ×3, route POST unique, URL finale ×2 | PASS |
| F08 | Procédure : snippet référencé, dépannage 401/403, forme du lien | PASS |
| F09 | Harnais adaptatif Node vm 8/8 ×2 sur le snippet généré | PASS |
| F10 | Garde anti-erreur d'ouverture : artefacts présents dans le download/ hôte | PASS |
| F11 | evals.json + trigger_evals.json valides et non vides | PASS |
| F12 | Référence canonique `zai-share-snippet.js` (route + repli JWT) | PASS |
| F13 | 0 jeton réel dans l'arbre du skill (KO-L009) | PASS |
| F14 | **gen-link inscrit au registre KB (skills/KNOWLEDGE.md)** | PASS (après correction) |
| F15 | Scripts exécutables (py_compile, node --check) + 0 marqueur SHARED divergent | PASS |
| F16 | Chemin de sortie par défaut du générateur = download/ hôte | PASS |
| F17 | Corps SKILL.md en français (règle d'or n°6) | PASS |
| F18 | Personnalisation : chat-id différent → artefacts dédiés au suffixe chat8 | PASS |

## Défauts détectés et corrections

1. **F14 — défaut RÉEL du protocole (corrigé)** : gen-link n'était pas inscrit au registre KB `skills/KNOWLEDGE.md` (0 occurrence) alors que le registre est la source de vérité (convention §0 SHARED — « registre KB source de vérité » ; précédents vue-upload Task 36, fullstack-dev Task 8, inter-scripts Task 55 : « lignage honnête : skill fonctionnel hors registre »). **Correction** : entrée `## gen-link v1.0.0` insérée au registre (Category, Description, Dépend de, Utilisé par, Dernière calibration, Statut) — inscription à la version courante v1.0.0 (R2 jamais rétrograder).
2. **F17 — défaut de la batterie (corrigé)** : la liste des titres anglais incluait « Mission » (titre français légitime du skill). Liste corrigée (Overview, Getting Started, Usage, Installation, Examples, Troubleshooting, License, Quick Start).
3. **F18 — défaut de la batterie (corrigé)** : suffixe chat8 attendu erroné (`aaaaaaaabb` au lieu de `aaaaaaaa` — `chat8()` retire les tirets puis tronque à 8). Correcteur appliqué à l'attendu du test, le générateur était déjà conforme.

## Preuves d'exécution

- Batterie rejeu 1 : `VERDICT BATTERIE : PASS (18/18)`, rc=0.
- Batterie rejeu 2 : `VERDICT BATTERIE : PASS (18/18)`, rc=0 (idempotent).
- Selftest générateur : 6/6 (C1-C6) — inchangé, reconfirmé par F04.
- Harnais Node vm : 8/8 ×2 (T1-T8) sur le snippet généré par la batterie — reconfirmé par F09.
- Vérification SHA-256 host/download ↔ dépôt des 3 artefacts gen-link suite 223 : identiques (`feaab24f…`, `ad9f427d…`, `5e63120d…`).
- Scan-jetons ciblé F13 : 0 jeton réel dans l'arbre `skills/gen-link/` (KO-L009).

## Conclusion

Le skill gen-link est **totalement corrigé et fonctionnel** : fonctionnel de bout en bout prouvé mécaniquement (18/18 ×2), protocoles d'écosystème respectés après résorption du seul écart (inscription registre KB). Le POST avec le vrai jeton de session du navigateur propriétaire reste une action propriétaire-seul (limite honnête encodée dans le SKILL.md).

## Post-scriptum — résorption complémentaire détectée par les arbitres croisés (gardes post-consignation)

Le rejeu du harnais correct-work --bloc (garde post-consignation, classe F4/F5) a mis en évidence **une cascade KO-L004** à deux causes racines supplémentaires, toutes deux résorbées au même tour :

1. **`trigger_evals.json` gen-link invalide au validateur `verify-cross.py`** (« trigger_evals.json invalide dans gen-link » — verify-cross 176/177) : le fichier livré suite 223 était un objet méta avec champ `prompt`, alors que le validateur exige une **liste racine** de cas `{query, should_trigger}`. **Correction** : réécriture en liste racine (6 cas convertis, même contenu sémantique).
2. **Pin `ECO_SKILLS` absent pour gen-link** (`check-ecosysteme-integrity.py` 119/120 : « 59 entrées versionnées (attendu 58) ») : l'inscription KB du défaut F14 a porté le registre à 59 entrées sans mise à jour du pin — conséquence directe de l'omission suite 223. **Correction** : pin `"gen-link": "1.0.0"` ajouté (59ᵉ entrée, commentaire assaini — les accolades du commentaire initial piégeaient la regex non-greedy du checker d'interactions).

Chaîne d'arbitres re-verte après résorption : interactions **61 PASS / 0 FAIL** → intégrité **122/122** → verify-cross **100 %** (0 erreur) → certification **6/6 PASS AVEC RÉSERVES** → P2-P8 **ALL PASS 53/53** → cw117 **16 PASS / 1 FAIL = état attendu documenté** → task121 **19/19** → task122 **23/23** → harnais CW --bloc **PASS 21/21 ×2** (check intégrité recalibré dynamisé — canon « jamais un chiffre figé »). Batterie fonctionnelle reconfirmée **18/18** après correctifs.
