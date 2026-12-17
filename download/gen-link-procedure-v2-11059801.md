# Procédure corrigée — lien de partage de la discussion (v2, suite 226)

**Discussion** : `11059801-f545-4b90-993f-ee8388b25b2b` · **Session** : web-220878ed · **Trace** : 1a28549e561064c9 · **Date** : 2026-12-18

---

## 1. Ce qui s'est passé sur votre capture (diagnostic exact)

Votre capture d'écran montre **deux problèmes distincts**, dont aucun n'est un bug du snippet lui-même :

| # | Cause | Preuve sur la capture | Effet |
|---|-------|----------------------|-------|
| 1 | **Panne serveur transitoire** : chat.z.ai renvoyait des erreurs **502** | « Failed to load resource: … 502 » (répété) + écran rouge « Something went wrong » | La page était cassée ; l'API de partage ne pouvait pas répondre |
| 2 | **Blocage « coller » d'Edge** (protection self-XSS) | Ligne d'avertissement de sécurité en bas de la console (« Attention : ne coller pas de code que vous ne comprenez pas… ») | Edge **refuse le premier collage** dans la console ; il faut taper `allow pasting` une fois |

**Vérification live du 2026-12-18** : le serveur est **rétabli** — `GET /api/v1/chats/<id>/share` → 405 (POST-only, conforme), `POST` sans auth → 403 (conforme), page d'accueil → 200. Vous pouvez donc relancer immédiatement.

---

## 2. Voie A — Console avec le snippet v2 robuste (recommandée)

Fichier : `download/gen-link-snippet-v2-11059801.js` (harnais **PASS 8/8**, retentage automatique en cas de 502).

1. **Actualisez la page** (F5) et attendez qu'elle s'affiche normalement (pas d'écran rouge).
2. **F12** → onglet **Console**.
3. Si Edge affiche l'avertissement anti-collage : tapez exactement `allow pasting` puis **Entrée** (une seule fois, message normal de sécurité).
4. Ouvrez `gen-link-snippet-v2-11059801.js`, **copiez TOUT** le bloc, **collez** dans la console, **Entrée**.
5. Résultat attendu sur 2 lignes :
   - `share_id : <identifiant>`
   - `LIEN DE PARTAGE : https://chat.z.ai/s/<share_id>`

**Nouveautés v2** (par rapport à la v1 qui a échoué) : message de démarrage visible (« Snippet gen-link v2 démarré »), retentage automatique ×2 si le serveur renvoie 502/erreur réseau (attente 2 s entre essais), balayage du jeton élargi (localStorage + sessionStorage), garde d'origine (message clair si la page n'est pas chat.z.ai), messages d'erreur distincts selon la cause (502 → attendre ; 401/403 → se reconnecter).

---

## 3. Voie B — Sans console du tout : bookmarklet (favori Edge)

Contourne totalement le blocage « allow pasting ». Fichier : `download/gen-link-bookmarklet-11059801.url.txt` (harnais **PASS 8/8**).

1. Ouvrez le fichier `gen-link-bookmarklet-11059801.url.txt` et **copiez la ligne entière** (elle commence par `javascript:` — 1 799 caractères, c'est normal).
2. Dans Edge : barre des favoris → **clic droit → Ajouter un favori** (ou Ctrl+D sur n'importe quelle page).
3. Nom : `Lien partage Z.ai` — URL : **collez la ligne copiée** → Enregistrer.
4. Sur chat.z.ai (page affichée, connecté), **cliquez le favori** `Lien partage Z.ai`.
5. Le lien `https://chat.z.ai/s/<share_id>` s'affiche dans la console (F12 pour le lire), comme en voie A.

> Remarque : Edge retire le préfixe `javascript:` si on colle l'URL dans la barre d'adresse — c'est une protection normale ; passez toujours par un **favori**.

---

## 4. En cas de nouvel échec

| Symbole console | Signification | Action |
|---|---|---|
| `Serveur momentanément indisponible (502)` ×2 | panne z.ai toujours active | réessayez dans 5-10 min |
| `Échec API 401/403` | session expirée | déconnectez-vous/reconnectez-vous sur chat.z.ai, relancez |
| `Jeton introuvable` | vous n'êtes pas connecté ou page d'erreur | reconnectez-vous puis relancez |
| `Mauvaise page` | onglet ≠ chat.z.ai | ouvrez https://chat.z.ai puis relancez |

Une fois le lien obtenu : `https://chat.z.ai/s/<share_id>` est immédiatement partageable à toute personne (lecture seule).
