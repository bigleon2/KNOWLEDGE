// ============================================================
// Z.ai — lien de partage de la discussion 11059801-f545-4b90-993f-ee8388b25b2b
// SNIPPET v2 ROBUSTE — corrige l'échec console du 2026-12-18 (capture propriétaire)
//   cause 1 : page cassée au moment du collage (erreurs 502 serveur + crash React Router)
//   cause 2 : Edge bloque le premier « coller » console (self-XSS) → taper « allow pasting »
// généré par le skill gen-link v1.0.0 — session web-220878ed — trace 1a28549e561064c9
// ============================================================
// PROCÉDURE CORRIGÉE (1 minute) :
//   1. Actualisez la page (F5) et ATTENDEZ qu'elle soit chargée (pas d'écran rouge « Something went wrong »).
//      Si le serveur renvoie encore 502 : réessayez dans quelques minutes (panne transitoire côté z.ai).
//   2. F12 → onglet « Console » → si Edge affiche « Attention : ne collez pas de code… »,
//      tapez  allow pasting  puis Entrée UNE fois (message normal de sécurité Edge).
//   3. Collez TOUT ce bloc → Entrée. Le lien s'affiche sur 2 lignes (share_id + URL).
//      URL finale attendue : https://chat.z.ai/s/<share_id>
// ============================================================
(async () => {
  console.log('— Snippet gen-link v2 démarré — (si ce message apparaît, l\'exécution a bien commencé)');

  // 0. garde d'origine : le snippet doit tourner sur chat.z.ai (même origine que l'API)
  try {
    if (location.origin && location.origin.indexOf('chat.z.ai') === -1) {
      console.error('Mauvaise page : ouvrez https://chat.z.ai (n\'importe quelle page du site) puis relancez ce bloc.');
      return;
    }
  } catch (e) { /* environnement sans location.origin : on continue */ }

  // 1. id de la discussion courante (repli : 11059801-f545-4b90-993f-ee8388b25b2b)
  let id = location.pathname.split('/').pop();
  if (!id || id.length < 20) id = '11059801-f545-4b90-993f-ee8388b25b2b';
  console.log('Discussion cible :', id);

  // 2. jeton de session : localStorage « token », puis balayage JWT (localStorage + sessionStorage si présent)
  let token = localStorage.getItem('token');
  if (!token || !token.startsWith('eyJ')) {
    for (const k of Object.keys(localStorage)) {
      const v = localStorage.getItem(k);
      if (v && v.startsWith('eyJ')) { token = v; break; }
    }
  }
  if (!token || !token.startsWith('eyJ')) {
    try {
      if (typeof sessionStorage !== 'undefined' && sessionStorage) {
        for (const k of Object.keys(sessionStorage)) {
          const v = sessionStorage.getItem(k);
          if (v && v.startsWith('eyJ')) { token = v; break; }
        }
      }
    } catch (e) { /* sessionStorage indisponible : on continue */ }
  }
  if (!token || !token.startsWith('eyJ')) {
    console.error('Jeton introuvable — reconnectez-vous sur chat.z.ai (session expirée ou page d\'erreur) puis réexécutez le bloc.');
    return;
  }

  // 3. création/récupération du partage — route confirmée : POST-only (405 en GET), 403 sans auth
  //    v2 : erreurs réseau/5xx retentées automatiquement (panne 502 transitoire du 2026-12-18)
  const post = async () => {
    try {
      return await fetch('/api/v1/chats/' + id + '/share', {
        method: 'POST',
        headers: { Authorization: 'Bearer ' + token, 'Content-Type': 'application/json' }
      });
    } catch (e) {
      return { ok: false, status: 0, text: async () => String(e && e.message || e), json: async () => ({}) };
    }
  };
  let res = await post();
  let essais = 0;
  while (!res.ok && (res.status === 0 || res.status >= 500) && essais < 2) {
    essais++;
    console.info('Serveur momentanément indisponible (' + (res.status || 'réseau') + ') — nouvel essai ' + essais + '/2 dans 2 s…');
    await new Promise((r) => setTimeout(r, 2000));
    res = await post();
  }
  if (!res.ok) {
    console.error('Échec API ' + res.status + ' :', (await res.text()).slice(0, 300));
    if (res.status >= 500 || res.status === 0) {
      console.info('Le serveur z.ai est encore en panne (502) — actualisez la page et réessayez dans quelques minutes.');
    } else {
      console.info('Si 401/403 : session expirée — rechargez la page et recommencez.');
    }
    return;
  }

  // 4. extraction du share_id (snake_case, camelCase, imbriqué, champ id)
  let data;
  try { data = await res.json(); } catch (e) { data = {}; }
  const shareId = data.share_id || data.shareId || (data.chat && data.chat.share_id) || data.id;

  // 5. lien final
  if (!shareId) {
    console.error('Réponse inattendue de l\'API (aucun share_id) :', JSON.stringify(data).slice(0, 300));
    return;
  }
  console.log('share_id      :', shareId);
  console.log('%cLIEN DE PARTAGE : https://chat.z.ai/s/' + shareId,
              'font-weight:bold;font-size:1.1em;color:#0b804b');
})();
