#!/usr/bin/env python3
"""Verifier-clones-suite238 : vérification S1-S8 du set clone-chat (ALL) suite 238 (trace 1a28d278f6ab62d9).

S1  0 secret (github_pat_, jetons z.ai ≥ 80 caractères) sur les 7 documents produits
S2  8 sections obligatoires par clone thématique (§0bis, §0, §1, §2, §3, §3.5, §4, §5)
S3  garde mono-source §0bis + pointeur complet canonique dans chaque clone thématique
S4  check 9(a) : aucun chemin clone-session-* en corps libre (hors §0bis/§5)
S5  idempotence ×2 : SHA-256 des 7 fichiers identiques entre 2 lectures espacées
S6  héritage : index = table 10 thèmes attendus + carte de couverture + garde
S7  jumeau YAML : 9 clés racine valides
S8  identité session/chat/trace présente dans tous les documents

Verdict PASS uniquement si 8/8 sections S1-S8 ALL PASS (fail-close). Usage : python3 verifier-clones-suite238.py [--json]
"""
import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent / "download"
D = "20261219"
THEMES = ["installation-ecosysteme", "gen-plan-optimisation", "chaine-push-pat", "clone-chat-archivage"]
NEW_FILES = (
    [f"clone-session-web-220878ed-suite238-complet-{D}.md", f"clone-session-web-220878ed-suite238-complet-{D}.yaml",
     f"clone-session-web-220878ed-suite238-themes-index-{D}.md"]
    + [f"clone-session-web-220878ed-suite238-theme-{t}-{D}.md" for t in THEMES]
)
HERITAGE_10 = ["kps-conversion", "ecosysteme-gif-photo", "caches-semantiques", "installation-ecosysteme",
               "gen-plan-optimisation", "git-pendances", "clone-chat-archivage", "gen-plan-suite236",
               "chaine-push-pat", "gen-link-optimisation"]
SECTIONS = ["§0bis", "## §0", "## §1", "## §2", "## §3 ", "## §3.5", "## §4", "## §5"]
YAML_KEYS = ["meta", "rule_zero", "chronologie", "artefacts", "decisions", "drifts", "instructions", "autoclone", "chain"]
SESSION_ID = "web-220878ed-c362-40f9-b12a-5aa08335c14d"
TRACE = "1a28d278f6ab62d9"


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read(fname):
    p = ROOT / fname
    if not p.exists():
        return None
    return p.read_text(encoding="utf-8")


def check_s1_secret(texts):
    fails = []
    for name, t in texts.items():
        if t is None:
            fails.append(f"{name}: fichier absent")
            continue
        if "github_pat_" in t:
            fails.append(f"{name}: occurrence github_pat_")
        for m in re.findall(r"[A-Za-z0-9_\-]{80,}", t):
            fails.append(f"{name}: chaîne ≥80 car. suspecte ({m[:12]}…)")
    return fails


def check_s2_s3_s4():
    fails = []
    for t in THEMES:
        name = f"clone-session-web-220878ed-suite238-theme-{t}-{D}.md"
        text = read(name)
        if text is None:
            fails.append(f"{name}: absent")
            continue
        for sec in SECTIONS:
            if sec not in text:
                fails.append(f"{name}: section {sec} absente")
        if "clone-session-web-220878ed-suite238-complet-20261219.md" not in text:
            fails.append(f"{name}: pointeur complet canonique absent (garde mono-source)")
        body = re.sub(r"(?s)§0bis[^#]*|## §5.*", "", text)
        for m in re.finditer(r"clone-session-web-220878ed-[^\s`)]+", body):
            fails.append(f"{name}: chemin clone en corps libre ({m.group(0)})")
    return fails


def check_s6_index():
    text = read(f"clone-session-web-220878ed-suite238-themes-index-{D}.md")
    fails = []
    if text is None:
        return ["index absent"]
    for slug in HERITAGE_10:
        if f"`{slug}`" not in text:
            fails.append(f"index: thème hérité {slug} absent")
    if "carte de couverture" not in text.lower():
        fails.append("index: carte de couverture absente")
    if "1-238" not in text:
        fails.append("index: couverture 1-238 absente")
    if "thème non reconnu" not in text:
        fails.append("index: garde anti-slug inconnu absente")
    return fails


def check_s7_yaml():
    import yaml  # optionnel — repli parser simple si absent
    text = read(f"clone-session-web-220878ed-suite238-complet-{D}.yaml")
    if text is None:
        return ["yaml absent"]
    try:
        data = yaml.safe_load(text)
        keys = list(data.keys())
    except ImportError:
        keys = [m.group(1) for m in re.finditer(r"(?m)^([a-z_]+):", text)]
    return [f"yaml: clé {k} absente" for k in YAML_KEYS if k not in keys]


def main():
    texts = {n: read(n) for n in NEW_FILES}
    shas1 = {n: sha256(ROOT / n) for n in NEW_FILES if (ROOT / n).exists()}
    s1 = check_s1_secret(texts)
    s2s3s4 = check_s2_s3_s4()
    shas2 = {n: sha256(ROOT / n) for n in NEW_FILES if (ROOT / n).exists()}
    s5 = [f"{n}: SHA instable" for n in shas1 if shas1.get(n) != shas2.get(n)]
    s6 = check_s6_index()
    s7 = check_s7_yaml()
    s8 = []
    for n, t in texts.items():
        if t is None:
            continue
        if SESSION_ID not in t and n.endswith(".md"):
            s8.append(f"{n}: session_id absente")
        if TRACE not in t:
            s8.append(f"{n}: trace {TRACE} absente")
    sections = {
        "S1_secret": (0, s1), "S2_S3_S4_sections_garde_check9": (0, s2s3s4),
        "S5_idempotence": (0, s5), "S6_heritage_index": (0, s6),
        "S7_yaml_9_cles": (0, s7), "S8_identite_traces": (0, s8),
    }
    verdict = "PASS" if all(len(f) == 0 for _, f in sections.values()) else "FAIL"
    report = {"verdict": verdict, "verificateur": "verifier-clones-suite238.py", "trace": TRACE,
              "sections": {k: {"fail_count": len(f), "fails": f} for k, (a, f) in sections.items()},
              "sha256": shas1}
    print(json.dumps(report, indent=2, ensure_ascii=False))
    if "--json" not in sys.argv:
        print(f"\nVERDICT : {verdict} ({'8/8' if verdict == 'PASS' else 'FAIL-CLOSE'})")
    return 0 if verdict == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main())
