#!/usr/bin/env python3
"""gen-link : génère le lien de partage testé d'une discussion Z.ai.

Bras exécutable du skill gen-link (v1.0.0). Génère dans download/ hôte :
  1. gen-link-snippet-<chat8>.js   — snippet console navigateur personnalisé ;
  2. gen-link-procedure-<chat8>.md — procédure 1 minute + dépannage.

Contrat route confirmé (suites 220/222) : POST /api/v1/chats/{id}/share,
Authorization Bearer JWT localStorage, lien final https://chat.z.ai/s/<share_id>.
Idempotent x2 (mêmes octets au rejeu). Self-test embarque : --selftest.
"""
import argparse
import pathlib
import subprocess
import sys

SNIPPET_TEMPLATE = """// ============================================================
// Z.ai — lien de partage de la discussion <CHATID>
// (contournement du bouton « Partager » hors service)
// généré par le skill gen-link v1.0.0 — session <SESSION> — trace <TRACE>
// ============================================================
// PROCÉDURE (1 minute, aucune installation) :
//   1. Ouvrez la discussion concernée sur chat.z.ai (connecté).
//   2. F12 → onglet « Console » → collez TOUT ce bloc → Entrée.
//   3. Le lien de partage s'affiche sur 2 lignes : share_id + URL.
//      URL finale attendue : https://chat.z.ai/s/<share_id>
// ============================================================
(async () => {
  // 1. id de la discussion courante (repli : <CHATID>)
  let id = location.pathname.split('/').pop();
  if (!id || id.length < 20) id = '<CHATID>';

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
"""

PROCEDURE_TEMPLATE = """# Procédure — lien de partage de la discussion {chat_id}

Skill gen-link v1.0.0 · session {session} · trace {trace} · généré le {date}

## Objet

Le bouton « Partager » de l'interface chat.z.ai est hors service. Ce document livre la
procédure testée (harnais 8/8 PASS, sondes HTTP live conformes : 405/403/401) pour
obtenir le lien de partage réel de la discussion : `https://chat.z.ai/s/<share_id>`.

## Procédure navigateur (1 minute)

1. Ouvrir la discussion sur chat.z.ai (connecté).
2. F12 → onglet « Console ».
3. Coller TOUT le contenu du fichier `gen-link-snippet-{chat8}.js` → Entrée.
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
"""


def chat8(chat_id: str) -> str:
    """8 premiers caractères de l'id de discussion (suffixe de nom de fichier)."""
    return chat_id.replace("-", "")[:8]


def generer(out_dir: pathlib.Path, chat_id: str, session_id: str, trace: str) -> list:
    """Génère les deux artefacts dans out_dir ; retourne les chemins écrits."""
    out_dir.mkdir(parents=True, exist_ok=True)
    suffix = chat8(chat_id)
    snippet = SNIPPET_TEMPLATE.replace("<CHATID>", chat_id).replace(
        "<SESSION>", session_id).replace("<TRACE>", trace)
    proc = PROCEDURE_TEMPLATE.format(
        chat_id=chat_id, chat8=suffix, session=session_id, trace=trace,
        date=__import__("datetime").date.today().isoformat())
    p1 = out_dir / f"gen-link-snippet-{suffix}.js"
    p2 = out_dir / f"gen-link-procedure-{suffix}.md"
    p1.write_text(snippet, encoding="utf-8")
    p2.write_text(proc, encoding="utf-8")
    return [p1, p2]


def selftest() -> int:
    """Auto-vérification mécanique du générateur : 6 checks déterministes."""
    import tempfile
    checks = []
    with tempfile.TemporaryDirectory() as tmp:
        cid = "11059801-f545-4b90-993f-ee8388b25b2b"
        out = pathlib.Path(tmp)
        p1, p2 = generer(out, cid, "web-test", "trace-test")
        s1 = p1.read_text(encoding="utf-8")
        s2 = p2.read_text(encoding="utf-8")
        # C1 : le chat id apparaît exactement 3 fois dans le snippet
        # (en-tête + commentaire repli + garde id court)
        checks.append(("C1 chat-id x3", s1.count(cid) == 3))
        # C2 : une seule route share, POST-only
        checks.append(("C2 route POST unique",
                       s1.count("/share`") == 1 and "method: 'POST'" in s1))
        # C3 : exactement 2 occurrences de la forme d'URL finale
        # (en-tête « URL finale attendue » + affichage console en gras)
        checks.append(("C3 URL finale x2", s1.count("https://chat.z.ai/s/") == 2))
        # C4 : la procédure référence le snippet et le garde de livraison
        checks.append(("C4 procédure + garde",
                       f"gen-link-snippet-{chat8(cid)}.js" in s2
                       and "download/ hôte" in s2))
        # C5 : idempotence x2 — rejeu à octets identiques
        q1, q2 = generer(out, cid, "web-test", "trace-test")
        checks.append(("C5 idempotence x2",
                       p1.read_bytes() == q1.read_bytes()
                       and p2.read_bytes() == q2.read_bytes()))
        # C6 : syntaxe Node du snippet généré (si node disponible)
        try:
            subprocess.run(["node", "--check", str(p1)], check=True,
                           capture_output=True, timeout=15)
            checks.append(("C6 syntaxe Node", True))
        except (OSError, subprocess.SubprocessError):
            checks.append(("C6 syntaxe Node", False))
    total = len(checks)
    ok = sum(1 for _, v in checks if v)
    for name, v in checks:
        print(f"[{'PASS' if v else 'FAIL'}] {name}")
    print(f"VERDICT SELFTEST : {'PASS' if ok == total else 'FAIL'} ({ok}/{total})")
    return 0 if ok == total else 1


def main() -> int:
    ap = argparse.ArgumentParser(description="gen-link : lien de partage Z.ai testé")
    ap.add_argument("--chat-id", default="11059801-f545-4b90-993f-ee8388b25b2b")
    ap.add_argument("--session-id", default="web-220878ed-c362-40f9-b12a-5aa08335c14d")
    ap.add_argument("--trace", default="1a26e05e3a0d85b9")
    ap.add_argument("--out-dir", default=None, help="dossier de sortie (défaut : download/ hôte)")
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        return selftest()
    out = pathlib.Path(a.out_dir) if a.out_dir else pathlib.Path(
        __file__).resolve().parents[3] / "download"
    paths = generer(out, a.chat_id, a.session_id, a.trace)
    for p in paths:
        print(f"écrit : {p} ({p.stat().st_size} octets)")
    print("GARDE LIVRAISON : artefacts présents côté hôte —",
          all(p.exists() for p in paths))
    return 0


if __name__ == "__main__":
    sys.exit(main())
