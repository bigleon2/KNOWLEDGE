#!/usr/bin/env python3
"""Test fonctionnel complet du skill gen-link (Task 59 / suite 224).

Batterie de tests fonctionnels + protocoles sur le skill gen-link v1.0.0 :
  F01-F03  protocoles SKILL.md (frontmatter, §0 SHARED, sections canoniques)
  F04-F09  fonctionnel (selftest, génération E2E, idempotence, contenu, harnais x2)
  F10-F12  garde de livraison hôte + evals + référence canonique
  F13-F14  discipline 0-jeton + inscription registre KB (KNOWLEDGE.md)
  F15-F18  alignement scripts, chemin de sortie hôte, langue FR, personnalisation
Verdict global PASS si tous les checks PASS. Rejeu x2 attendu (idempotent).
Usage : python3 scripts/test-gen-link-fonctionnel.py [--selftest]
"""

# ⚙️ CONTEXTE SYSTÈME — Écosystème Knowledge (SHARED v1.7.50)
# SKILLS_ROOT = skills/ | KB_PATH = skills/KNOWLEDGE.md | PROFILE = NORMAL
# Conventions : kebab-case | semver | #token | {{VARIABLE}} | @historique/ (archive R4)
# Règle Zéro : skills auto-contenus, KB source de vérité, dépendances YAML.
# Langue : FRANÇAIS exclusif pour les échanges avec le propriétaire (règle d'or n°6 gen-plan — dès le premier mot de toute session ou reprise, aucune dérive).
# Règles d'or & lecture SHARED à l'exécution (SHARED §9) : tout élément exécuté lit le §0, ses sections dédiées du PM SHARED (§3/§4/§7) et les règles d'or (résumé §9 — canonique gen-plan §1.5).
# Référence canonique skill/agent (SHARED §0/§1.2) : « mon skill X »/« mon agent X » = forme installée skills/X/ à la racine, JAMAIS le PM du corpus @mon-ecosysteme/ (ex-@PM-SKILLS/).

import json
import pathlib
import re
import subprocess
import sys
import tempfile

SKILL_ROOT = pathlib.Path(__file__).resolve().parents[1] / "skills" / "gen-link"
REPO_ROOT = pathlib.Path(__file__).resolve().parents[1]
HOST_DOWNLOAD = pathlib.Path("/home/z/my-project/download")
GEN = SKILL_ROOT / "scripts" / "generer-lien-partage.py"
HARNAIS = SKILL_ROOT / "scripts" / "test-gen-link-harnais.js"
CHAT_ID = "11059801-f545-4b90-993f-ee8388b25b2b"

results = []


def verdict(cid, label, ok, detail=""):
    results.append((cid, label, ok, detail))
    print(f"[{'PASS' if ok else 'FAIL'}] {cid} {label}{' — ' + detail if detail else ''}")


def run(cmd, **kw):
    return subprocess.run(cmd, capture_output=True, text=True, timeout=120, **kw)


def batterie() -> int:
    skill_md = (SKILL_ROOT / "SKILL.md").read_text(encoding="utf-8")

    # ---- F01 frontmatter ----
    m = re.match(r"^---\n(.*?)\n---\n", skill_md, re.DOTALL)
    fm_ok = False
    if m:
        fm = m.group(1)
        fm_ok = ("name: gen-link" in fm
                 and re.search(r"^version: \d+\.\d+\.\d+$", fm, re.MULTILINE) is not None
                 and "description:" in fm and "tags:" in fm)
    verdict("F01", "frontmatter SKILL.md (name, semver, description, tags)", fm_ok)

    # ---- F02 §0 SHARED ----
    verdict("F02", "en-tête §0 Contexte Système SHARED présent",
            "## §0 — Contexte Système (SHARED v" in skill_md)

    # ---- F03 sections canoniques ----
    sections = ["## Mission", "## Déclencheurs", "## Mode unique",
                "## Validation mécanique avant livraison (obligatoire)",
                "## Garde anti-erreur d'ouverture (racine 2026-12-13)",
                "## Limites honnêtes"]
    manquantes = [s for s in sections if s not in skill_md]
    verdict("F03", "sections canoniques SKILL.md (6)", not manquantes,
            "manquantes: " + ", ".join(manquantes) if manquantes else "6/6")

    # ---- F04 selftest générateur 6/6 ----
    r = run(["python3", str(GEN), "--selftest"])
    verdict("F04", "selftest générateur 6/6",
            r.returncode == 0 and "VERDICT SELFTEST : PASS (6/6)" in r.stdout,
            f"rc={r.returncode}")

    # ---- F05 + F06 génération E2E idempotente (répertoire temporaire) ----
    with tempfile.TemporaryDirectory(dir="/home/z/my-project") as tmp:
        tmpd = str(pathlib.Path(tmp) / "out")
        r1 = run(["python3", str(GEN), "--chat-id", CHAT_ID,
                  "--trace", "test-fonctionnel-suite224", "--out-dir", tmpd])
        paths = sorted(pathlib.Path(tmpd).glob("gen-link-*"))
        ok5 = (r1.returncode == 0 and len(paths) == 2
               and any(p.name.endswith("snippet-11059801.js") for p in paths)
               and any(p.name.endswith("procedure-11059801.md") for p in paths))
        verdict("F05", "génération E2E : 2 artefacts nommés chat8", ok5,
                f"{len(paths)} artefact(s)")
        sha1 = {p.name: p.read_bytes() for p in paths}
        run(["python3", str(GEN), "--chat-id", CHAT_ID,
             "--trace", "test-fonctionnel-suite224", "--out-dir", tmpd])
        sha2 = {p.name: p.read_bytes() for p in paths}
        verdict("F06", "idempotence x2 (octets identiques)", sha1 == sha2)

        # ---- F07 contenu snippet ----
        s1 = next(p for p in paths if "snippet" in p.name).read_text(encoding="utf-8")
        verdict("F07", "contenu snippet : chat-id x3, POST unique, URL finale x2",
                s1.count(CHAT_ID) == 3 and s1.count("/share`") == 1
                and "method: 'POST'" in s1 and s1.count("https://chat.z.ai/s/") == 2)

        # ---- F08 contenu procédure ----
        s2 = next(p for p in paths if "procedure" in p.name).read_text(encoding="utf-8")
        verdict("F08", "procédure : snippet référencé, dépannage 401/403, forme lien",
                "gen-link-snippet-11059801.js" in s2 and "401/403" in s2
                and "chat.z.ai/s/<share_id>" in s2)

        # ---- F09 harnais 8/8 x2 sur le snippet généré ----
        snip = str(next(p for p in paths if "snippet" in p.name))
        h1 = run(["node", str(HARNAIS), "--snippet", snip])
        h2 = run(["node", str(HARNAIS), "--snippet", snip])
        verdict("F09", "harnais adaptatif 8/8 x2",
                h1.returncode == 0 and h2.returncode == 0
                and "PASS (8/8)" in h1.stdout and "PASS (8/8)" in h2.stdout)

    # ---- F10 garde anti-erreur : artefacts dans le download/ hôte ----
    garde_dans_skill = "/home/z/my-project/download/" in skill_md
    artefacts_hote = all((HOST_DOWNLOAD / f).exists() for f in (
        "gen-link-snippet-11059801.js", "gen-link-procedure-11059801.md"))
    verdict("F10", "garde anti-erreur d'ouverture : artefacts présents côté hôte",
            garde_dans_skill and artefacts_hote,
            "garde encodée + 2 artefacts hôtels présents" if garde_dans_skill and artefacts_hote else "")

    # ---- F11 evals valides ----
    try:
        ev = json.loads((SKILL_ROOT / "evals" / "evals.json").read_text(encoding="utf-8"))
        te = json.loads((SKILL_ROOT / "evals" / "trigger_evals.json").read_text(encoding="utf-8"))
        ok11 = bool(ev) and bool(te)
    except (ValueError, OSError):
        ok11 = False
    verdict("F11", "evals.json + trigger_evals.json valides et non vides", ok11)

    # ---- F12 référence canonique ----
    try:
        ref = (SKILL_ROOT / "references" / "zai-share-snippet.js").read_text(encoding="utf-8")
        ok12 = "/api/v1/chats/" in ref and "eyJ" in ref and "method: 'POST'" in ref
    except OSError:
        ok12 = False
    verdict("F12", "référence canonique zai-share-snippet.js (route + repli JWT)", ok12)

    # ---- F13 discipline 0-jeton dans l'arbre du skill ----
    jetons = []
    for f in SKILL_ROOT.rglob("*"):
        if f.is_file():
            txt = f.read_text(encoding="utf-8", errors="ignore")
            for pat in (r"ghp_[A-Za-z0-9]{30,}", r"github_pat_[A-Za-z0-9_]{30,}",
                        r"eyJ[A-Za-z0-9_-]{25,}\.[A-Za-z0-9_-]{25,}"):
                if re.search(pat, txt):
                    jetons.append(f.name)
    verdict("F13", "0 jeton réel dans l'arbre du skill (KO-L009)", not jetons,
            "fichiers: " + ", ".join(set(jetons)) if jetons else "")

    # ---- F14 inscription registre KB ----
    kb = (REPO_ROOT / "skills" / "KNOWLEDGE.md").read_text(encoding="utf-8")
    verdict("F14", "gen-link inscrit au registre KB (skills/KNOWLEDGE.md)",
            "## gen-link v" in kb,
            "entrée registre absente — correction requise" if "## gen-link v" not in kb else "")

    # ---- F15 scripts exécutables et alignés ----
    ok15 = True
    try:
        import py_compile
        py_compile.compile(str(GEN), doraise=True)
    except py_compile.PyCompileError:
        ok15 = False
    if run(["node", "--check", str(HARNAIS)]).returncode != 0:
        ok15 = False
    # aucun marqueur SHARED divergent dans les scripts (alignement sweep §0)
    for f in (GEN, HARNAIS):
        txt = f.read_text(encoding="utf-8")
        if re.search(r"SHARED v\d+\.\d+\.\d+", txt):
            ok15 = False
    verdict("F15", "scripts exécutables + alignés (0 marqueur SHARED divergent)", ok15)

    # ---- F16 chemin de sortie par défaut = download/ hôte ----
    r = run(["python3", str(GEN), "--trace", "test-f16-chemin-defaut"])
    ok16 = (r.returncode == 0
            and str(HOST_DOWNLOAD / "gen-link-snippet-11059801.js")
            in (HOST_DOWNLOAD / "gen-link-snippet-11059801.js").exists().__str__())
    ok16 = r.returncode == 0 and (HOST_DOWNLOAD / "gen-link-snippet-11059801.js").exists()
    verdict("F16", "sortie par défaut du générateur = download/ hôte", ok16)

    # ---- F17 langue FR ----
    titres_en = ["Overview", "Getting Started", "Usage", "Installation", "Examples",
                 "Troubleshooting", "License", "Quick Start"]
    titres_trouves = re.findall(r"^##\s+(.+)$", skill_md, re.MULTILINE)
    en_detecte = [t for t in titres_trouves if t.strip() in titres_en]
    ok17 = ("Fournir **rapidement** le lien de partage" in skill_md
            and "Limites honnêtes" in skill_md and not en_detecte)
    verdict("F17", "corps SKILL.md en français (règle d'or n°6)", ok17,
            "titres EN: " + ", ".join(en_detecte) if en_detecte else "titres FR 6/6")

    # ---- F18 personnalisation chat-id différent ----
    with tempfile.TemporaryDirectory(dir="/home/z/my-project") as tmp:
        other = "aaaaaaaa-bbbb-cccc-dddd-eeeeeeeeeeee"
        run(["python3", str(GEN), "--chat-id", other,
             "--trace", "test-f18-perso", "--out-dir", tmp])
        p = pathlib.Path(tmp) / "gen-link-snippet-aaaaaaaa.js"
        ok18 = p.exists() and other in p.read_text(encoding="utf-8")
    verdict("F18", "personnalisation : chat-id différent → artefacts dédiés", ok18)

    total = len(results)
    ok = sum(1 for _, _, v, _ in results if v)
    for cid, label, v, _d in results:
        if not v:
            print(f"  -> ÉCHEC: {cid} {label}")
    print(f"\nVERDICT BATTERIE : {'PASS' if ok == total else 'FAIL'} ({ok}/{total})")
    return 0 if ok == total else 1


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        # auto-test de la batterie elle-même : l'arbre du skill et les outils existent
        assert GEN.exists() and HARNAIS.exists() and (SKILL_ROOT / "SKILL.md").exists()
        print("SELFTEST BATTERIE : PASS (prérequis présents)")
        sys.exit(0)
    sys.exit(batterie())
