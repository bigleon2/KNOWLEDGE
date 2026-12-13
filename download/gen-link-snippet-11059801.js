// ============================================================
// Z.ai — lien de partage de la discussion 11059801-f545-4b90-993f-ee8388b25b2b
// (contournement du bouton « Partager » hors service)
// généré par le skill gen-link v1.0.0 — session web-220878ed-c362-40f9-b12a-5aa08335c14d — trace 1a26e05e3a0d85b9
// ============================================================
// PROCÉDURE (1 minute, aucune installation) :
//   1. Ouvrez la discussion concernée sur chat.z.ai (connecté).
//   2. F12 → onglet « Console » → collez TOUT ce bloc → Entrée.
//   3. Le lien de partage s'affiche sur 2 lignes : share_id + URL.
//      URL finale attendue : https://chat.z.ai/s/<share_id>
// ============================================================
(async () => {
  // 1. id de la discussion courante (repli : 11059801-f545-4b90-993f-ee8388b25b2b)
  let id = location.pathname.split('/').pop();
  if (!id || id.length < 20) id = '11059801-f545-4b90-993f-ee8388b25b2b';

  // 2. jeton de session (localStorage Open WebUI, avec repli JWT)
  let token = localStorage.getItem('token');
  if (!token || !token.startsWith('eyJ')) {
    for (const k of Object.keys(localStorage)) {
      const v = localStorage.getItem(k);
      if (v && v.startsWith('eyJ')) { token = v; break; }
    }
  }
  if (!token) {
    console.error('Jeton introuvable — reconnectez-vous sur chat.z.ai puis réexécutez le bloc.');
    return;
  }

  // 3. création/récupération du partage (route confirmée : POST-only, 405 en GET)
  const res = await fetch(`/api/v1/chats/${id}/share`, {
    method: 'POST',
    headers: { Authorization: `Bearer ${token}`, 'Content-Type': 'application/json' }
  });
  if (!res.ok) {
    console.error(`Échec API ${res.status} :`, (await res.text()).slice(0, 300));
    console.info('Si 401/403 : session expirée — rechargez la page et recommencez.');
    return;
  }
  const data = await res.json();
  const shareId = data.share_id || data.shareId || (data.chat && data.chat.share_id) || data.id;

  // 4. lien final
  console.log('share_id      :', shareId);
  console.log('%cLIEN DE PARTAGE : https://chat.z.ai/s/' + shareId,
              'font-weight:bold;font-size:1.1em;color:#0b804b');
})();
