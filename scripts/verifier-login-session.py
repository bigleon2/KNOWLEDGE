#!/usr/bin/env python3
"""Verifier-login-session : preuve mecanique de la session login Flowith active (D002).

Le log de la session courante doit contenir un lien d'autorisation (cli_code)
et aucun LOGIN_TIMEOUT. rc 0 = session emise et non echouee ; rc 1 sinon.
"""

# ⚙️ CONTEXTE SYSTÈME — Écosystème Knowledge (SHARED v1.7.50)
# SKILLS_ROOT = skills/ | KB_PATH = skills/KNOWLEDGE.md | PROFILE = NORMAL
# Conventions : kebab-case | semver | #token | {{VARIABLE}} | @historique/ (archive R4)
# Règle Zéro : skills auto-contenus, KB source de vérité, dépendances YAML.
# Langue : FRANÇAIS exclusif pour les échanges avec le propriétaire (règle d'or n°6 gen-plan — dès le premier mot de toute session ou reprise, aucune dérive).
# Règles d'or & lecture SHARED à l'exécution (SHARED §9) : tout élément exécuté lit le §0, ses sections dédiées du PM SHARED (§3/§4/§7) et les règles d'or (résumé §9 — canonique gen-plan §1.5).
# Référence canonique skill/agent (SHARED §0/§1.2) : « mon skill X »/« mon agent X » = forme installée skills/X/ à la racine, JAMAIS le PM du corpus @mon-ecosysteme/ (ex-@PM-SKILLS/).

import sys

LOG = "/tmp/flowith-login4.log"

try:
    log = open(LOG, encoding="utf-8", errors="ignore").read()
except OSError:
    print(f"FAIL: log absent {LOG}")
    sys.exit(1)

ok = ("cli_code" in log) and ("LOGIN_TIMEOUT" not in log)
print("PASS: session login active, lien + code emis" if ok else f"FAIL: session non valide ({LOG})")
sys.exit(0 if ok else 1)
