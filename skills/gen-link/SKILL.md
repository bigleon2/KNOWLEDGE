---
name: gen-link
version: 1.0.0
category: ecosystem
language: fr
description: >
  Génère rapidement le lien de partage TESTÉ et FONCTIONNEL d'une discussion Z.ai
  (chat.z.ai), par contournement du bouton « Partager » hors service de l'interface.
  En une commande, livre le snippet console navigateur personnalisé au chat_id de la
  discussion + la procédure 1 minute + le harnais de validation 8/8. Utiliser quand
  l'utilisateur demande un lien de partage, une URL partageable d'une discussion z.ai,
  ou que le bouton Partager ne fonctionne pas / renvoie une erreur.
tags:
  - partage
  - lien
  - zai
  - discussion
  - open-webui
  - gen-plan
---

## §0 — Contexte Système (SHARED v1.7.51)

> Écosystème Knowledge : {{SKILLS_ROOT}}=skills/ | {{KB_PATH}}=skills/KNOWLEDGE.md | {{KB_ENABLED}}=true | {{PROFILE_DEFAULT}}=NORMAL
> Conventions : kebab-case (dossiers/fichiers) | semver (versions) | #token (tags) | {{VARIABLE}} (variables) | @mon-ecosysteme/ (PMs) | @historique/ (archive documentaire des versions — R4 git mv byte-identité, R2 jamais éditer, jamais source d'installation KO-L003)
> Règle Zéro : skills auto-contenus, versionnés semver, registre KB source de vérité, dépendances YAML, cross-references bidirectionnelles.
> Langue : FRANÇAIS exclusif pour tous les échanges avec le propriétaire (règle d'or n°6 gen-plan — directive 2026-10-31, renforcée 2026-11-06) : dès le PREMIER mot de toute session ou reprise, la langue d'un message, d'un résumé de continuation ou d'un canal ne dérive JAMAIS la réponse ; toute dérive est corrigée immédiatement.
> Règles d'or & lecture SHARED à l'exécution (directive propriétaire 2026-11-06 — SHARED §9) : tout skill/agent/script exécuté lit le §0, ses sections dédiées du PM SHARED (§3/§4/§7) et les règles d'or de l'écosystème (résumé §9 — canonique gen-plan §1.5).
> Référence canonique skill/agent (directive propriétaire 2026-11-07 — SHARED §0/§1.2) : toute référence à « mon skill X »/« mon agent X » désigne la forme installée à la racine `skills/X/SKILL.md`, JAMAIS le prompt maître du corpus `@mon-ecosysteme/` (ex-nommé `@PM-SKILLS/`) — les PMs sont des spécifications générées mécaniquement (KO-L004), les skills installés sont les formes exécutables.



# gen-link — lien de partage testé et fonctionnel d'une discussion Z.ai

## Mission

Fournir **rapidement** le lien de partage d'une discussion Z.ai, sous une forme testée
et fonctionnelle. Le bouton « Partager » de l'interface web chat.z.ai est hors service
depuis plusieurs mois (constat propriétaire). La route API réelle a été sondée et
confirmée (suite 220, 2026-12-12) : `POST /api/v1/chats/{id}/share` avec un jeton JWT
Bearer issu du localStorage (architecture Open WebUI) — 405 en GET, 403 sans jeton,
401 avec jeton invalide. Le lien final attendu est `https://chat.z.ai/s/<share_id>`.

## Déclencheurs

- « lien de partage », « partager une discussion », « URL partageable » + z.ai/Z.ai.
- Erreur signalée à l'ouverture d'un fichier de partage ou du bouton « Partager ».
- Une directive gen-plan mentionne un partage de discussion à livrer.

## Mode unique — M1 GÉNÉRER

```bash
python3 skills/gen-link/scripts/generer-lien-partage.py \
  --chat-id 11059801-f545-4b90-993f-ee8388b25b2b \
  --session-id web-220878ed-c362-40f9-b12a-5aa08335c14d \
  --trace <trace_id>
```

`--chat-id` est optionnel : défaut = id de la session courante (worklog IM).
Deux artefacts sont générés dans **download/ hôte** (idempotent ×2, mêmes octets) :

1. `gen-link-snippet-<chat8>.js` — snippet console **personnalisé** : chat_id en
   repli intégré, procédure 1 minute en en-tête, extraction jeton + repli JWT par
   balayage, POST share, affichage du lien en gras.
2. `gen-link-procedure-<chat8>.md` — procédure navigateur pas à pas, forme du lien,
   dépannage (401/403 → session expirée ; jeton introuvable → se reconnecter).

## Validation mécanique avant livraison (obligatoire)

```bash
node skills/gen-link/scripts/test-gen-link-harnais.js --snippet download/gen-link-snippet-<chat8>.js
```

Harnais Node vm, mocks localStorage/location/fetch fidèles au navigateur, **8/8 PASS
attendu ×2 idempotent** (T1 nominal, T2 repli JWT, T3 jeton absent, T4 token non-JWT +
camelCase, T5 échec 403, T6 id court repli, T7 réponse imbriquée, T8 syntaxe). Le
harnais s'adapte automatiquement au chat_id du snippet testé. Verdict consigné dans
`download/gen-link-harnais-<chat8>.txt`.

## Garde anti-erreur d'ouverture (racine 2026-12-13)

Erreur constatée le 2026-12-13 : le rapport de test (`rapport-test-zai-share-link-20261213.md`)
était livré **uniquement côté dépôt** (`KNOWLEDGE-repo/download/`) sans copie dans le
`download/ hôte` — seul emplacement ouvrable par le propriétaire. Correction encodée
dans ce skill : **tout artefact généré par gen-link DOIT exister dans `/home/z/my-project/download/`
avant la fin du tour** ; le vérifier par `ls download/gen-link-*` côté hôte, jamais
seulement dans le dépôt.

## Limites honnêtes

- Le POST avec le **vrai** jeton de session n'est exécutable que dans le navigateur du
  propriétaire (aucun jeton de session disponible dans le sandbox) — procédure 1 minute
  incluse dans le snippet, exécution côté navigateur obligatoire.
- Si l'API renvoie 401/403 à l'exécution : session expirée — recharger la page et
  réexécuter le bloc.
