#!/usr/bin/env python3
"""gen-link v2.1.0 : génère le kit de partage d'une discussion Z.ai SANS console.

Bras exécutable du skill gen-link (v2.1.0, suite 230 — 2026-12-18). Voie console
abandonnée (3 échecs suites 225/227/228 : la garde anti-collage Edge a refusé la
phrase EN « allow pasting » ET la phrase FR « autoriser le collage »). Génère dans
download/ hôte trois artefacts :

  1. gen-link-bookmarklet-v4-<chat8>.url.txt — Voie 1 (canonique) : favori
     « gen-link », installation unique 30 s, ensuite 1 clic par discussion ;
     zéro DevTools, zéro phrase d'autorisation ; le lien s'affiche dans une
     boîte copiable (prompt) sur la page.
  2. gen-link-snippet-v4-<chat8>.js — Voie 2 « Extraits DevTools » : collage
     dans l'éditeur d'extraits (jamais soumis à la garde anti-collage).
  3. gen-link-installation-v4-<chat8>.md — guide installation unique + usage
     1 clic + voies de repli + dépannage.

v2.1.0 (capture n°4 = preuve réelle du favori) : auto-copie de meilleur effort dans
le presse-papiers (échec toléré, la boîte Ctrl+C reste la voie) + délai d'attente
15 s sur le POST (AbortController : un serveur muet déclenche la relance au lieu
de bloquer indéfiniment).

Contrat route confirmé (suites 220/222) : POST /api/v1/chats/{id}/share,
Authorization Bearer JWT localStorage, lien final https://chat.z.ai/s/<share_id>.
Idempotent x2 (mêmes octets au rejeu). Self-test embarqué : --selftest.
"""
import argparse
import pathlib
import subprocess
import sys
from datetime import date
from urllib.parse import quote, unquote

SNIPPET_TEMPLATE = r"""// ============================================================
// Z.ai — lien de partage de la discussion <CHATID>
// SNIPPET v4 (skill gen-link v2.1.0) — session <SESSION> — trace <TRACE> — <DATE>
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
    if (!id) id = '<CHATID>';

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
    // la boîte Ctrl+C reste la voie de repli (jamais d'échec silencieux bloquant)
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
"""

# Coeur compact du bookmarklet v4 (même logique que le snippet, repli <CHATID>).
BOOKMARKLET_CORE = (
    "(async()=>{try{"
    "if(location.origin&&location.origin.indexOf('chat.z.ai')===-1)"
    "{alert('gen-link : mauvaise page — ouvrez https://chat.z.ai puis cliquez à nouveau.');return}"
    "let id=null;try{const m=location.href.match(/[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}/i);if(m)id=m[0]}catch(e){}"
    "if(!id)id='<CHATID>';"
    "let t=localStorage.getItem('token');"
    "if(!t||!t.startsWith('eyJ')){for(const k of Object.keys(localStorage)){const v=localStorage.getItem(k);if(v&&v.startsWith('eyJ')){t=v;break}}}"
    "if(!t||!t.startsWith('eyJ')){try{if(typeof sessionStorage!=='undefined'&&sessionStorage)"
    "{for(const k of Object.keys(sessionStorage)){const v=sessionStorage.getItem(k);if(v&&v.startsWith('eyJ')){t=v;break}}}}catch(e){}}"
    "if(!t||!t.startsWith('eyJ'))"
    "{console.error('Jeton introuvable — reconnectez-vous sur chat.z.ai puis cliquez à nouveau.');"
    "alert('gen-link : jeton introuvable — reconnectez-vous sur chat.z.ai puis cliquez à nouveau.');return}"
    "const post=async()=>{const c=(typeof AbortController!=='undefined')?new AbortController():null;"
    "const h=c?setTimeout(()=>c.abort(),15000):null;"
    "try{return await fetch('/api/v1/chats/'+id+'/share',"
    "{method:'POST',headers:{Authorization:'Bearer '+t,'Content-Type':'application/json'},signal:c?c.signal:undefined})}"
    "catch(e){return{ok:false,status:0,text:async()=>String(e&&e.message||e),json:async()=>({})}}"
    "finally{if(h)clearTimeout(h)}};"
    "let res=await post(),n=0;"
    "while(!res.ok&&(res.status===0||res.status>=500)&&n<2){n++;"
    "console.info('Serveur momentanément indisponible ('+(res.status||'réseau')+') — essai '+n+'/2 dans 2 s…');"
    "await new Promise(r=>setTimeout(r,2000));res=await post()}"
    "if(!res.ok){console.error('Échec API '+res.status+' :',(await res.text()).slice(0,300));"
    "console.info('Si 401/403 : session expirée — rechargez la page et recommencez.');"
    "alert('gen-link : échec API '+res.status+' — si 401/403 : session expirée, rechargez la page et cliquez à nouveau.');return}"
    "let d;try{d=await res.json()}catch(e){d={}}"
    "const sid=d.share_id||d.shareId||(d.chat&&d.chat.share_id)||d.id;"
    "if(!sid){console.error('Réponse inattendue API (aucun share_id) :',JSON.stringify(d).slice(0,300));"
    "alert('gen-link : réponse inattendue API — détail dans la console (F12).');return}"
    "const lien='https://chat.z.ai/s/'+sid;"
    "let cp=false;try{if(typeof navigator!=='undefined'&&navigator.clipboard&&navigator.clipboard.writeText)"
    "{await navigator.clipboard.writeText(lien);cp=true}}catch(e){}"
    "console.log('share_id      :',sid);"
    "console.log('%cLIEN DE PARTAGE : '+lien,'font-weight:bold;font-size:1.1em;color:#0b804b');"
    "if(cp)console.info('lien copié automatiquement dans le presse-papiers.');"
    "prompt(cp?'LIEN DE PARTAGE (discussion '+id+') — déjà copié (Ctrl+C si besoin), validez pour fermer :'"
    ":'LIEN DE PARTAGE (discussion '+id+') — Ctrl+C pour copier, puis validez :',lien)"
    "}catch(e){console.error('Erreur gen-link :',e&&e.message?e.message:e);"
    "alert('gen-link : erreur inattendue — '+(e&&e.message?e.message:e))}})();"
)

INSTALLATION_TEMPLATE = """# gen-link v2.1.0 — installation unique (30 s), puis 1 clic par discussion

**Discussion** : {chat_id} · **Session** : {session} · **Trace** : {trace} · **Date** : {date}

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

1. Ouvrez le fichier `download/gen-link-bookmarklet-v4-{chat8}.url.txt` et **copiez
   TOUTE sa ligne unique** (elle commence par `javascript:` — c'est normal,
   {taille} caractères environ).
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
(détectée dans l'URL de la page ; repli : la discussion {chat_id} de cette session).
En cas de doute : l'URL de la page ouverte doit contenir l'id affiché.

## Voie 2 — Extraits DevTools (si vous préférez F12)

1. **F12** → onglet **Sources** → colonne de gauche **Extraits** (sinon :
   ⋯ → Plus d'outils → Extraits).
2. **+ Nouvel extrait** → nommez-le `gen-link` → **collez TOUT le contenu** de
   `download/gen-link-snippet-v4-{chat8}.js` (aucune phrase d'autorisation demandée).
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

Le POST réel vers `/api/v1/chats/{{id}}/share` exige le jeton de votre session : il
n'est exécutable que dans VOTRE navigateur (aucun jeton de session dans le sandbox de
l'assistant, et aucun jeton ne doit jamais lui être transmis). Le favori « gen-link »
exécute ce POST pour vous en 1 clic — c'est la partie « dès que j'exécute gen-link » :
le skill prépare et valide tout, votre clic fait l'appel réel.
"""


def chat8(chat_id: str) -> str:
    """8 premiers caractères de l'id de discussion (suffixe de nom de fichier)."""
    return chat_id.replace("-", "")[:8]


def render_snippet(chat_id: str, session_id: str, trace: str,
                   jour: str = None) -> str:
    """Rend le snippet v3 « Extraits » personnalisé (chaîne, aucun fichier écrit)."""
    jour = jour or date.today().isoformat()
    return (SNIPPET_TEMPLATE
            .replace("<CHATID>", chat_id)
            .replace("<SESSION>", session_id)
            .replace("<TRACE>", trace)
            .replace("<DATE>", jour))


def render_bookmarklet(chat_id: str) -> str:
    """Rend la ligne unique du bookmarklet (javascript: + coeur encodé)."""
    core = BOOKMARKLET_CORE.replace("<CHATID>", chat_id)
    return "javascript:" + quote(core, safe="")


def render_installation(chat_id: str, session_id: str, trace: str,
                        taille: int, jour: str = None) -> str:
    """Rend le guide d'installation / usage."""
    jour = jour or date.today().isoformat()
    return INSTALLATION_TEMPLATE.format(
        chat_id=chat_id, chat8=chat8(chat_id), session=session_id,
        trace=trace, date=jour, taille=taille)


def generer(out_dir: pathlib.Path, chat_id: str, session_id: str,
            trace: str, jour: str = None) -> list:
    """Génère les trois artefacts dans out_dir ; retourne les chemins écrits."""
    jour = jour or date.today().isoformat()
    out_dir.mkdir(parents=True, exist_ok=True)
    suffix = chat8(chat_id)
    snippet = render_snippet(chat_id, session_id, trace, jour=jour)
    bookmarklet = render_bookmarklet(chat_id)
    installation = render_installation(chat_id, session_id, trace,
                                       taille=len(bookmarklet), jour=jour)
    p1 = out_dir / f"gen-link-snippet-v4-{suffix}.js"
    p2 = out_dir / f"gen-link-bookmarklet-v4-{suffix}.url.txt"
    p3 = out_dir / f"gen-link-installation-v4-{suffix}.md"
    p1.write_text(snippet, encoding="utf-8")
    p2.write_text(bookmarklet, encoding="utf-8")
    p3.write_text(installation, encoding="utf-8")
    return [p1, p2, p3]


def _node_check_ok(path: pathlib.Path) -> bool:
    """node --check sur un fichier JS ; True si syntaxe valide (ou node absent ignoré)."""
    try:
        subprocess.run(["node", "--check", str(path)], check=True,
                       capture_output=True, timeout=15)
        return True
    except (OSError, subprocess.SubprocessError):
        return False


def _decode_bookmarklet_ok(path: pathlib.Path, tmp: pathlib.Path) -> bool:
    """Décode le bookmarklet (decodeURIComponent équivalent) et vérifie la syntaxe."""
    import urllib.parse
    content = path.read_text(encoding="utf-8").strip()
    if not content.startswith("javascript:"):
        return False
    core = urllib.parse.unquote(content[len("javascript:"):])
    decoded = tmp / "bookmarklet-decode-check.js"
    decoded.write_text(core, encoding="utf-8")
    return _node_check_ok(decoded)


def selftest() -> int:
    """Auto-vérification mécanique du générateur : 8 checks déterministes."""
    import tempfile
    checks = []
    with tempfile.TemporaryDirectory() as tmp:
        tmp_path = pathlib.Path(tmp)
        cid = "11059801-f545-4b90-993f-ee8388b25b2b"
        p1, p2, p3 = generer(tmp_path, cid, "web-test", "trace-test")
        s1 = p1.read_text(encoding="utf-8")
        s2 = p2.read_text(encoding="utf-8")
        s3 = p3.read_text(encoding="utf-8")
        # C1 : le chat id apparaît exactement 2 fois dans le snippet
        # (en-tête + garde de repli)
        checks.append(("C1 chat-id x2 snippet", s1.count(cid) == 2))
        # C2 : une seule route share, POST-only
        checks.append(("C2 route POST unique",
                       s1.count("/share'") == 1
                       and "method: 'POST'" in s1))
        # C3 : exactement 2 occurrences de l'URL finale dans le snippet
        # (en-tête « URL finale attendue » + affichage console en gras)
        checks.append(("C3 URL finale x2", s1.count("https://chat.z.ai/s/") == 2))
        # C4 : le guide référence le bookmarklet + la garde download/ hôte
        checks.append(("C4 guide + garde",
                       f"gen-link-bookmarklet-v4-{chat8(cid)}.url.txt" in s3
                       and "download/" in s3))
        # C5 : idempotence x2 — rejeu à octets identiques
        q1, q2, q3 = generer(tmp_path, cid, "web-test", "trace-test")
        checks.append(("C5 idempotence x2",
                       p1.read_bytes() == q1.read_bytes()
                       and p2.read_bytes() == q2.read_bytes()
                       and p3.read_bytes() == q3.read_bytes()))
        # C6 : syntaxe Node du snippet généré
        checks.append(("C6 syntaxe Node snippet", _node_check_ok(p1)))
        # C7 : bookmarklet — préfixe javascript:, décodage valide, repli présent
        checks.append(("C7 bookmarklet complet",
                       s2.startswith("javascript:")
                       and s2.count(cid) >= 1
                       and _decode_bookmarklet_ok(p2, tmp_path)))
        # C8 : robustesse réseau v2.1.0 — délai d'attente + auto-copie présents partout
        bm_core = unquote(s2[len("javascript:"):])
        checks.append(("C8 robustesse v2.1.0",
                       'AbortController' in s1 and 'clearTimeout' in s1
                       and 'navigator.clipboard' in s1 and 'déjà copié' in s1
                       and 'AbortController' in bm_core
                       and 'navigator.clipboard' in bm_core))
    total = len(checks)
    ok = sum(1 for _, v in checks if v)
    for name, v in checks:
        print(f"[{'PASS' if v else 'FAIL'}] {name}")
    print(f"VERDICT SELFTEST : {'PASS' if ok == total else 'FAIL'} ({ok}/{total})")
    return 0 if ok == total else 1


def main() -> int:
    ap = argparse.ArgumentParser(
        description="gen-link v2.1.0 : kit de partage Z.ai sans console")
    ap.add_argument("--chat-id", default="11059801-f545-4b90-993f-ee8388b25b2b")
    ap.add_argument("--session-id",
                    default="web-220878ed-c362-40f9-b12a-5aa08335c14d")
    ap.add_argument("--trace", default="1a2857b404f1e5f1")
    ap.add_argument("--date", default=None,
                    help="date de génération YYYY-MM-DD (défaut : date du jour)")
    ap.add_argument("--out-dir", default=None,
                    help="dossier de sortie (défaut : download/ hôte)")
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        return selftest()
    out = pathlib.Path(a.out_dir) if a.out_dir else pathlib.Path(
        __file__).resolve().parents[3] / "download"
    paths = generer(out, a.chat_id, a.session_id, a.trace, jour=a.date)
    for p in paths:
        print(f"écrit : {p} ({p.stat().st_size} octets)")
    print("GARDE LIVRAISON : artefacts présents côté hôte —",
          all(p.exists() for p in paths))
    return 0


if __name__ == "__main__":
    sys.exit(main())
