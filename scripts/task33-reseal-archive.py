#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""task33-reseal-archive.py — Rescellement archive mon-ecosysteme_archive.zip (Task 33).

MINOR prompt-engineering v2.3.1→v2.4.0 (directive trace 1a22680730660b45 —
préambule PERSONA d'expert §1.6 + scripts/detecteur-persona.py) : la cascade
modifie 2 piliers embarqués dans l'archive, qui deviennent divergents :
  - piliers/skills/KNOWLEDGE.md                   → substituée (entrée v2.4.0 + Task 33)
  - piliers/scripts/check-ecosysteme-integrity.py → substituée (ECO_SKILLS 2.4.0)
Toutes les autres entrées (corpus @mon-ecosysteme/, autres piliers,
SYNC-CONTEXT) restent byte-identiques.
Idempotent : un second passage ne produit aucun changement (SHA identiques).
"""

# ⚙️ CONTEXTE SYSTÈME — Écosystème Knowledge (SHARED v1.7.50)
# SKILLS_ROOT = skills/ | KB_PATH = skills/KNOWLEDGE.md | PROFILE = NORMAL
# Conventions : kebab-case | semver | #token | {{VARIABLE}} | @historique/ (archive R4)
# Règle Zéro : skills auto-contenus, KB source de vérité, dépendances YAML.
# Langue : FRANÇAIS exclusif pour les échanges avec le propriétaire (règle d'or n°6 gen-plan — dès le premier mot de toute session ou reprise, aucune dérive).
# Règles d'or & lecture SHARED à l'exécution (SHARED §9) : tout élément exécuté lit le §0, ses sections dédiées du PM SHARED (§3/§4/§7) et les règles d'or (résumé §9 — canonique gen-plan §1.5).
# Référence canonique skill/agent (SHARED §0/§1.2) : « mon skill X »/« mon agent X » = forme installée skills/X/ à la racine, JAMAIS le PM du corpus @mon-ecosysteme/ (ex-@PM-SKILLS/).

import hashlib
import sys
import zipfile

REPO = "/home/z/my-project/KNOWLEDGE-repo"
HOST_ZIP = "/home/z/my-project/download/mon-ecosysteme_archive.zip"
REPO_ZIP = f"{REPO}/download/mon-ecosysteme_archive.zip"

SUBSTITUTIONS = {
    "piliers/skills/KNOWLEDGE.md": f"{REPO}/skills/KNOWLEDGE.md",
    "piliers/scripts/check-ecosysteme-integrity.py":
        f"{REPO}/scripts/check-ecosysteme-integrity.py",
}


def sha(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def reseal(dest: str) -> None:
    src = REPO_ZIP
    with zipfile.ZipFile(src) as zin:
        entries = [(i, zin.read(i.filename)) for i in zin.infolist()]
    n_sub = 0
    with zipfile.ZipFile(dest, "w", zipfile.ZIP_DEFLATED) as zout:
        for info, data in entries:
            if info.filename in SUBSTITUTIONS:
                with open(SUBSTITUTIONS[info.filename], "rb") as f:
                    data = f.read()
                n_sub += 1
            zout.writestr(info.filename, data)
    # Vérification round-trip immédiate
    with zipfile.ZipFile(dest) as z:
        for name, path in SUBSTITUTIONS.items():
            with open(path, "rb") as f:
                assert sha(z.read(name)) == sha(f.read()), \
                    f"round-trip KO : {name}"
    print(f"[OK] {dest} — {n_sub} substitution(s), round-trip OK")


if __name__ == "__main__":
    reseal(REPO_ZIP)
    reseal(HOST_ZIP)
    with open(REPO_ZIP, "rb") as f1, open(HOST_ZIP, "rb") as f2:
        if sha(f1.read()) != sha(f2.read()):
            print("[KO] parité hôte/dépôt échouée")
            sys.exit(1)
    print("[OK] parité hôte/dépôt SHA identiques")
