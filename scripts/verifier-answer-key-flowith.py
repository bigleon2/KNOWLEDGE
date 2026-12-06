#!/usr/bin/env python3
"""Verifier-answer-key-flowith : arbitre local de l'answer key du plan $FACON2.

Adaptation (journal-fails.md) : l'arbitre answer-key-checker.py n'est pas
materielise dans la fermeture minimale. Ce script re-implemente les controles
de structure du schema answer-key-template.md (12 controles) :
id unique, criterion, verification executable (Python N3 ou commandes re-jouables),
source, priorite S1-S4, statut valide.

Usage : python3 scripts/verifier-answer-key-flowith.py [--plan <fichier>]
rc 0 = ALL PASS ; rc 1 = FAIL listes.
"""

# ⚙️ CONTEXTE SYSTÈME — Écosystème Knowledge (SHARED v1.7.50)
# SKILLS_ROOT = skills/ | KB_PATH = skills/KNOWLEDGE.md | PROFILE = NORMAL
# Conventions : kebab-case | semver | #token | {{VARIABLE}} | @historique/ (archive R4)
# Règle Zéro : skills auto-contenus, KB source de vérité, dépendances YAML.
# Langue : FRANÇAIS exclusif pour les échanges avec le propriétaire (règle d'or n°6 gen-plan — dès le premier mot de toute session ou reprise, aucune dérive).
# Règles d'or & lecture SHARED à l'exécution (SHARED §9) : tout élément exécuté lit le §0, ses sections dédiées du PM SHARED (§3/§4/§7) et les règles d'or (résumé §9 — canonique gen-plan §1.5).
# Référence canonique skill/agent (SHARED §0/§1.2) : « mon skill X »/« mon agent X » = forme installée skills/X/ à la racine, JAMAIS le PM du corpus @mon-ecosysteme/ (ex-@PM-SKILLS/).

import json
import re
import subprocess
import sys
from pathlib import Path

DEFAULT_PLAN = Path("/home/z/my-project/download/plan-actions-flowith-install.md")


def parse_decisions(text: str):
    """Extrait le bloc YAML de l'answer key avec un parseur minimaliste."""
    block = re.search(r"```yaml\n(.*?)```", text, re.S)
    if not block:
        return [], ["P01: aucun bloc yaml d'answer key trouve"]
    decisions, fails = [], []
    current = None
    for raw in block.group(1).splitlines():
        line = raw.rstrip()
        m = re.match(r"\s*- id:\s*\"?([^\"]+)\"?", line)
        if m:
            current = {"id": m.group(1)}
            decisions.append(current)
            continue
        if current is not None:
            m = re.match(r"\s*(criterion|verification|source|priority|status):\s*\"?([^\"].*?)\"?\s*$", line)
            if m:
                current[m.group(1)] = m.group(2).strip()
    return decisions, fails


def check_decisions(decisions, fails):
    seen_ids = set()
    valid_status = {"pending", "verified", "failed"}
    for d in decisions:
        did = d.get("id", "??")
        if did in seen_ids:
            fails.append(f"P02: id duplique {did}")
        seen_ids.add(did)
        for field in ("criterion", "verification", "source", "priority", "status"):
            if not d.get(field):
                fails.append(f"P03: {did} champ manquant {field}")
        if d.get("priority") not in {"S1", "S2", "S3", "S4"}:
            fails.append(f"P04: {did} priorite invalide {d.get('priority')}")
        if d.get("status") not in valid_status:
            fails.append(f"P05: {did} statut invalide {d.get('status')}")
    if not decisions:
        fails.append("P07: aucune decision D0NN")
    if len(seen_ids) < 1:
        fails.append("P08: answer key vide")
    return fails


def replay_verifications(decisions, fails):
    """Re-joue UNIQUEMENT les verifications des decisions marquees verified."""
    for d in decisions:
        if d.get("status") != "verified":
            continue
        cmd = d.get("verification", "")
        try:
            proc = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=120)
            if proc.returncode != 0:
                fails.append(f"P09: {d['id']} verification re-jouee en echec (rc={proc.returncode})")
        except subprocess.TimeoutExpired:
            fails.append(f"P10: {d['id']} verification en timeout")
    return fails


def main() -> int:
    plan = Path(sys.argv[sys.argv.index("--plan") + 1]) if "--plan" in sys.argv else DEFAULT_PLAN
    if not plan.is_file():
        print(json.dumps({"verdict": "FAIL", "fails": [f"P00: plan absent {plan}"]}))
        return 1
    text = plan.read_text()
    decisions, fails = parse_decisions(text)
    fails = check_decisions(decisions, fails)
    fails = replay_verifications(decisions, fails)
    verdict = "ALL PASS" if not fails else "FAIL"
    print(json.dumps({"verdict": verdict, "decisions": len(decisions), "fails": fails}, indent=2))
    return 0 if not fails else 1


if __name__ == "__main__":
    sys.exit(main())
