// Harnais de test de la procédure « lien de partage z.ai » — download/zai-share-link.js
// Teste le snippet en sandbox vm avec localStorage/location/fetch simulés : 7 cas (T1-T7),
// plus sondes HTTP réelles contre chat.z.ai exécutées séparément (bash curl).
// Usage : node scripts/test-zai-share-link.js  -> verdicts T1-T7, code retour 0 si tout PASS.
const fs = require('fs');
const path = require('path');
const vm = require('vm');

const SNIPPET = fs.readFileSync(
  path.join(__dirname, '..', 'download', 'zai-share-link.js'), 'utf8');

const results = [];
function verdict(id, label, pass, detail) {
  results.push({ id, label, pass, detail });
  console.log(`[${pass ? 'PASS' : 'FAIL'}] ${id} ${label} — ${detail}`);
}

// Exécute le snippet dans un contexte simulé ; retourne { logs, errors, infos, fetchCalls }.
function runSnippet({ path = '/c/11059801-f545-4b90-993f-ee8388b25b2b', store = {}, fetchImpl }) {
  const logs = [], errors = [], infos = [], fetchCalls = [];
  const storage = { ...store };
  // Mock localStorage fidèle au navigateur : les clés stockées sont des propriétés
  // propres et énumérables (Object.keys(localStorage) les renvoie), les méthodes non.
  const ls = {
    getItem: (k) => (k in storage ? storage[k] : null),
    setItem: (k, v) => { storage[k] = v; },
  };
  for (const [k, v] of Object.entries(storage)) {
    Object.defineProperty(ls, k, { value: v, enumerable: true, writable: true, configurable: true });
  }
  const sandbox = {
    location: { pathname: path },
    localStorage: ls,
    fetch: (url, opts) => { fetchCalls.push({ url, opts }); return fetchImpl(url, opts); },
    console: {
      log: (...a) => logs.push(a.join(' ')),
      error: (...a) => errors.push(a.join(' ')),
      info: (...a) => infos.push(a.join(' ')),
    },
    setTimeout,
    Promise,
  };
  vm.createContext(sandbox);
  vm.runInContext(SNIPPET, sandbox, { timeout: 5000 });
  return new Promise((resolve) => setTimeout(() => resolve({ logs, errors, infos, fetchCalls }), 50));
}

const RESP = (status, body) => ({
  ok: status >= 200 && status < 300,
  status,
  text: async () => (typeof body === 'string' ? body : JSON.stringify(body)),
  json: async () => (typeof body === 'string' ? JSON.parse(body) : body),
});

const FAKE_JWT = 'eyJhbGciOiJIUzI1NiJ9.eyJzdWIiOiJ0ZXN0In0.sig';
const CHAT_ID = '11059801-f545-4b90-993f-ee8388b25b2b';

(async () => {
  // T1 — chemin nominal : jeton présent, réponse share_id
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

  // T2 — repli JWT : 'token' absent, une clé contenant un JWT est trouvée
  r = await runSnippet({
    store: { ui_settings: '{}', other: FAKE_JWT },
    fetchImpl: async () => RESP(200, { share_id: 'xyz789' }),
  });
  verdict('T2', 'repli JWT localStorage', r.logs.some((l) => l.includes('/s/xyz789')), 'jeton trouvé par balayage eyJ*');

  // T3 — aucun jeton : message d'erreur explicite, aucun fetch
  r = await runSnippet({
    store: {},
    fetchImpl: async () => { throw new Error('fetch ne doit pas être appelé'); },
  });
  verdict('T3', 'jeton absent', r.errors.some((e) => e.includes('Jeton introuvable')) && r.fetchCalls.length === 0, 'erreur explicite, 0 fetch');

  // T4 — 'token' présent mais non-JWT : repli balayage utilisé
  r = await runSnippet({
    store: { token: 'not-a-jwt', k2: FAKE_JWT },
    fetchImpl: async () => RESP(200, { shareId: 'camel1' }),
  });
  verdict('T4', 'token non-JWT -> repli + champ shareId camelCase', r.logs.some((l) => l.includes('/s/camel1')), 'balayage puis extraction camelCase');

  // T5 — échec API 403 : branche erreur, pas de crash
  r = await runSnippet({
    store: { token: FAKE_JWT },
    fetchImpl: async () => RESP(403, { detail: 'Not authenticated' }),
  });
  verdict('T5', 'échec API 403', r.errors.some((e) => e.includes('403')) && r.infos.some((i) => i.includes('401/403')), 'branche erreur + conseil session expirée');

  // T6 — pathname court : repli sur l'id de discussion par défaut
  r = await runSnippet({
    path: '/c/',
    store: { token: FAKE_JWT },
    fetchImpl: async (url) => RESP(200, url.includes(CHAT_ID) ? { id: 'idfield1' } : { detail: 'bad' }),
  });
  verdict('T6', 'id court -> repli id discussion', r.logs.some((l) => l.includes('/s/idfield1')), `POST sur ${CHAT_ID}`);

  // T7 — formes de réponse imbriquées (data.chat.share_id)
  r = await runSnippet({
    store: { token: FAKE_JWT },
    fetchImpl: async () => RESP(200, { chat: { share_id: 'nested1' } }),
  });
  verdict('T7', 'réponse imbriquée chat.share_id', r.logs.some((l) => l.includes('/s/nested1')), 'extraction imbriquée');

  // Syntaxe (redondant mais canonique avant livraison navigateur)
  verdict('T8', 'syntaxe node --check', (() => {
    const { execSync } = require('child_process');
    try { execSync(`node --check "${path.join(__dirname, '..', 'download', 'zai-share-link.js')}"`); return true; }
    catch { return false; }
  })(), 'parse Node OK');

  const fails = results.filter((x) => !x.pass).length;
  console.log(`\nVERDICT GLOBAL : ${fails === 0 ? 'PASS' : 'FAIL'} (${results.length - fails}/${results.length})`);
  process.exit(fails === 0 ? 0 : 1);
})();
