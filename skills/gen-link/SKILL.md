---
name: gen-link
version: 2.1.0
category: ecosystem
language: fr
description: >
  Génère le kit de partage d'une discussion Z.ai (chat.z.ai) par contournement du
  bouton « Partager » hors service, SANS passer par la console DevTools (3 échecs
  consignés de la garde anti-collage Edge, suites 225/227/228 ; preuve réelle de
  succès du favori : capture n°4, suite 230). Voie canonique : bookmarklet
  « gen-link » — installation unique 30 secondes, ensuite 1 clic par discussion,
  zéro DevTools, zéro phrase d'autorisation, le lien s'affiche dans une boîte
  copiable et est auto-copié dans le presse-papiers quand le navigateur l'autorise.
  Livre : snippet v4 « Extraits » + bookmarklet + guide d'installation + harnais
  21/21. Utiliser quand l'utilisateur demande « gen-link », un lien de partage,
  une URL partageable d'une discussion z.ai, ou que le bouton Partager ne
  fonctionne pas.
tags:
  - partage
  - lien
  - zai
  - discussion
  - bookmarklet
  - gen-plan
---

## §0 — Contexte Système (SHARED v1.7.51)

> Écosystème Knowledge : {{SKILLS_ROOT}}=skills/ | {{KB_PATH}}=skills/KNOWLEDGE.md | {{KB_ENABLED}}=true | {{PROFILE_DEFAULT}}=NORMAL
> Conventions : kebab-case (dossiers/fichiers) | semver (versions) | #token (tags) | {{VARIABLE}} (variables) | @mon-ecosysteme/ (PMs) | @historique/ (archive documentaire des versions — R4 git mv byte-identité, R2 jamais éditer, jamais source d'installation KO-L003)
> Règle Zéro : skills auto-contenus, versionnés semver, registre KB source de vérité, dépendances YAML, cross-references bidirectionnelles.
> Langue : FRANÇAIS exclusif pour tous les échanges avec le propriétaire (règle d'or n°6 gen-plan — directive 2026-10-31, renforcée 2026-11-06) : dès le PREMIER mot de toute session ou reprise, la langue d'un message, d'un résumé de continuation ou d'un canal ne dérive JAMAIS la réponse ; toute dérive est corrigée immédiatement.
> Règles d'or & lecture SHARED à l'exécution (directive propriétaire 2026-11-06 — SHARED §9) : tout skill/agent/script exécuté lit le §0, ses sections dédiées du PM SHARED (§3/§4/§7) et les règles d'or de l'écosystème (résumé §9 — canonique gen-plan §1.5).
> Référence canonique skill/agent (directive propriétaire 2026-11-07 — SHARED §0/§1.2) : toute référence à « mon skill X »/« mon agent X » désigne la forme installée à la racine `skills/X/SKILL.md`, JAMAIS le prompt maître du corpus `@mon-ecosysteme/` — les PMs sont des spécifications générées mécaniquement (KO-L004), les skills installés sont les formes exécutables.

# gen-link v2.1.0 — lien de partage d'une discussion Z.ai, sans console

## Mission

Fournir le lien de partage d'une discussion Z.ai sous une forme **installée une fois
puis exécutable en 1 clic** : `https://chat.z.ai/s/<share_id>`. Le bouton « Partager »
de l'interface chat.z.ai est hors service (constat propriétaire). La route API réelle a
été sondée et confirmée (suites 220/222, 2026-12-12) : `POST /api/v1/chats/{id}/share`
avec jeton JWT Bearer issu du localStorage (architecture Open WebUI) — 405 en GET,
403 sans jeton, 401 avec jeton invalide.

**Preuve réelle de bout en bout** (capture n°4, suite 230, 2026-12-18) : le favori
du propriétaire a affiché la boîte « LIEN DE PARTAGE (discussion
11059801-f545-4b90-993f-ee8388b25b2b) » avec l'URL
https://chat.z.ai/s/3af38d5c-019a-472a-bce1-ec6d7030fd09 présélectionnée —
détection de la discussion, POST authentifié et affichage copiable confirmés en
conditions réelles.

## Leçon v2.0.0 (racine des 3 échecs 2026-12-13/18)

La voie « coller dans la console F12 » est **abandonnée** : la protection self-XSS
d'Edge a refusé la phrase EN `allow pasting` (suite 227 : SyntaxError sur « pasting »)
ET la phrase FR `autoriser le collage` (suite 229 : SyntaxError sur « le », capture
n°3) — chacune exécutée comme JS au lieu d'être reconnue. La garde de ce Edge n'est
pas fiable ; le skill n'exige plus AUCUN collage en console. La voie canonique
(favori) est depuis VALIDÉE en conditions réelles (capture n°4, suite 230) :
boîte copiable affichée, share_id réel 3af38d5c-019a-472a-bce1-ec6d7030fd09.

## Déclencheurs

- « gen-link », « lien de partage », « partager une discussion », « URL partageable » + z.ai/Z.ai.
- Erreur signalée à l'ouverture d'un fichier de partage ou du bouton « Partager ».
- Une directive gen-plan mentionne un partage de discussion à livrer.

## Mode unique — M1 GÉNÉRER

```bash
python3 skills/gen-link/scripts/generer-lien-partage.py \
  --chat-id <chat_id_courant> \
  --session-id <session_courante> \
  --trace <trace_courant>
```

Le chat_id / la session / la trace viennent du contexte gateway du tour (métadonnées
IM : chat_id, session_id, trace_id). `--chat-id` optionnel : défaut = discussion de
référence 11059801. Trois artefacts sont générés dans **download/ hôte** (idempotent
×2, mêmes octets) :

1. `gen-link-bookmarklet-v4-<chat8>.url.txt` — **Voie 1 canonique** : ligne unique
   `javascript:…` à coller dans l'URL d'un favori Edge « gen-link ». Installation
   unique 30 s ; ensuite **1 clic par discussion** ; zéro DevTools ; le lien
   s'affiche dans une boîte copiable (`prompt`) DIRECTEMENT sur la page, avec l'id
   de la discussion partagée affiché (transparence).
2. `gen-link-snippet-v4-<chat8>.js` — **Voie 2 « Extraits DevTools »** : collage
   dans l'éditeur Sources → Extraits (jamais soumis à la garde anti-collage ;
   aucune phrase d'autorisation). Même logique, même boîte copiable.
3. `gen-link-installation-v4-<chat8>.md` — guide : installation unique du favori,
   usage 1 clic, voie Extraits en repli, preuve réelle capture n°4, dépannage
   7 lignes, limite KO-L009.

Logique embarquée (identique snippet/bookmarklet) : garde d'origine chat.z.ai ;
id de discussion = UUID cherché dans l'URL complète (pathname/hash), repli =
chat_id de session AFFICHÉ dans la boîte (jamais silencieux) ; jeton =
localStorage « token » puis balayage localStorage + sessionStorage ; POST
`/api/v1/chats/{id}/share` avec 2 relances automatiques sur 5xx/réseau ;
extraction share_id (snake_case / camelCase / imbriqué / champ id) ; affichage
double console + boîte copiable ; messages d'erreur visibles (`alert`) — jamais
seulement en console. v2.1.0 : auto-copie de meilleur effort dans le
presse-papiers (échec toléré — la boîte Ctrl+C reste la voie) + délai d'attente
15 s sur le POST (AbortController : serveur muet → relance, jamais de blocage
silencieux).

## Validation mécanique avant livraison (obligatoire)

```bash
node skills/gen-link/scripts/test-gen-link-harnais.js \
  --snippet download/gen-link-snippet-v4-<chat8>.js \
  --bookmarklet download/gen-link-bookmarklet-v4-<chat8>.url.txt
```

Harnais v3, Node vm, mocks fidèles (localStorage/sessionStorage/location/fetch/
alert/prompt/navigator presse-papiers) : **21/21 PASS attendu ×2 idempotent** —
T1 nominal, T2 repli JWT, T3 jeton absent (console + boîte, 0 fetch), T4
camelCase, T5 échec 403 (+ boîte), T6 id court → repli, T7 réponse imbriquée,
T8 syntaxe, T9 boîte copiable (URL présélectionnée + id affiché), T10 auto-copie
presse-papiers, T11 presse-papiers refusé → repli Ctrl+C, T12 délai 15 s dépassé
→ 2 relances → alerte, T13 garde d'origine, T14 priorité UUID du pathname ;
B1 préfixe `javascript:`, B2 décodage → node --check, B3 repli chat_id, B4 route
POST, B5 boîte copiable, B6 robustesse v2.1.0 câblée, B7 messages v2.1.0. Sans
argument : teste les références du skill. Verdict consigné dans
`download/gen-link-harnais-v4-<chat8>.txt`.

## Réponse type au propriétaire (après validation)

1. Le bookmarklet : « installez UNE fois le favori gen-link (30 s, guide joint) ;
   ensuite, sur chaque discussion à partager : 1 clic → la boîte affiche le lien
   (Ctrl+C) ». Joindre le guide d'installation + les liens des artefacts.
2. Si le propriétaire rapporte un share_id obtenu : le consigner au worklog
   (suite en cours) et vérifier l'URL https://chat.z.ai/s/<share_id>.
3. Si rapport d'erreur : suivre le tableau de dépannage du guide ; une capture
   nouvelle relance le diagnostic (suite suivante).

## Garde anti-erreur d'ouverture (racine 2026-12-13)

Tout artefact généré par gen-link DOIT exister dans `/home/z/my-project/download/`
avant la fin du tour — le vérifier par `ls download/gen-link-*` côté hôte, jamais
seulement dans le dépôt. Un artefact livré uniquement côté dépôt n'est pas ouvrable
par le propriétaire.

## Limites honnêtes

- **KO-L009 (inchangée)** : le POST avec le vrai jeton de session n'est exécutable
  que dans le navigateur du propriétaire — aucun jeton dans le sandbox, et aucun
  jeton ne doit jamais être demandé/transmis au sandbox. Le favori « gen-link »
  exécute ce POST pour le propriétaire en 1 clic : « le skill prépare et valide
  tout, le clic du propriétaire fait l'appel réel ».
- Si l'API renvoie 401/403 à l'exécution : session expirée — recharger la page et
  re-cliquer. Si 5xx persistant : panne z.ai transitoire — réessayer dans quelques
  minutes (2 relances automatiques déjà intégrées).
- Auto-copie v2.1.0 : si le navigateur refuse le presse-papiers automatique, la
  boîte Ctrl+C reste la voie — aucun impact fonctionnel ; délai d'attente 15 s :
  un serveur muet déclenche 2 relances puis une boîte d'échec visible (plus
  jamais de blocage indéfini).
- La détection automatique de l'id (UUID dans l'URL) couvre les URL contenant
  l'UUID de la discussion ; sinon repli sur l'id de session, AFFICHÉ dans la
  boîte (jamais silencieux : vérifier que l'URL de la page contient l'id affiché).

## Historique

- **v1.0.0** (suite 223, 2026-12-13) : générateur + snippet console + procédure +
  harnais 8/8. Voie console unique — a échoué en conditions réelles (garde
  anti-collage Edge, suites 225/227/228).
- **v2.0.0** (suite 229, 2026-12-18, trace 1a285614ed0e5dbd) : voies SANS console
  (bookmarklet canonique 1-clic + Extraits), boîte copiable prompt(), détection
  UUID URL + repli affiché, erreurs visibles (alert), harnais étendu 14/14,
  guide d'installation, historique @historique/historiques-par-skill/gen-link.md.
- **v2.1.0** (suite 230, 2026-12-18, trace 1a2857b404f1e5f1) : preuve réelle du
  favori (capture n°4 — share_id 3af38d5c-019a-472a-bce1-ec6d7030fd09) ;
  tests fonctionnels étendus → corrections : auto-copie presse-papiers de
  meilleur effort, délai d'attente 15 s (AbortController) sur le POST, messages
  « déjà copié »/« Ctrl+C » adaptés ; kit v4 + selftest 8/8 + harnais v3 21/21
  (T10-T14, B6-B7 nouveaux) ; rapport suite 230.
