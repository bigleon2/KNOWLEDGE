// Harnais de test du skill gen-link — teste tout snippet gen-link en sandbox vm
// avec localStorage/location/fetch simulés (mocks fidèles au navigateur).
// Usage : node test-gen-link-harnais.js [--snippet <chemin>]
//   défaut : references/zai-share-snippet.js du skill.
// 8 cas (T1-T8), verdicts T1-T8, code retour 0 si tout PASS.
// Le chat_id de repli est extrait automatiquement du snippet testé.
const fs = require('fs');
const path = require('path');
const vm = require('vm');

const args = process.argv.slice(2);
const idx = args.indexOf('--snippet');
const SNIPPET_PATH = idx >= 0 && args[idx + 1]
  ? path.resolve(args[idx + 1])
  : path.join(__dirname, '..', 'references', 'zai-share-snippet.js');
const SNIPPET = fs.readFileSync(SNIPPET_PATH, 'utf8');
// chat_id de repli du snippet : `if (!id || id.length < 20) id = '<UUID>';`
const m = SNIPPET.match(/id = '([0-9a-f-]{20,})'/);
const CHAT_ID = m ? m[1] : '11059801-f545-4b90-993f-ee8388b25b2b';

const results = [];
function verdict(id, label, pass, detail) {
  results.push({ id, label, pass, detail });
  console.log(`[${pass ? 'PASS' : 'FAIL'}] ${id} ${label} — ${detail}`);
}

function runSnippet({ path: p = `/c/${CHAT_ID}`, store = {}, fetchImpl }) {
  const logs = [], errors = [], infos = [], fetchCalls = [];
  const storage = { ...store };
  const ls = {
    getItem: (k) => (k in storage ? storage[k] : null),
    setItem: (k, v) => { storage[k] = v; },
  };
  for (const [k, v] of Object.entries(storage)) {
    Object.defineProperty(ls, k, { value: v, enumerable: true, writable: true, configurable: true });
  }
  const sandbox = {
    location: { pathname: p },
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

(async () => {
  console.log(`snippet testé : ${SNIPPET_PATH}`);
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

  // T2 — repli JWT
  r = await runSnippet({
    store: { ui_settings: '{}', other: FAKE_JWT },
    fetchImpl: async () => RESP(200, { share_id: 'xyz789' }),
  });
  verdict('T2', 'repli JWT localStorage', r.logs.some((l) => l.includes('/s/xyz789')), 'jeton trouvé par balayage eyJ*');

  // T3 — aucun jeton
  r = await runSnippet({
    store: {},
    fetchImpl: async () => { throw new Error('fetch ne doit pas être appelé'); },
  });
  verdict('T3', 'jeton absent', r.errors.some((e) => e.includes('Jeton introuvable')) && r.fetchCalls.length === 0, 'erreur explicite, 0 fetch');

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
  verdict('T5', 'échec API 403', r.errors.some((e) => e.includes('403')) && r.infos.some((i) => i.includes('401/403')), 'branche erreur + conseil session expirée');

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

  // T8 — syntaxe
  verdict('T8', 'syntaxe node --check', (() => {
    const { execSync } = require('child_process');
    try { execSync(`node --check "${SNIPPET_PATH}"`); return true; }
    catch { return false; }
  })(), 'parse Node OK');

  const fails = results.filter((x) => !x.pass).length;
  console.log(`\nVERDICT GLOBAL : ${fails === 0 ? 'PASS' : 'FAIL'} (${results.length - fails}/${results.length})`);
  process.exit(fails === 0 ? 0 : 1);
})();
