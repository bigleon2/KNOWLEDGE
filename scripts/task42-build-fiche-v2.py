#!/usr/bin/env python3
"""Task 42 / suite 208 — fiche KPS FINALE v2 : design parent + RÈGLES D'ÉCRITURE (directive propriétaire).

Chaîne : le full stack kps-converter convertit la photo (chaîne S1-S7 → export JSON
RÉGÉNÉRÉ avec le chronométrage Méthodes et les règles d'écriture) ; le présent
renderer construit la fiche depuis CET EXPORT UNIQUEMENT (aucune invention).

Template : dérivé du générateur parent (scripts/task10-build-fiche.py — design
blue-tech, même structure, mêmes CSS). Différences v2 EXPLICITES (directive Task 42) :
  1. KPI cartouches : TAKT TIME 75 min (4500 s) · CYCLE TOTAL 38 min (2280 s)
     — chronométrages validés service Méthodes (plus « démonstration ») ;
     charge Cycle/Takt recalculée 50,7 %.
  2. Jauge : 50,7 % de charge — « 38 min / 75 min ».
  3. Couples CLE_DYN écrits en COULEUR (#475EF8 = rgb 71/94/248, canaux
     explicites de la directive) — classes .couple.
  4. « KAKU S » en MAJUSCULES et ROUGE (couleur de son KAKU) — classe .kaku.
  5. Segment D/F omis tant que la dimension douille/fourche n'est pas documentée
     sur la source (0 invention — plage source conservée en traçabilité).
Idempotent ×2 : mêmes fichiers à chaque re-jeu (rendu déterministe).
"""
import json
import os
import shutil
import sys

BASE = "/home/z/my-project"
EXPORT = f"{BASE}/download/conversion-kps-fullstack/fiche-kps-TA-S-3055-020-rev-D.json"
OUT_DIR = f"{BASE}/assets_tmp/task42"
IMG_DIR = f"{OUT_DIR}/img"
CAND_HTML = f"{OUT_DIR}/fiche-kps-v2-regles-ecriture.html"
CROPS = f"{BASE}/assets_tmp/task10-crops"
os.makedirs(IMG_DIR, exist_ok=True)

with open(EXPORT, encoding="utf-8") as f:
    d = json.load(f)

# ---- gardes : l'export doit porter le chronométrage Méthodes validé (directive) ----
assert d["taktTime"] == 4500, f"taktTime != 4500 s (75 min) — reçu {d['taktTime']}"
assert d["cycleTotal"] == 2280, f"cycleTotal != 2280 s (38 min) — reçu {d['cycleTotal']}"

CIRCLES = "①②③④⑤⑥⑦⑧⑨⑩"
COUPLE_RGB = "rgb(71, 94, 248)"  # canaux explicites directive (rouge=71, vert=94, bleu=248)


def fmt_duree(secondes):
    """< 60 s → « 45 s » ; multiple de 60 → « 75 min » ; sinon « 1 min 5 s » (miroir fmtDuree)."""
    if secondes < 60:
        return f"{secondes} s"
    min_, reste = divmod(secondes, 60)
    return f"{min_} min" if reste == 0 else f"{min_} min {reste} s"


def cercles_vers_marqueurs(txt):
    for i, c in enumerate(CIRCLES, start=1):
        txt = txt.replace(c, f"[{i}]")
    return txt


def colorer_couples(txt):
    """Règle 2 (directive Task 42) : les couples sont écrits en couleur —
    « 13 Nm (11,7 ~ 14,3 Nm) » → <span class="couple">…</span>."""
    import re
    return re.sub(
        r"(\d+(?:,\d+)?\s*Nm\s*\([^)]*Nm\))",
        r'<span class="couple">\1</span>',
        txt,
    )


def colorer_kaku(txt):
    """Règle 4 (directive Task 42) : « KAKU S » toujours en majuscules, dans la
    couleur de son KAKU (S = rouge)."""
    return txt.replace("KAKU S", '<span class="kaku">KAKU S</span>')


signataires = json.loads(d["signatairesJson"])
by_role = {s["role"]: s for s in signataires}


def tup(role):
    s = by_role[role]
    return (s["nom"], s["fonction"], s["date"])


etapes = sorted(d["etapes"], key=lambda e: e["ordre"])
cycle_kpi = d["cycleTotal"]      # 2280 s — chronométrage Méthodes (KPI + jauge)
takt_kpi = d["taktTime"]         # 4500 s
pct = round(cycle_kpi / takt_kpi * 1000) / 10  # 50.7 → « 50,7 »
pct_fr = str(pct).replace(".", ",")

HEADER = {
    "reference": "MO-MF-013-F", "dossier": "Dossier Caractéristiques",
    "modele": d["modele"], "numero": d["docNumber"], "qa": "6-425/430",
    "operation": d["titre"], "rev": d["revision"],
    "date": d["dateEffet"],
    "redacteur": tup("Rédacteur"), "approbateur": tup("Approbateur"),
    "verif1": tup("Vérificateur 1"), "verif2": tup("Vérificateur 2"),
    "takt": takt_kpi, "swip": d["swip"], "cycle": cycle_kpi,
    "anomalie": d["regleAnomalie"],
}
NOMENCLATURE = [(p["index"], p["reference"], p["designation"], p["quantite"])
                for p in sorted(d["nomenclature"], key=lambda p: p["index"])]
REVISIONS = [(r["rev"], r["date"], r["raison"], r["resp"])
             for r in json.loads(d["revisionsJson"])]

IMG_MAP = {1: "photo1-valve-bolt", 2: "photo2-hose-clamp", 3: "photo3-clamp-detail",
           4: "photo4-jointpipe", 5: "photo5-screw-m5"}
STEPS = []
for e in etapes:
    marque = cercles_vers_marqueurs(e["texte"])
    parts = sorted({CIRCLES.index(c) + 1 for c in e["texte"] if c in CIRCLES})
    STEPS.append({
        "n": e["ordre"], "img": IMG_MAP[e["ordre"]], "photo": f"Photo {e['ordre']}",
        "parts": parts,
        "seq": marque,
        "kp": colorer_couples(cercles_vers_marqueurs(e["pointCle"] or "")),
        "raison": e["raison"] or "",
        "ctrl": e["controle"] or "",
        "flag": e.get("qgFlag") or "Aucun",
        "t": (e["tempsManuel"], e["tempsMachine"], e["tempsMarche"]),
    })

IMGS = ["localisation-tank", "outillage-visses"] + [IMG_MAP[n] for n in sorted(IMG_MAP)]
for n in IMGS:
    shutil.copy2(f"{CROPS}/{n}.png", f"{IMG_DIR}/{n}.png")


# ---- segments de génération parent réutilisés VERBATIM (aucune recopie manuelle) ----
with open(f"{BASE}/scripts/task10-build-fiche.py", encoding="utf-8") as f:
    src = f.read()
seg_a_start = src.index("def cn(i):")
seg_rev = src.index("# ---- historique des révisions A-D")
SEG_A = src[seg_a_start:seg_rev]  # cn() + seq_html() + t_cell() + nomen_rows — data-driven

ns = {"HEADER": HEADER, "NOMENCLATURE": NOMENCLATURE, "os": os}
exec(SEG_A, ns)
cn, seq_html, t_cell, nomen_rows = ns["cn"], ns["seq_html"], ns["t_cell"], ns["nomen_rows"]

rev_rows = "".join(
    f'<tr><td class="c"><b>{r}</b></td><td class="mono">{dt}</td><td>{raison}</td><td class="mono">{resp}</td></tr>'
    for r, dt, raison, resp in REVISIONS)

step_rows = ""
for s in STEPS:
    badge = 'qg2' if s["flag"] == "QG2" else 'qgn'
    step_rows += f'''
<div class="op">
  <div class="op-img"><img src="img/{s["img"]}.png" alt="{s["photo"]}"><span class="ph">{s["photo"]}</span></div>
  <div class="op-seq"><div class="op-n">Op. {s["n"]}</div>
    <div class="op-txt">{seq_html(s["seq"])}</div>
    <div class="op-parts">pièces : {" ".join(cn(p) for p in s["parts"])}</div></div>
  <div class="op-kp"><span class="lbl">Point clé</span> {s["kp"]}<br><span class="lbl">Raison</span> {s["raison"]}</div>
  <div class="op-ctrl"><span class="lbl">Autocontrôle</span><br>{s["ctrl"]}<br><span class="flag {badge}">{s["flag"]}</span></div>
  <table class="t"><tr><th>Man.</th><th>Mach.</th><th>Marche</th><th>Σ s</th></tr>
    <tr>{t_cell(s["t"])}</tr></table>
</div>'''

# ---- template parent + insertions règles d'écriture (seuls les blocs touchés diffèrent) ----
with open(f"{BASE}/scripts/task10-build-fiche.py", encoding="utf-8") as f:
    src = f.read()
tpl_start = src.index('html = """<!DOCTYPE html>')
tpl_end = src.index('repl = {')
tpl = src[tpl_start + len('html = """'):tpl_end - 3]  # contenu HTML du template parent

# Différences v2 (directive Task 42) — remplacements chirurgicaux sur le template parent :
diffs = [
    # (0) polices EMBARQUÉES EN BASE64 : Inter + JetBrains Mono téléchargées une
    # fois pour toutes dans assets_tmp/task42/fonts/ (13 woff2), ré-injectées en
    # @font-face data: URI inline — HTML autonome (zéro dépendance réseau, zéro
    # fetch file:// que Paged.js ne sait pas faire), métriques identiques à la
    # parente (le repli Noto fait déborder la pagination Paged.js : 3 pages).
    (
        '<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700;800;900&family=JetBrains+Mono:wght@400;700&display=swap" rel="stylesheet">',
        "@@FONTS_INLINE@@",
    ),
    # (1) CSS : classes des règles d'écriture (couples #475EF8, KAKU rouge)
    (
        ".foot .dot{ color:var(--primary); }",
        ".foot .dot{ color:var(--primary); }\n"
        "/* règles d'écriture (directive Task 42) */\n"
        ".couple{ color:#475EF8; font-weight:800; } /* rgb(71, 94, 248) — canaux explicites directive */\n"
        ".kaku{ color:#FF0000; font-weight:800; } /* KAKU S = rouge (couleur de son KAKU) */",
    ),
    # (2) KPI : chronométrage Méthodes validé (plus « démonstration ») + charge 50,7 %
    (
        '<div class="kpi warn"><div class="k">Takt Time <small>(démonstration)</small></div><div class="v">150 <small>s</small></div></div>',
        '<div class="kpi ok"><div class="k">Takt Time <small>(chronométrage Méthodes)</small></div><div class="v">75 <small>min</small> <small>(4500 s)</small></div></div>',
    ),
    (
        '<div class="kpi"><div class="k">Cycle total (5 opérations)</div><div class="v">144 <small>s</small></div></div>',
        '<div class="kpi"><div class="k">CYCLE TOTAL (chronométrage Méthodes)</div><div class="v">38 <small>min</small> <small>(2280 s)</small></div></div>',
    ),
    (
        '<div class="kpi ok"><div class="k">Charge Cycle / Takt</div><div class="v">96 <small>%</small></div></div>',
        '<div class="kpi ok"><div class="k">Charge Cycle / Takt</div><div class="v">50,7 <small>%</small></div></div>',
    ),
    # (3) ligne de référence page 2 : Takt Méthodes
    (
        '<div class="ref">__NUMERO__ · rév D · Takt 150 s</div>',
        '<div class="ref">__NUMERO__ · rév D · Takt 75 min · CYCLE TOTAL 38 min (Méthodes)</div>',
    ),
    # (4) jauge : charge 50,7 % — 38 min / 75 min
    (
        "<span><b>Jauge Cycle vs Takt</b> — somme des temps 144 s pour un Takt de 150 s</span>",
        "<span><b>Jauge Cycle vs Takt</b> — CYCLE TOTAL 38 min (2280 s) pour un TAKT TIME de 75 min (4500 s) — chronométrages validés service Méthodes</span>",
    ),
    (
        '<span class="mono" style="color:var(--ok);font-weight:700">96 % de charge</span>',
        f'<span class="mono" style="color:var(--ok);font-weight:700">{pct_fr} % de charge</span>',
    ),
    (
        '<div class="gauge-bar"><div class="gauge-fill"></div><div class="gauge-lbl">144 s / 150 s</div><div class="gauge-tick"></div></div>',
        # NB : les VALEURS CSS s'écrivent avec un point (50.7%) ; l'affichage
        # texte reste français (« 50,7 % », « 38 min / 75 min »).
        f'<div class="gauge-bar"><div class="gauge-fill" style="width:{pct}%; border-radius:8px 0 0 8px"></div><div class="gauge-lbl" style="left:calc({pct}% - 52px)">38 min / 75 min</div><div class="gauge-tick"></div></div>',
    ),
    (
        "<div class=\"note\">Temps manuel / machine / marche = valeurs de démonstration du convertisseur (seed §4) — à remplacer par des chronométrages terrain avant usage production. Flags QG1/QG2/Pré. = convention qualité du site, à confirmer par le service Méthodes.</div>",
        "<div class=\"note\">TAKT TIME 75 min (4500 s) et CYCLE TOTAL 38 min (2280 s) : chronométrages validés par le service Méthodes. Temps manuel / machine / marche par opération = décompositions de démonstration parentes, chronométrages terrain requis. Couples CLE_DYN écrits en couleur (directive). Flags QG1/QG2/Pré. = convention qualité du site, à confirmer par le service Méthodes.</div>",
    ),
    # (5) pieds de page datés du jour v2
    ("<span>fiche KPS · page 1/2 · 2026-11-27</span>", "<span>fiche KPS v2 règles d'écriture · page 1/2 · 2026-12-23</span>"),
    ("<span>fiche KPS · page 2/2 · 2026-11-27</span>", "<span>fiche KPS v2 règles d'écriture · page 2/2 · 2026-12-23</span>"),
]
for ancien, nouveau in diffs:
    if ancien not in tpl:
        print(f"ERREUR : segment parent introuvable : {ancien[:60]}…")
        sys.exit(1)
    tpl = tpl.replace(ancien, nouveau, 1)

# ---- polices embarquées : gf.css local → @font-face data: URI inline ----
import base64
import re as _re
FONTS_DIR = f"{OUT_DIR}/fonts"
css_fonts = open(f"{FONTS_DIR}/gf.css", encoding="utf-8").read()


def _embed(m):
    nom = m.group(1)
    brut = open(f"{FONTS_DIR}/{nom}", "rb").read()
    return f"url(data:font/woff2;base64,{base64.b64encode(brut).decode()}) format('woff2')"


css_fonts = _re.sub(r"url\(\./([^)]+\.woff2)\)\s*format\('woff2'\)", _embed, css_fonts)
tpl = tpl.replace("@@FONTS_INLINE@@", f"<style>\n{css_fonts}\n</style>")

html = tpl
repl = {
    "__OPERATION__": HEADER["operation"].upper(),
    "__MODELE__": HEADER["modele"], "__NUMERO__": HEADER["numero"],
    "__QA__": HEADER["qa"], "__REF__": HEADER["reference"],
    "__DOSSIER__": HEADER["dossier"], "__DATE__": HEADER["date"],
    "__ANOMALIE__": HEADER["anomalie"],
    "__RED_N__": HEADER["redacteur"][0], "__RED_F__": HEADER["redacteur"][1], "__RED_D__": HEADER["redacteur"][2],
    "__APP_N__": HEADER["approbateur"][0], "__APP_F__": HEADER["approbateur"][1], "__APP_D__": HEADER["approbateur"][2],
    "__V1_N__": HEADER["verif1"][0], "__V1_F__": HEADER["verif1"][1], "__V1_D__": HEADER["verif1"][2],
    # règle 4 : « KAKU S » en majuscules + rouge (couleur de son KAKU)
    "__V2_N__": HEADER["verif2"][0], "__V2_F__": colorer_kaku(HEADER["verif2"][1]), "__V2_D__": HEADER["verif2"][2],
    "__NOMEN__": nomen_rows, "__STEPS__": step_rows, "__REVS__": rev_rows,
}
for k, v in repl.items():
    html = html.replace(k, v)

assert "__" not in html.replace("__proto__", ""), "jeton non remplacé"
with open(CAND_HTML, "w", encoding="utf-8") as f:
    f.write(html)

# ---- auto-contrôles du rendu (règles d'écriture, AVANT PDF) ----
import re as _re
# texte visible = HTML moins le bloc <style> et les balises — les noms de classes
# CSS (.kaku/.couple) ne sont pas du texte écrit, ils sortent du périmètre de la règle.
_style_avant = html.split("<style>")[0]
_texte_visible = _re.sub(r"<[^>]*>", " ", html.split("</style>")[-1]) + _style_avant
controles = {
    "KPI TAKT 75 min": "Takt Time <small>(chronométrage Méthodes)</small>" in html and ">75 <small>min</small>" in html,
    "KPI CYCLE TOTAL 38 min": "CYCLE TOTAL (chronométrage Méthodes)" in html and ">38 <small>min</small>" in html,
    "charge 50,7 %": "50,7 <small>%</small>" in html and f"{pct_fr} % de charge" in html,
    "couples colorés #475EF8": ".couple{ color:#475EF8" in html and '<span class="couple">13 Nm (11,7 ~ 14,3 Nm)</span>' in html and '<span class="couple">10 Nm (9 ~ 11 Nm)</span>' in html,
    "KAKU S rouge majuscule": '<span class="kaku">KAKU S</span>' in html and ".kaku{ color:#FF0000" in html,
    "zéro clé dynamométrique": "dynamom" not in html,
    "zéro kaku bas-de-casse (texte visible)": "kaku" not in _texte_visible,
    "écriture CLE_DYN étapes": "CLE_DYN - <span class=\"couple\">13 Nm" in html and "CLE_DYN - <span class=\"couple\">10 Nm" in html,
}
echecs = [k for k, ok in controles.items() if not ok]
print("=== AUTO-CONTRÔLES RENDU v2 (directive Task 42) ===")
for k, ok in controles.items():
    print(f"{'OK  ' if ok else 'FAIL'}  {k}")
print(f"HTML : {CAND_HTML} ({os.path.getsize(CAND_HTML)} octets)")
if echecs:
    print("ÉCHECS :", ", ".join(echecs))
    sys.exit(1)
print("VERDICT : 8/8 PASS")
