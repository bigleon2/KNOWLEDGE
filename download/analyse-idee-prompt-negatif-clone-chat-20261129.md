# ANALYSE GEN-PLAN — IDÉE « PROMPT NÉGATIF » POUR CLONE-CHAT (ALL)

> **Date** : 2026-11-29 · **Trace directive** : 1a2263f8002afc81 · **Skill mobilisé** : gen-plan (analyse de conception)
> **Objet analysé** : « ajouter un "prompt négatif" à "clone-chat (ALL)" ou à ces clones dans l'objectif d'optimiser la conception des clones par thème d'une discussion pour qu'ils puissent générer des livrables identiques aux livrables du clone commun. »
> **Ancrages disque (KO-L003)** : `skills/clone-chat/SKILL.md` v2.3.0 (§1.12.1-§1.12.3, §1.13, check 9), `skills/clone-chat/références/theme-template.md` (§0/§0bis), `download/rapport-task27-tests-clone-chat.md` (batterie 74/74 PASS, trace 1a2262f6cc5e0b51), 7 clones thématiques + index 20261129.

---

## VERDICT SYNTHÉTIQUE

**Idée NON judicieuse sous sa forme brute ; intention partiellement judicieuse.**

- **L'intention est légitime** : garantir qu'un clone thématique, consommé dans une autre discussion, régénère des livrables fidèles — c'est exactement l'objectif fonctionnel des modes thématiques.
- **L'objectif est mal posé** : « livrables identiques aux livrables du clone commun » contredit la définition même d'un clone thématique (projection filtrée). La métrique correcte est double : fidélité AU PÉRIMÈTRE + couverture de l'union (ALL) ≡ clone complet.
- **Le moyen est inadapté** : tout ce qu'un prompt négatif viserait est déjà couvert par des gardes plus fortes et vérifiables (§0bis, check 9), et les données empiriques Task 27 montrent que le seul écart réel à l'identité (4 faits sur 70) est une **omission**, qu'aucune interdiction ne peut corriger.

**Décision recommandée** : NO-GO sur le prompt négatif comme fonctionnalité ; GO sur une reformulation ciblée (clôture des 4 écarts T4 par règle d'attribution des faits transverses).

---

## 1. DÉCOMPOSITION DE L'IDÉE

| Élément | Contenu |
|---------|---------|
| Cible A | Le processus de génération `clone-chat (ALL)` (§1.12.3 : --theme puis un clone par thème + index) |
| Cible B | Les artefacts produits — les clones thématiques eux-mêmes, consommés par une session héritière |
| Moyen | Un « prompt négatif » : clause d'exclusion du type « ne pas faire X » (emprunt aux prompts négatifs de génération d'images) |
| Objectif déclaré | Des clones par thème « générant des livrables identiques aux livrables du clone commun » |

## 2. ANALYSE DE L'OBJECTIF — MÉTRIQUE CONTRADICTOIRE

Un clone thématique est par conception une **projection filtrée** de la discussion :

- §0 du gabarit : « ce clone se suffit AU PÉRIMÈTRE du thème […] la reprise GLOBALE de la discussion exige le clone complet ou `clone-chat (ALL)` — ce clone thématique ne remplace jamais l'instantané de clôture canonique » ;
- §0bis : table des **exclusions** avec pointeurs vers où retrouver l'exclu ;
- §1.12.2 garde 2 : auto-suffisance périmétrique, renvoi canonique obligatoire.

Exiger d'une projection qu'elle restitue ce qu'elle exclut par définition est une contradiction logique. Poursuivre littéralement « l'identité au clone commun » pousserait les clones thématiques vers le tout-venant — annulant leur bénéfice (ciblage, économie de contexte, ~60-80 % du coût du complet par thème au lieu de N × 100 % en (ALL)) et violant la garde §0.

**Reformulation correcte de l'objectif** :
1. **Fidélité au périmètre** — pour tout livrable relevant du thème T, le clone T doit contenir le contexte nécessaire pour le régénérer à l'identique ;
2. **Complémentarité** — l'union des clones (ALL) doit couvrir l'intégralité des faits clés du clone complet (idempotence de concaténation, test T4 de la batterie Task 27).

Ces deux propriétés sont déjà spécifiées et **déjà mesurées** (voir §4).

## 3. ANALYSE DU MOYEN — REDONDANT ET STRUCTURELLEMENT FAIBLE

### 3.1 Ce que le négatif viserait existe déjà, sous forme plus forte

| Risque visé par un négatif | Garde existante (v2.3.0) | Forme |
|---|---|---|
| Contamination hors-thème dans le clone | Check 9(a) : « aucun contenu hors-thème dans §1-§3 » | Critère de validation **mécanique** PASS/FAIL — exactement la traduction en arbitre de l'interdit, forme que l'écosystème privilégie |
| Dérive de périmètre / thème inventé | Garde §1.12.2 : thème inconnu → erreur contrôlée, AUCUN clone partiel inventé | Garde dure |
| L'héritière réintroduit les autres thèmes | §0bis : exclusions listées AVEC pointeurs (« où le retrouver ») | Frontière **positive et vérifiable**, supérieure à une interdiction floue : elle ne dit pas seulement « ne pas », elle dit où aller chercher |

### 3.2 Faiblesses intrinsèques d'un prompt négatif pour un LLM

1. **Poids faible** : les instructions d'exclusion sont moins bien suivies que les contraintes positives ; elles attirent l'attention sur l'interdit plutôt que sur la tâche.
2. **Non testable directement** : un « ne pas inclure X » ne devient critère d'acceptation qu'une fois réécrit en positif (« chaque fait est ancré dans les preuves du thème ») — c'est précisément ce que font déjà check 9(d) et la règle de preuve ≥2 (R4).
3. **Tension R4** (« une information une source ») : le périmètre est déjà spécifié positivement en §0/§0bis ; sa reprise en négatif crée une seconde source, divergente à terme.
4. **Coût multiplié** : en (ALL), la clause serait dupliquée dans N clones + index (surcoût #token × N) pour un bénéfice nul mesuré.

## 4. DONNÉES EMPIRIQUES — LA BATTERIE TASK 27 TRANCHE

La directive de tests 1a2262f6cc5e0b51 a été exécutée (Task 27, 2026-11-29) : **74/74 PASS**, dont :

- **Contamination : zéro.** Check 9(a) PASS ×7 thèmes, « zéro fabrication » PASS, faits spécifiques préservés ×7, cache §1.13 byte-stable. Le problème qu'un prompt négatif traiterait est **déjà résolu** — il n'existe pas de besoin mesuré.
- **Le seul écart à l'identité des livrables est une omission.** T4 (concaténation vs clone complet) = 66/70. Les 4 écarts — commit `99318bba`, « suites 179 », artefacts `cw-task19-projet-report.json` et `verify-correct-work.py` — sont des **faits transverses** du projet correct-work Task 19, attribués à aucun des 7 thèmes : vérifié au disque, absents des 7 clones 20261129 **et** de l'index.

**Conclusion décisive** : un prompt négatif est une contrainte d'exclusion ; il ne peut pas restaurer un fait absent. Le seul défaut mesuré au objectif « livrables identiques » relève de l'attribution/segmentation (§1.12.1), qui se corrige structurellement et positivement.

## 5. CE QUI DÉTERMINE RÉELLEMENT L'IDENTITÉ DES LIVRABLES

1. **Complétude du contexte du thème** (décisions §3.1, conventions §3.3, drifts §3.5, artefacts §2) — couvert par checks 1-8 + 9, sauf faits transverses non attribués ;
2. **Segmentation alignée sur les frontières de livrables** (critère §1.12.1 n°2) — un livrable à cheval sur deux thèmes sera divisé entre clones ;
3. **Disponibilité des artefacts référencés** chez l'héritière (chemins §4, règle « reconstruire ») ;
4. **Déterminisme du processus de la session héritière** — hors périmètre de clone-chat.

Un prompt négatif n'agit sur **aucun** de ces quatre facteurs.

## 6. RECOMMANDATIONS

**NO-GO** — prompt négatif comme fonctionnalité de `clone-chat (ALL)` ou des clones : besoin inexistant (contamination = 0), redondance R4 avec §0bis/check 9, risque R2 de régression sur une batterie verte 74/74, coût #token × N.

**GO reformulé** — si l'objectif reste « livrables identiques », les leviers réels sont :

1. **Clore les 4 écarts T4** par une règle d'attribution des faits transverses (amendement §1.12.1) : tout fait clé n'appartenant à aucun thème est repris dans l'index (ALL) — rôle naturel de carte globale de la discussion — ou dans un thème « transverse » explicite. Cible : T4 → 70/70.
2. **Optionnel, garde minimale mono-source** pour l'héritière : une phrase ajoutée au §0 du theme-template (« toute demande hors périmètre → orienter vers le clone complet, cf. §0bis ; zéro improvisation hors ancrage ») — dérivée du §0 existant, jamais une seconde spécification.
3. **Protocole de sécurité** pour toute modification : re-jeu de `scripts/task27-tests-clone-chat.py` (l'arbitre existe déjà) + idempotence ×2 + parité hôte/dépôt, avant tout commit/push.

## 7. SÉQUENÇAGE

- **Directive courante (1a2263f8002afc81, analyse)** : close par le présent rapport.
- **File d'attente inchangée** : 1a2261864690fd21 — ① installation écosystème via PM INSTALL épinglé commit 673382bc sur profil local → ② gen-plan (step) : relire dernier clone + fin de discussion, continuer le plan où arrêté.
