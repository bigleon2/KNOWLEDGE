#!/usr/bin/env python3
"""Verifier-flowith-auth : preuve mecanique d'authentification Flowith (D003).

Scan borne des artefacts d'identifiants canvas-cowork/flowith sous $HOME.
rc 0 = artefact d'authentification trouve ; rc 1 = aucun artefact ; rc 2 = erreur.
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
import sys

CANDIDATE_DIRS = [
    pathlib.Path.home() / ".config",
    pathlib.Path.home() / ".flowith",
    pathlib.Path.home() / ".canvas-cowork",
    pathlib.Path.home() / ".cache",
]
KEYWORDS = ("flowith", "canvas-cowork", "canvas_cowork")
AUTH_HINTS = ("token", "access", "refresh", "credential", "auth", "session", "jwt")


def main() -> int:
    home = pathlib.Path.home()
    hits = []
    for base in CANDIDATE_DIRS:
        if not base.is_dir():
            continue
        for entry in sorted(base.rglob("*")):
            if entry.is_file() and entry.suffix in {".json", ".txt", ""}:
                low = str(entry).lower()
                if any(k in low for k in KEYWORDS):
                    hits.append(entry)
    auth_hits = []
    for hit in hits:
        try:
            text = hit.read_text(errors="ignore")[:20000].lower()
        except OSError:
            continue
        if any(h in text for h in AUTH_HINTS):
            auth_hits.append(str(hit))
    report = {
        "artefacts_flowith": [str(h) for h in hits],
        "artefacts_authentification": auth_hits,
        "verdict": "AUTHENTIFIE" if auth_hits else "NON_AUTHENTIFIE",
    }
    print(json.dumps(report, indent=2))
    return 0 if auth_hits else 1


if __name__ == "__main__":
    sys.exit(main())
