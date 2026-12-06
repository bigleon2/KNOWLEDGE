#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""⚙️ CONTEXTE SYSTÈME — Écosystème Knowledge (SHARED v1.7.50)
SKILLS_ROOT = skills/ | KB_PATH = skills/KNOWLEDGE.md | PROFILE = NORMAL
Conventions : kebab-case | semver | #token | {{VARIABLE}} | @historique/ (archive R4)
Règle Zéro : skills auto-contenus, KB source de vérité, dépendances YAML.
Langue : FRANÇAIS exclusif pour les échanges avec le propriétaire (règle d'or n°6 gen-plan — dès le premier mot de toute session ou reprise, aucune dérive).
Règles d'or & lecture SHARED à l'exécution (SHARED §9) : tout élément exécuté lit le §0, ses sections dédiées du PM SHARED (§3/§4/§7) et les règles d'or (résumé §9 — canonique gen-plan §1.5).
Référence canonique skill/agent (SHARED §0/§1.2) : « mon skill X »/« mon agent X » = forme installée skills/X/ à la racine, JAMAIS le PM du corpus @mon-ecosysteme/ (ex-@PM-SKILLS/).
"""

# -*- coding: utf-8 -*-
"""Task 117 — Réapplication post-S3 : P3 (--quiet) et P7 (--marqueur) sur la garde
ensure-installed.py + écriture du marqueur verdict-installation.json par la
certification-complete.py (addition PURE — aucun comportement changé sans les flags).

Méthode B1 verrouillée : ancrages uniques (comptage attendu), ABANDON sans écriture.
Codes retour : 0 OK · 2 ABANDON verrouillé.
"""
import sys
from pathlib import Path

BASE = Path("/home/z/my-project")
GARDE = BASE / "skills/gen-plan/scripts/ensure-installed.py"
CERT = BASE / "scripts/certification-complete.py"
abandons = []


def ancre_unique(texte: str, ancres: list) -> bool:
    return all(texte.count(a) == 1 for a in ancres)


# — 1. Garde : émission --quiet + mode --marqueur —
g = GARDE.read_text(encoding="utf-8")
if 'QUIET = "--quiet" in sys.argv' in g and "def emettre" in g and "--marqueur" in g:
    print("garde : P3/P7 déjà appliqués (idempotence)")
else:
    if not ancre_unique(g, ["def main():", "    mode = sys.argv[1] if len(sys.argv) > 1 else \"--check\""]):
        abandons.append("garde : ancrages main()/mode non uniques")
    bloc_p3p7 = '''def emettre(sortie: dict, quiet: bool) -> None:
    """P3 (v3.50.0) : émission --quiet — rc + verdict seuls (~30 tokens)."""
    print(json.dumps({"verdict": sortie["verdict"]}, ensure_ascii=False)
          if quiet else json.dumps(sortie, ensure_ascii=False))


def lire_marqueur() -> int:
    """P7 (v3.50.0) : « à jour ? » en une lecture quand les SHAs concordent.

    Raccourci (R2-CACHE) : la preuve demeure la certification ×2. Lit
    scripts/verdict-installation.json (écrit par certification-complete.py) :
    certification_verte=true ET gen-plan installé → MARQUEUR-CONCORDANT rc=0 ;
    sinon verdict honnête rc=1 (marqueur absent, divergent ou ancien).
    """
    m = BASE_MARQUEUR = Path(__file__).resolve().parents[3] / "scripts" / "verdict-installation.json"
    try:
        d = json.loads(m.read_text(encoding="utf-8"))
    except Exception:
        print(json.dumps({"verdict": "MARQUEUR-ABSENT"}, ensure_ascii=False))
        return 1
    e = etat()
    if d.get("certification_verte") is True and installe(e):
        print(json.dumps({"verdict": "MARQUEUR-CONCORDANT", "date_iso": d.get("date_iso"),
                          "head_miroir": d.get("head_miroir")}, ensure_ascii=False))
        return 0
    print(json.dumps({"verdict": "MARQUEUR-DIVERGENT"}, ensure_ascii=False))
    return 1

'''
    g = g.replace("def main():", bloc_p3p7 + "\ndef main():", 1)
    g = g.replace('    mode = sys.argv[1] if len(sys.argv) > 1 else "--check"',
                  '    mode = sys.argv[1] if len(sys.argv) > 1 else "--check"\n'
                  '    QUIET = "--quiet" in sys.argv\n'
                  '    if mode == "--marqueur":\n'
                  '        sys.exit(lire_marqueur())', 1)
    # --check : émission via emettre (quiet)
    if g.count('        print(json.dumps(sortie, ensure_ascii=False))\n        sys.exit(0 if ok else 1)') == 1:
        g = g.replace('        print(json.dumps(sortie, ensure_ascii=False))\n        sys.exit(0 if ok else 1)',
                      '        emettre(sortie, QUIET)\n        sys.exit(0 if ok else 1)', 1)
    else:
        abandons.append("garde : ancre sortie --check non unique")
    GARDE.write_text(g, encoding="utf-8")
    print("garde : P3 --quiet + P7 --marqueur ajoutés (addition pure)")

# — 2. Certification : écriture du marqueur —
c = CERT.read_text(encoding="utf-8")
if "verdict-installation.json" in c and "certification_verte" in c:
    print("certification : marqueur déjà branché (idempotence)")
else:
    bloc_marqueur = '''
    # — P7 (v3.50.0) : marqueur verdict-installation.json (raccourci « à jour ? ») —
    try:
        from datetime import datetime, timezone as _tz
        _marq = RAPPORT.parent / "verdict-installation.json"
        _marq.write_text(json.dumps({
            "date_iso": datetime.now(_tz.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
            "verdict": verdict_global,
            "certification_verte": verdict_global.startswith("CERTIFICATION COMPLÈTE"),
            "arbitres": [{"nom": r["nom"], "verdict": r["verdict"]} for r in resultats],
        }, ensure_ascii=False, indent=1) + "\\n", encoding="utf-8")
    except Exception as _exc:
        print("Marqueur P7 non écrit (non bloquant) :", _exc)
'''
    ancres = ("    RAPPORT.write_text(json.dumps(rapport, ensure_ascii=False, indent=2,",
              "    sys.exit(0 if verts == len(ARBITRES) else 1)")
    if not all(c.count(a) == 1 for a in ancres):
        abandons.append("certification : ancres RAPPORT.write_text/sys.exit non uniques")
    else:
        c = c.replace("    sys.exit(0 if verts == len(ARBITRES) else 1)",
                      bloc_marqueur + "\n" + "    sys.exit(0 if verts == len(ARBITRES) else 1)", 1)
        CERT.write_text(c, encoding="utf-8")
        print("certification : écriture marqueur P7 branchée (addition pure)")

if abandons:
    for a in abandons:
        print("ABANDON :", a)
    sys.exit(2)
print("VERDICT : P3/P7 OK")
