#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Task 50 G3 — Rescellage des golden masters task121/task122 (directive D,
trace 1a2681d400e2ec0d, correct-work (projet) --bloc).

Cause racine : les golden masters ont été scellés à la Task 121/122
(2026-12-06) ; depuis, l'état légitime du dépôt a évolué :
  - PM-INSTALL v1.10.10 → v1.10.11 (montée mécanique Task 47, suite 210) ;
  - correctifs A1/A2 de la garde ensure-installed.py (Task 122, suite 202 —
    lecture unique 263 Ko + affectation morte) postérieurs au scellage task121 ;
  - correctifs Task 50 : verifier-application-p2p8.py (pins v1.10.11 + BASE
    dépôt) et verifier-cw-task117.py (BASE dépôt + verrou d'époque documenté).

Convention n°10 (leçon suites 209-210) : la batterie suit la montée
mécanique — le golden est rescellé à l'état COURANT vérifié, la détection de
dérive repart de maintenant.

Idempotent : le 2e passage ne produit aucun changement (byte-identique).
"""
# ⚙️ CONTEXTE SYSTÈME — Écosystème Knowledge (SHARED v1.7.50)
# SKILLS_ROOT = skills/ | KB_PATH = skills/KNOWLEDGE.md | PROFILE = NORMAL
# Conventions : kebab-case | semver | #token | {{VARIABLE}} | @historique/ (archive R4)
# Règle Zéro : skills auto-contenus, KB source de vérité, dépendances YAML.
# Langue : FRANÇAIS exclusif pour les échanges avec le propriétaire (règle d'or n°6 gen-plan — dès le premier mot de toute session ou reprise, aucune dérive).
# Règles d'or & lecture SHARED à l'exécution (SHARED §9) : tout élément exécuté lit le §0, ses sections dédiées du PM SHARED (§3/§4/§7) et les règles d'or (résumé §9 — canonique gen-plan §1.5).
# Référence canonique skill/agent (SHARED §0/§1.2) : « mon skill X »/« mon agent X » = forme installée skills/X/ à la racine, JAMAIS le PM du corpus @mon-ecosysteme/ (ex-@PM-SKILLS/).

from __future__ import annotations

import hashlib
import sys
from pathlib import Path

MP = Path(__file__).resolve().parents[1]

CIBLES = {
    "scripts/golden-master-task121/avant-sha.txt": [
        "skills/gen-plan/SKILL.md",
        "skills/gen-plan/scripts/ensure-installed.py",
        "skills/@mon-ecosysteme/PROMPT-MAITRE-INSTALL-ECOSYSTEME.md",
        "skills/@mon-ecosysteme/PROMPT-MAITRE-SHARED.md",
        "skills/@mon-ecosysteme/PROMPT-MAITRE-GEN-PLAN-v3.50.0.md",
        "skills/KNOWLEDGE.md",
        "scripts/verifier-application-p2p8.py",
        "scripts/verifier-cw-task117.py",
        "scripts/task117-tests-fp.py",
        "download/rapport-task117-tests-fp.json",
    ],
    "scripts/golden-master-task122/avant-sha.txt": [
        "skills/gen-plan/scripts/ensure-installed.py",
        "skills/@mon-ecosysteme/PROMPT-MAITRE-INSTALL-ECOSYSTEME.md",
        "skills/gen-plan/SKILL.md",
        "skills/@mon-ecosysteme/PROMPT-MAITRE-SHARED.md",
        "skills/KNOWLEDGE.md",
        "scripts/verdict-installation.json",
        "skills/gen-plan/references/journal-versions.md",
        "skills/@mon-ecosysteme/PROMPT-MAITRE-GEN-PLAN-v3.50.0.md",
    ],
}


# Entrée runtime : réécrite par certification-complete.py à chaque exécution —
# la ligne golden est PRÉSERVÉE telle quelle (jamais rescellée), l'arbitre
# task122 R2 l'exclut déjà de la comparaison (convention « états runtime
# documentés » — sinon le reseal ne serait jamais idempotent).
RUNTIME_PRESERVE = {"scripts/verdict-installation.json"}


def reseal(chemin_golden: Path, cibles: list) -> dict:
    """Rescèle le golden : lignes '<sha>  <taille>  <chemin>' à l'état courant."""
    anciennes = {}
    if chemin_golden.exists():
        for line in chemin_golden.read_text(encoding="utf-8").splitlines():
            parts = line.split("  ", 2)
            if len(parts) == 3:
                anciennes[parts[2].strip()] = line
    lignes = []
    manquants = []
    for c in cibles:
        if c in RUNTIME_PRESERVE:
            if c not in anciennes:
                manquants.append(f"{c} (ligne runtime absente du golden)")
                continue
            lignes.append(anciennes[c])
            continue
        p = MP / c
        if not p.exists():
            manquants.append(c)
            continue
        data = p.read_bytes()
        lignes.append(f"{hashlib.sha256(data).hexdigest()}  {len(data)}  {c}")
    if manquants:
        return {"ok": False, "erreur": f"cibles absentes : {manquants}"}
    contenu = "\n".join(lignes) + "\n"
    avant = chemin_golden.read_text(encoding="utf-8") if chemin_golden.exists() else ""
    if avant == contenu:
        return {"ok": True, "statut": "NO-OP (déjà à l'état courant)",
                "entrees": len(lignes)}
    chemin_golden.parent.mkdir(parents=True, exist_ok=True)
    chemin_golden.write_text(contenu, encoding="utf-8")
    return {"ok": True, "statut": "RESCELLÉ", "entrees": len(lignes),
            "lignes_modifiees": sum(1 for a, b in zip(avant.splitlines(), lignes) if a != b)
            + abs(len(avant.splitlines()) - len(lignes))}


def main() -> int:
    rapports = {}
    for golden, cibles in CIBLES.items():
        rapports[golden] = reseal(MP / golden, cibles)
        print(f"{golden} : {rapports[golden]}")
    ok = all(r["ok"] for r in rapports.values())
    print(f"\nVERDICT : {'ALL OK' if ok else 'FAIL'}")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
