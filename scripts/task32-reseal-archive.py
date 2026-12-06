#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""task32-reseal-archive.py — Rescellement archive mon-ecosysteme_archive.zip (Task 32).

Cascade PM clone-chat v2.0.2→v2.3.2 (directive 1a2263f8002afc81 → différés consignés,
trace 1a2266133142ee65) : après la génération du PM v2.3.2 et le git mv R4 du v2.0.2,
l'archive porte 5 entrées corpus divergentes + 1 entrée périmée (v2.0.2) :
  - @mon-ecosysteme/PROMPT-MAITRE-CLONE-CHAT-v2.0.2.md  → RETIRÉE (archivée R4 hors archive)
  - @mon-ecosysteme/PROMPT-MAITRE-CLONE-CHAT-v2.3.2.md  → AJOUTÉE (forme certifiée dépôt)
  - @mon-ecosysteme/PROMPT-MAITRE-INSTALL-ECOSYSTEME.md → substituée (v1.10.9)
  - @mon-ecosysteme/PROMPT-MAITRE-SHARED.md             → substituée (v1.7.48)
  - @mon-ecosysteme/PROMPT-ULTRA-MAITRE-ORCHESTRATION.md→ substituée (régénéré)
  - @mon-ecosysteme/README.md                           → substituée (arborescence v2.3.2)
Toutes les autres entrées (piliers, SYNC-CONTEXT, autres PMs) restent byte-identiques.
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
CORPUS = f"{REPO}/skills/@mon-ecosysteme"

RETIRER = {"@mon-ecosysteme/PROMPT-MAITRE-CLONE-CHAT-v2.0.2.md"}
SUBSTITUTIONS = {
    "@mon-ecosysteme/PROMPT-MAITRE-CLONE-CHAT-v2.3.2.md":
        f"{CORPUS}/PROMPT-MAITRE-CLONE-CHAT-v2.3.2.md",
    "@mon-ecosysteme/PROMPT-MAITRE-INSTALL-ECOSYSTEME.md":
        f"{CORPUS}/PROMPT-MAITRE-INSTALL-ECOSYSTEME.md",
    "@mon-ecosysteme/PROMPT-MAITRE-SHARED.md":
        f"{CORPUS}/PROMPT-MAITRE-SHARED.md",
    "@mon-ecosysteme/PROMPT-ULTRA-MAITRE-ORCHESTRATION.md":
        f"{CORPUS}/PROMPT-ULTRA-MAITRE-ORCHESTRATION.md",
    "@mon-ecosysteme/README.md": f"{CORPUS}/README.md",
    # piliers §0 alignés v1.7.48 par le sweep dépôt (même cascade)
    "piliers/skills/gen-plan/SKILL.md": f"{REPO}/skills/gen-plan/SKILL.md",
    "piliers/skills/correct-work/SKILL.md": f"{REPO}/skills/correct-work/SKILL.md",
}


def sha(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def reseal(dest: str) -> None:
    src = REPO_ZIP
    with zipfile.ZipFile(src) as zin:
        entries = [(i, zin.read(i.filename)) for i in zin.infolist()]
    n_sub, n_ret = 0, 0
    with zipfile.ZipFile(dest, "w", zipfile.ZIP_DEFLATED) as zout:
        for info, data in entries:
            if info.filename in RETIRER:
                n_ret += 1
                continue
            if info.filename in SUBSTITUTIONS:
                with open(SUBSTITUTIONS[info.filename], "rb") as f:
                    data = f.read()
                n_sub += 1
            zout.writestr(info.filename, data)
        # entrée ajoutée absente du zip source (PM v2.3.2)
        for name, path in SUBSTITUTIONS.items():
            if name not in {i.filename for i, _ in entries}:
                with open(path, "rb") as f:
                    zout.writestr(name, f.read())
                n_sub += 1
    # Vérification round-trip immédiate
    with zipfile.ZipFile(dest) as z:
        for name, path in SUBSTITUTIONS.items():
            with open(path, "rb") as f:
                assert sha(z.read(name)) == sha(f.read()), f"round-trip KO : {name}"
        assert not (set(z.namelist()) & RETIRER), "entrée retirée encore présente"
    print(f"[OK] {dest} — {n_sub} substitution(s), {n_ret} retrait(s), round-trip OK")


if __name__ == "__main__":
    reseal(REPO_ZIP)
    reseal(HOST_ZIP)
    with open(REPO_ZIP, "rb") as f1, open(HOST_ZIP, "rb") as f2:
        assert sha(f1.read()) == sha(f2.read()), "parité hôte/dépôt archive KO"
    print("[OK] parité hôte/dépôt archive — SHA identiques")
    sys.exit(0)
