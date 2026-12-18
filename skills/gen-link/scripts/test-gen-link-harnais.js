// Harnais v3 du skill gen-link — teste le snippet v4 ET le bookmarklet en sandbox vm
// avec localStorage/sessionStorage/location/fetch/alert/prompt/navigator simulés.
// Usage : node test-gen-link-harnais.js [--snippet <chemin>] [--bookmarklet <chemin>]
//   défauts : references/zai-share-snippet.js + references/zai-share-bookmarklet.txt
// 21 cas : T1-T14 (snippet, vm) + B1-B7 (bookmarklet structure + décodage).
// Nouveaux v2.1.0 : T10 auto-copie presse-papiers, T11 presse-papiers refusé,
// T12 délai 15 s dépassé → 2 relances → alerte, T13 garde d'origine,
// T14 priorité UUID du pathname, B6/B7 câblage AbortController + auto-copie.
// Code retour 0 si tout PASS. Le chat_id de repli est extrait automatiquement.
const fs = require('fs');
const path = require('path');
const vm = require('vm');
const os = require('os');
const { execSync } = require('child_process');

const args = process.argv.slice(2);
function argValue(name) {
  const i = args.indexOf(name);
  return i >= 0 && args[i + 1] ? path.resolve(args[i + 1]) : null;
}
const SNIPPET_PATH = argValue('--snippet')
  || path.join(__dirname, '..', 'references', 'zai-share-snippet.js');
const BOOKMARKLET_PATH = argValue('--bookmarklet')
  || path.join(__dirname, '..', 'references', 'zai-share-bookmarklet.txt');

const SNIPPET = fs.readFileSync(SNIPPET_PATH, 'utf8');
// chat_id de repli du snippet : `if (!id) id = '<UUID>';`
const m = SNIPPET.match(/id = '([0-9a-f-]{20,})'/);
const CHAT_ID = m ? m[1] : '11059801-f545-4b90-993f-ee8388b25b2b';

const results = [];
function verdict(id, label, pass, detail) {
  results.push({ id, label, pass, detail });
  console.log(`[${pass ? 'PASS' : 'FAIL'}] ${id} ${label} — ${detail}`);
}

function runSnippet({ path: p = `/c/${CHAT_ID}`, href, origin, store = {},
  fetchImpl, navigator: nav, instant = false }) {
  const logs = [], errors = [], infos = [], alerts = [], prompts = [], fetchCalls = [];
  const storage = { ...store };
  const ls = {
    getItem: (k) => (k in storage ? storage[k] : null),
    setItem: (k, v) => { storage[k] = v; },
  };
  for (const [k, v] of Object.entries(storage)) {
    Object.defineProperty(ls, k, { value: v, enumerable: true, writable: true, configurable: true });
  }
  const sandbox = {
    location: { pathname: p, href: href || `https://chat.z.ai${p}`, origin: origin || 'https://chat.z.ai' },
    localStorage: ls,
    sessionStorage: { getItem: () => null },
    fetch: (url, opts) => { fetchCalls.push({ url, opts }); return fetchImpl(url, opts); },
    alert: (msg) => { alerts.push(String(msg)); },
    prompt: (msg, def) => { prompts.push([String(msg), String(def)]); return null; },
    console: {
      log: (...a) => logs.push(a.join(' ')),
      error: (...a) => errors.push(a.join(' ')),
      info: (...a) => infos.push(a.join(' ')),
    },
    setTimeout: instant ? (fn) => { fn(); return 0; } : setTimeout,
    clearTimeout: () => {},
    AbortController: (typeof AbortController !== 'undefined') ? AbortController : undefined,
    navigator: nav,
    Promise,
  };
  vm.createContext(sandbox);
  vm.runInContext(SNIPPET, sandbox, { timeout: 5000 });
  return new Promise((resolve) => setTimeout(() => resolve({ logs, errors, infos, alerts, prompts, fetchCalls }), 50));
}

const RESP = (status, body) => ({
  ok: status >= 200 && status < 300,
  status,
  text: async () => (typeof body === 'string' ? body : JSON.stringify(body)),
  json: async () => (typeof body === 'string' ? JSON.parse(body) : body),
});

const FAKE_JWT = 'eyJhbGciOiJIUzI1NiJ9.eyJzdWIiOiJ0ZXN0In0.sig';

(async () => {
  console.log(`snippet testé      : ${SNIPPET_PATH}`);
  console.log(`bookmarklet testé  : ${BOOKMARKLET_PATH}`);
  console.log(`chat_id de repli détecté : ${CHAT_ID}\n`);

  // T1 — chemin nominal
  let r = await runSnippet({
    store: { token: FAKE_JWT },
    fetchImpl: async (url, opts) => {
      const ok = url === `/api/v1/chats/${CHAT_ID}/share` &&
        opts.method === 'POST' &&
        opts.headers.Authorization === `Bearer ${FAKE_JWT}`;
      return RESP(200, ok ? { share_id: 'abc123' } : { detail: 'bad' });
    },
  });
  verdict('T1', 'chemin nominal', r.logs.some((l) => l.includes('chat.z.ai/s/abc123')) &&
    r.fetchCalls.length === 1, `POST ${r.fetchCalls[0]?.opts?.method} ${r.fetchCalls[0]?.url}`);

  // T2 — repli JWT par balayage localStorage
  r = await runSnippet({
    store: { ui_settings: '{}', other: FAKE_JWT },
    fetchImpl: async () => RESP(200, { share_id: 'xyz789' }),
  });
  verdict('T2', 'repli JWT localStorage', r.logs.some((l) => l.includes('/s/xyz789')), 'jeton trouvé par balayage eyJ*');

  // T3 — aucun jeton (erreur console + boîte, 0 fetch)
  r = await runSnippet({
    store: {},
    fetchImpl: async () => { throw new Error('fetch ne doit pas être appelé'); },
  });
  verdict('T3', 'jeton absent', r.errors.some((e) => e.includes('Jeton introuvable')) &&
    r.fetchCalls.length === 0 && r.alerts.some((a) => a.includes('jeton introuvable')),
    'erreur console + boîte alert, 0 fetch');

  // T4 — token non-JWT + champ camelCase
  r = await runSnippet({
    store: { token: 'not-a-jwt', k2: FAKE_JWT },
    fetchImpl: async () => RESP(200, { shareId: 'camel1' }),
  });
  verdict('T4', 'token non-JWT -> repli + champ shareId camelCase', r.logs.some((l) => l.includes('/s/camel1')), 'balayage puis extraction camelCase');

  // T5 — échec API 403
  r = await runSnippet({
    store: { token: FAKE_JWT },
    fetchImpl: async () => RESP(403, { detail: 'Not authenticated' }),
  });
  verdict('T5', 'échec API 403', r.errors.some((e) => e.includes('403')) &&
    r.infos.some((i) => i.includes('401/403')) &&
    r.alerts.some((a) => a.includes('403')), 'branche erreur + conseil session expirée + boîte');

  // T6 — pathname court : repli id discussion
  r = await runSnippet({
    path: '/c/',
    store: { token: FAKE_JWT },
    fetchImpl: async (url) => RESP(200, url.includes(CHAT_ID) ? { id: 'idfield1' } : { detail: 'bad' }),
  });
  verdict('T6', 'id court -> repli id discussion', r.logs.some((l) => l.includes('/s/idfield1')), `POST sur ${CHAT_ID}`);

  // T7 — réponse imbriquée
  r = await runSnippet({
    store: { token: FAKE_JWT },
    fetchImpl: async () => RESP(200, { chat: { share_id: 'nested1' } }),
  });
  verdict('T7', 'réponse imbriquée chat.share_id', r.logs.some((l) => l.includes('/s/nested1')), 'extraction imbriquée');

  // T8 — syntaxe du snippet
  verdict('T8', 'syntaxe node --check', (() => {
    try { execSync(`node --check "${SNIPPET_PATH}"`); return true; }
    catch { return false; }
  })(), 'parse Node OK');

  // T9 — affichage copiable (prompt) : la boîte porte l'URL et nomme la discussion
  r = await runSnippet({
    store: { token: FAKE_JWT },
    fetchImpl: async () => RESP(200, { share_id: 'abc123' }),
  });
  verdict('T9', 'boîte copiable prompt()', r.prompts.length === 1 &&
    r.prompts[0][1].includes('chat.z.ai/s/abc123') &&
    r.prompts[0][0].includes('Ctrl+C') &&
    r.prompts[0][0].includes(CHAT_ID), 'URL présélectionnée + id affiché');

  // T10 — v2.1.0 auto-copie presse-papiers (autorise)
  const copied = [];
  r = await runSnippet({
    store: { token: FAKE_JWT },
    navigator: { clipboard: { writeText: async (t) => { copied.push(String(t)); } } },
    fetchImpl: async () => RESP(200, { share_id: 'cp1' }),
  });
  verdict('T10', 'auto-copie presse-papiers', r.prompts.length === 1 &&
    copied.length === 1 && copied[0] === 'https://chat.z.ai/s/cp1' &&
    r.prompts[0][0].includes('déjà copié') &&
    r.prompts[0][1].includes('chat.z.ai/s/cp1'),
    `writeText(${copied[0] || 'rien'}) + boîte « déjà copié »`);

  // T11 — v2.1.0 presse-papiers refusé : repli boîte Ctrl+C, flux complet
  r = await runSnippet({
    store: { token: FAKE_JWT },
    navigator: { clipboard: { writeText: async () => { throw new Error('denied'); } } },
    fetchImpl: async () => RESP(200, { share_id: 'cp2' }),
  });
  verdict('T11', 'presse-papiers refusé -> repli', r.prompts.length === 1 &&
    r.prompts[0][0].includes('Ctrl+C pour copier') &&
    !r.prompts[0][0].includes('déjà copié') &&
    r.prompts[0][1].includes('chat.z.ai/s/cp2'),
    'échec toléré : boîte Ctrl+C classique, aucun blocage');

  // T12 — v2.1.0 délai d'attente 15 s dépassé (serveur muet) : relances ×2 puis alerte
  // timers instantanés : l'abort (15 s) et les relances (2 s) sont simulés sans attente réelle
  r = await runSnippet({
    store: { token: FAKE_JWT },
    instant: true,
    fetchImpl: (url, opts) => new Promise((resolve, reject) => {
      const rej = () => reject(new Error('The operation was aborted'));
      if (opts && opts.signal && opts.signal.aborted) { rej(); return; }
      if (opts && opts.signal && opts.signal.addEventListener) opts.signal.addEventListener('abort', rej);
    }),
  });
  verdict('T12', 'délai 15 s dépassé -> relances -> alerte', r.fetchCalls.length === 3 &&
    r.infos.some((i) => i.includes('essai')) &&
    r.alerts.some((a) => a.includes('échec API 0')),
    `3 POST tentés (1 + 2 relances), signal d'abort transmis, boîte échec visible`);

  // T13 — garde d'origine : favori cliqué hors chat.z.ai
  r = await runSnippet({
    origin: 'https://exemple.fr',
    href: 'https://exemple.fr/c/autre',
    store: { token: FAKE_JWT },
    fetchImpl: async () => { throw new Error('fetch ne doit pas être appelé hors origine'); },
  });
  verdict('T13', 'garde d origine', r.alerts.some((a) => a.includes('mauvaise page')) &&
    r.fetchCalls.length === 0, 'alerte + 0 fetch hors chat.z.ai');

  // T14 — priorité à l'UUID du pathname (UUID parasite dans la query ignoré)
  const UUID_PARASITE = '99998888-7777-6666-5555-444433332211';
  r = await runSnippet({
    href: `https://chat.z.ai/c/${CHAT_ID}?ref=${UUID_PARASITE}`,
    store: { token: FAKE_JWT },
    fetchImpl: async (url) => RESP(200, url.includes(CHAT_ID) ? { share_id: 'path1' } : { detail: 'bad' }),
  });
  verdict('T14', 'priorité UUID du pathname', r.logs.some((l) => l.includes('/s/path1')) &&
    r.fetchCalls[0] && r.fetchCalls[0].url.includes(CHAT_ID) &&
    !r.fetchCalls[0].url.includes(UUID_PARASITE),
    `POST sur l'id du chemin, UUID de query écarté`);

  // B1..B7 — bookmarklet
  let bm = '';
  try { bm = fs.readFileSync(BOOKMARKLET_PATH, 'utf8').trim(); }
  catch { bm = ''; }
  verdict('B1', 'bookmarklet préfixe javascript:', bm.startsWith('javascript:'), bm ? `${bm.length} caractères` : 'fichier absent');

  const decoded = bm.startsWith('javascript:') ? decodeURIComponent(bm.slice('javascript:'.length)) : '';
  verdict('B2', 'bookmarklet décodage -> syntaxe Node', (() => {
    if (!decoded) return false;
    const tmp = path.join(os.tmpdir(), 'genlink-bm-check.js');
    fs.writeFileSync(tmp, decoded);
    try { execSync(`node --check "${tmp}"`); return true; }
    catch { return false; }
  })(), 'decodeURIComponent + node --check');

  verdict('B3', 'bookmarklet repli chat_id', decoded.includes(`'${CHAT_ID}'`),
    `repli ${CHAT_ID} présent dans le coeur décodé`);
  verdict('B4', 'bookmarklet route POST share',
    decoded.includes('/api/v1/chats/') && decoded.includes('/share') && decoded.includes('POST'),
    'POST /api/v1/chats/{id}/share présent');
  verdict('B5', 'bookmarklet boîte copiable prompt(',
    decoded.includes('prompt(') && decoded.includes('Ctrl+C'),
    'affichage prompt() copiable présent');
  verdict('B6', 'bookmarklet robustesse v2.1.0',
    decoded.includes('AbortController') && decoded.includes('clearTimeout') &&
    decoded.includes('15000') && decoded.includes('navigator.clipboard'),
    'délai 15 s (AbortController) + auto-copie câblés dans le coeur');
  verdict('B7', 'bookmarklet messages v2.1.0',
    decoded.includes('déjà copié') && decoded.includes('LIEN DE PARTAGE (discussion'),
    'message « déjà copié » + transparence id discussion');

  const fails = results.filter((x) => !x.pass).length;
  console.log(`\nVERDICT GLOBAL : ${fails === 0 ? 'PASS' : 'FAIL'} (${results.length - fails}/${results.length})`);
  process.exit(fails === 0 ? 0 : 1);
})();
