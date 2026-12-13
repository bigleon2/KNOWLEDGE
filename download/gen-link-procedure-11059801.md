# Procédure — lien de partage de la discussion 11059801-f545-4b90-993f-ee8388b25b2b

Skill gen-link v1.0.0 · session web-220878ed-c362-40f9-b12a-5aa08335c14d · trace 1a26e05e3a0d85b9 · généré le 2026-12-13

## Objet

Le bouton « Partager » de l'interface chat.z.ai est hors service. Ce document livre la
procédure testée (harnais 8/8 PASS, sondes HTTP live conformes : 405/403/401) pour
obtenir le lien de partage réel de la discussion : `https://chat.z.ai/s/<share_id>`.

## Procédure navigateur (1 minute)

1. Ouvrir la discussion sur chat.z.ai (connecté).
2. F12 → onglet « Console ».
3. Coller TOUT le contenu du fichier `gen-link-snippet-11059801.js` → Entrée.
4. La console affiche `share_id` puis le **LIEN DE PARTAGE** en gras :
   `https://chat.z.ai/s/<share_id>` — cliquable, copiable, partageable.

## Dépannage

| Message | Cause | Action |
|---------|-------|--------|
| `Échec API 401/403` | session expirée | recharger la page (F5) et réexécuter le bloc |
| `Jeton introuvable` | non connecté / localStorage vidé | se reconnecter sur chat.z.ai puis réexécuter |
| `Échec API 405` | méthode GET | ne pas modifier le snippet (la route est POST-only) |

## Garde de livraison

Le snippet et cette procédure existent dans le `download/ hôte` (vérifié par le skill
gen-link : garde anti-erreur d'ouverture — un artefact livré uniquement côté dépôt
n'est pas ouvrable par le propriétaire, cause racine du 2026-12-13).
