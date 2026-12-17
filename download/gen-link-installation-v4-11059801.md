# gen-link v2.1.0 — installation unique (30 s), puis 1 clic par discussion

**Discussion** : 11059801-f545-4b90-993f-ee8388b25b2b · **Session** : web-220878ed-c362-40f9-b12a-5aa08335c14d · **Trace** : 1a2857b404f1e5f1 · **Date** : 2026-12-18

## Preuve réelle (capture n°4, suite 230) et corrections v2.1.0

Votre favori « gen-link » **a fonctionné** : la capture montre la boîte
« LIEN DE PARTAGE (discussion 11059801-…) » avec l'URL
https://chat.z.ai/s/3af38d5c-019a-472a-bce1-ec6d7030fd09 présélectionnée —
première exécution réelle réussie de bout en bout (détection de la discussion,
POST authentifié, affichage copiable). La v2.1.0 corrige les deux dernières
failles trouvées par les tests fonctionnels :

- **auto-copie** : le lien est copié automatiquement dans le presse-papiers quand
  le navigateur l'autorise (sinon la boîte Ctrl+C reste la voie) ;
- **délai d'attente 15 s** : un serveur qui ne répond plus déclenche la relance
  automatique au lieu de bloquer indéfiniment sans message.

## Ce qui a changé (v2.0.0) et pourquoi

La voie « coller dans la console F12 » est **abandonnée** : elle a échoué 3 fois
(captures des suites 225 / 227 / 228) — la protection anti-collage de votre Edge a
refusé la phrase anglaise `allow pasting` (suite 227 : erreur sur « pasting ») PUIS la
phrase française `autoriser le collage` (suite 229 : erreur sur « le ») — chacune a été
exécutée comme du code JavaScript au lieu d'être reconnue comme phrase d'autorisation.
Le skill gen-link v2.0.0 n'utilise plus AUCUNE voie passant par la console :

- **Voie 1 (recommandée) — favori « gen-link »** (bookmarklet) : installation UNE fois,
  ensuite **1 clic** par discussion ; zéro DevTools ; le lien s'affiche dans une boîte
  copiable directement sur la page.
- **Voie 2 — Extraits DevTools** : collage dans l'éditeur d'extraits (jamais protégé
  par la garde anti-collage).
- **Voie 3 — console : documentée pour archive uniquement, déconseillée.**

## Étape unique — installer le favori « gen-link » (30 secondes, UNE seule fois)

1. Ouvrez le fichier `download/gen-link-bookmarklet-v4-11059801.url.txt` et **copiez
   TOUTE sa ligne unique** (elle commence par `javascript:` — c'est normal,
   4639 caractères environ).
2. Sur chat.z.ai (n'importe quelle page du site, connecté) : **Ctrl + Maj + B** pour
   afficher la barre de favoris.
3. **Clic droit dans la barre de favoris → Ajouter un favori** (ou ⋯ → Favoris).
4. Nom : `gen-link` — **URL : collez la ligne `javascript:…`** → Enregistrer.
   (Edge accepte les URL `javascript:` dans les favoris : c'est le mécanisme standard
   des bookmarklets.)

## Usage — chaque discussion (10 secondes, 1 clic)

1. Ouvrez sur chat.z.ai la **discussion à partager** (connecté).
2. Cliquez le favori **gen-link** dans la barre de favoris.
3. Une boîte s'ouvre :
   `LIEN DE PARTAGE (discussion <id>) — déjà copié (Ctrl+C si besoin), validez pour fermer :`
   (ou « Ctrl+C pour copier… » si le presse-papiers automatique est refusé) — l'URL
   `https://chat.z.ai/s/<share_id>` est **présélectionnée** : quand l'auto-copie a
   réussi, le lien est **déjà dans le presse-papiers** ; **Ctrl+C** reste toujours
   disponible, Entrée ou Annuler ferme la boîte.
4. Collez l'URL où vous voulez (email, note, message). Le destinataire la lit sans
   pouvoir modifier la discussion.

**Transparence** : l'id affiché dans la boîte = la discussion réellement partagée
(détectée dans l'URL de la page ; repli : la discussion 11059801-f545-4b90-993f-ee8388b25b2b de cette session).
En cas de doute : l'URL de la page ouverte doit contenir l'id affiché.

## Voie 2 — Extraits DevTools (si vous préférez F12)

1. **F12** → onglet **Sources** → colonne de gauche **Extraits** (sinon :
   ⋯ → Plus d'outils → Extraits).
2. **+ Nouvel extrait** → nommez-le `gen-link` → **collez TOUT le contenu** de
   `download/gen-link-snippet-v4-11059801.js` (aucune phrase d'autorisation demandée).
3. **Ctrl + Entrée** → la même boîte copiable s'affiche.

## Dépannage

| Symptôme | Cause | Action |
|---|---|---|
| Boîte « jeton introuvable » | non connecté / session expirée | se reconnecter sur chat.z.ai puis re-cliquer |
| Boîte « échec API 401/403 » | session expirée | F5 puis re-cliquer |
| « Serveur momentanément indisponible » ×2 | panne z.ai | réessayer dans 5-10 minutes |
| Boîte « échec API 0 » (réseau) | serveur muet > 15 s ou connexion coupée | vérifier la connexion, réessayer plus tard |
| Boîte « mauvaise page » | favori cliqué hors chat.z.ai | ouvrir chat.z.ai puis re-cliquer |
| Boîte « réponse inattendue de l'API » | format API changé | F12 → Console, copier le détail, l'envoyer à l'assistant |
| La boîte nomme une autre discussion | repli sur l'id de session | vérifier l'URL de la page, le signaler à l'assistant |

## Limite honnête (inchangée, KO-L009)

Le POST réel vers `/api/v1/chats/{id}/share` exige le jeton de votre session : il
n'est exécutable que dans VOTRE navigateur (aucun jeton de session dans le sandbox de
l'assistant, et aucun jeton ne doit jamais lui être transmis). Le favori « gen-link »
exécute ce POST pour vous en 1 clic — c'est la partie « dès que j'exécuterai gen-link » :
le skill prépare et valide tout, votre clic fait l'appel réel.
