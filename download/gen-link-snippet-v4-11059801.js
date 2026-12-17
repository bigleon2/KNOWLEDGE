// ============================================================
// Z.ai — lien de partage de la discussion 11059801-f545-4b90-993f-ee8388b25b2b
// SNIPPET v4 (skill gen-link v2.1.0) — session web-220878ed-c362-40f9-b12a-5aa08335c14d — trace 1a2857b404f1e5f1 — 2026-12-18
// Voie 2 « Extraits DevTools » : F12 → Sources → Extraits → + Nouvel extrait →
// coller TOUT ce bloc → Ctrl+Entrée. L'éditeur d'extraits n'est JAMAIS soumis à la
// protection anti-collage de la console (aucune phrase d'autorisation à taper).
// URL finale attendue : https://chat.z.ai/s/<share_id>
// ============================================================
(async () => {
  try {
    // 0. garde d'origine : le bloc doit tourner sur chat.z.ai (même origine que l'API)
    if (location.origin && location.origin.indexOf('chat.z.ai') === -1) {
      alert('gen-link : mauvaise page — ouvrez https://chat.z.ai puis relancez ce bloc.');
      return;
    }

    // 1. id de la discussion courante : UUID cherché dans l'URL complète, sinon repli
    let id = null;
    try {
      const m = location.href.match(/[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}/i);
      if (m) id = m[0];
    } catch (e) { /* sans location.href : repli */ }
    if (!id) id = '11059801-f545-4b90-993f-ee8388b25b2b';

    // 2. jeton de session : localStorage « token », puis balayage localStorage + sessionStorage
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
      console.error('Jeton introuvable — reconnectez-vous sur chat.z.ai puis réexécutez le bloc.');
      alert('gen-link : jeton introuvable — reconnectez-vous sur chat.z.ai puis relancez.');
      return;
    }

    // 3. création/récupération du partage — route confirmée : POST-only (405 en GET), 403 sans auth
    //    v3 : erreurs réseau/5xx retentées automatiquement (panne 502 transitoire)
    //    v4 : délai d'attente 15 s (AbortController) — serveur muet → relance, pas de blocage
    const post = async () => {
      const ctrl = (typeof AbortController !== 'undefined') ? new AbortController() : null;
      const chrono = ctrl ? setTimeout(() => ctrl.abort(), 15000) : null;
      try {
        return await fetch('/api/v1/chats/' + id + '/share', {
          method: 'POST',
          headers: { Authorization: 'Bearer ' + token, 'Content-Type': 'application/json' },
          signal: ctrl ? ctrl.signal : undefined
        });
      } catch (e) {
        return { ok: false, status: 0, text: async () => String(e && e.message || e), json: async () => ({}) };
      } finally {
        if (chrono) clearTimeout(chrono);
      }
    };
    let res = await post();
    let essais = 0;
    while (!res.ok && (res.status === 0 || res.status >= 500) && essais < 2) {
      essais++;
      console.info('Serveur momentanément indisponible (' + (res.status || 'réseau') + ') — essai ' + essais + '/2 dans 2 s…');
      await new Promise((r) => setTimeout(r, 2000));
      res = await post();
    }
    if (!res.ok) {
      console.error('Échec API ' + res.status + ' :', (await res.text()).slice(0, 300));
      console.info('Si 401/403 : session expirée — rechargez la page et recommencez.');
      alert('gen-link : échec API ' + res.status + ' — si 401/403 : session expirée, rechargez la page et relancez.');
      return;
    }

    // 4. extraction du share_id (snake_case, camelCase, imbriqué, champ id)
    let data;
    try { data = await res.json(); } catch (e) { data = {}; }
    const shareId = data.share_id || data.shareId || (data.chat && data.chat.share_id) || data.id;
    if (!shareId) {
      console.error('Réponse inattendue de l\'API (aucun share_id) :', JSON.stringify(data).slice(0, 300));
      alert('gen-link : réponse inattendue de l\'API — détail dans la console (F12).');
      return;
    }

    // 5. affichage double : console (trace) + boîte copiable (aucun DevTools requis pour la lire)
    const lien = 'https://chat.z.ai/s/' + shareId;
    // v2.1.0 : auto-copie de meilleur effort dans le presse-papiers — échec toléré,
    // la boîte Ctrl+C reste la voie de repli (jamais d\'échec silencieux bloquant)
    let copie = false;
    try {
      if (typeof navigator !== 'undefined' && navigator.clipboard && navigator.clipboard.writeText) {
        await navigator.clipboard.writeText(lien);
        copie = true;
      }
    } catch (e) { copie = false; }
    console.log('share_id      :', shareId);
    console.log('%cLIEN DE PARTAGE : ' + lien, 'font-weight:bold;font-size:1.1em;color:#0b804b');
    if (copie) console.info('lien copié automatiquement dans le presse-papiers.');
    prompt((copie
      ? 'LIEN DE PARTAGE (discussion ' + id + ') — déjà copié (Ctrl+C si besoin), validez pour fermer :'
      : 'LIEN DE PARTAGE (discussion ' + id + ') — Ctrl+C pour copier, puis validez :'), lien);
  } catch (e) {
    console.error('Erreur gen-link :', e && e.message ? e.message : e);
    alert('gen-link : erreur inattendue — ' + (e && e.message ? e.message : e));
  }
})();
