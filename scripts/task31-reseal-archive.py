#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""task31-reseal-archive.py — Rescellement archive mon-ecosysteme_archive.zip (Task 31).

Patch v2.3.2 clone-chat (garde mono-source, recommandation n°2 — trace
1a226547e6492c71) : 2 piliers divergent après la montée —
  - piliers/skills/KNOWLEDGE.md (entrée KB clone-chat v2.3.2)
  - piliers/scripts/check-ecosysteme-integrity.py (invariant ECO_SKILLS 2.3.2)
Le présent script reconstruit l'archive en substituant ces 2 entrées par les
formes certifiées du dépôt, toutes les autres entrées restant byte-identiques.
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

# Entrées à substituer → forme certifiée dépôt (PILIERS_ARCHIVE, F5)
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
                assert sha(z.read(name)) == sha(f.read()), f"round-trip KO : {name}"
    print(f"[OK] {dest} — {n_sub} pilier(s) substitué(s), round-trip OK")


if __name__ == "__main__":
    reseal(REPO_ZIP)
    reseal(HOST_ZIP)
    with open(REPO_ZIP, "rb") as f1, open(HOST_ZIP, "rb") as f2:
        assert sha(f1.read()) == sha(f2.read()), "parité hôte/dépôt KO"
    print("[OK] parité hôte/dépôt archive — SHA identiques")
    sys.exit(0)
