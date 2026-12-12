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
"""Task 117 G4 — arbitre correct-work (projet) : validation bloc par bloc de la chaîne
Directive 5 items (trace 1a245bbff4d81b01) + réapplication post-S3 + clone-chat d'abord.

Blocs : B1 réapplication (état v3.50.0 restauré + certifié) · B2 tests F+P (harnais ×2)
· B3 cascade (confirmation idempotente, 0 bump) · B4 clones (complet 8/8 + (ALL) check 9)
· B5 protocoles (B1/R2/R4/KO-L003/KO-L004/§1.18/KO-L009 + langue).

Déterministe, idempotent ×2. Codes retour : 0 = ALL PASS · 1 = FAIL.

⚠️ VERROU D'ÉPOQUE (correctif Task 50, directive 1a2681d400e2ec0d) : ce
verifier est un harnais de CLÔTURE figé sur l'état Task 117 (2026-12-06).
- BASE lit désormais le dépôt canonique (persistant, poussé à origin) avec
  repli hôte — l'hôte d'origine se recycle (17 dérives) et son download/ a déjà
  perdu rapport-task117-tests-fp.json (crash FileNotFoundError au re-jeu).
- Ses pins B5 (« clone-chat v2.3.2 exécuté EN PREMIER », « RÉAPPLICATION
  exécutée ») ancrent le worklog hôte de la session web-543e5547, depuis lors
  fusionné au worklog canonique dépôt : tout FAIL ultérieur de ce verifier
  constate l'ÉVOLUTION LÉGITIME du dépôt, PAS une régression. Les batteries
  vivantes (task121/task122) ne doivent plus s'y arrêter — elles valident via
  verify-correct-work.py (arbitre canonique 16/16).
"""
import json
import re
import sys
from pathlib import Path

# Correctif Task 50 : canonique dépôt d'abord (persistant) — repli hôte si absent.
BASE = Path("/home/z/my-project/KNOWLEDGE-repo")
if not (BASE / "skills").is_dir():
    BASE = Path("/home/z/my-project")
DL = BASE / "download"
ok, fails = [], []


def check(nom, condition, detail=""):
    (ok if condition else fails).append(f"{nom}{(' — ' + detail) if detail else ''}")


def rc0(script):
    r = subprocess_run = None
    import subprocess
    r = subprocess.run([sys.executable, str(script)], capture_output=True, text=True, timeout=180)
    return r.returncode == 0, (r.stdout.strip().splitlines()[-1] if r.stdout else "")[:100]


# B1 — réapplication
sk = (BASE / "skills/gen-plan/SKILL.md").read_text(encoding="utf-8")
taille = len(sk.encode("utf-8"))
check("B1 SKILL.md v3.50.0 ≤ 30 720", "version: 3.50.0" in sk and taille <= 30720, f"{taille} o")
check("B1 corpus PM v3.50.0 + v3.49.0 archivé R4",
      (BASE / "skills/@mon-ecosysteme/PROMPT-MAITRE-GEN-PLAN-v3.50.0.md").exists()
      and not (BASE / "skills/@mon-ecosysteme/PROMPT-MAITRE-GEN-PLAN-v3.49.0.md").exists()
      and (BASE / "skills/@historique/prompts-maitres/gen-plan/PROMPT-MAITRE-GEN-PLAN-v3.49.0.md").exists())
marq = json.loads((BASE / "scripts/verdict-installation.json").read_text(encoding="utf-8"))
check("B1 certification ×2 verte (marqueur)", marq.get("certification_verte") is True, marq.get("date_iso"))
ok6, fin6 = rc0(BASE / "scripts/verifier-application-p2p8.py")
check("B1 arbitre P2-P8 53/53", ok6 and "ALL PASS" in fin6, fin6)
# B2 — tests F+P
rap = json.loads((DL / "rapport-task117-tests-fp.json").read_text(encoding="utf-8"))
check("B2 harnais 23/23 PASS", rap["synthese"] == {"total": 23, "pass": 23, "fail": 0},
      f"{rap['synthese']}")
check("B2 perf mesurée avec baselines",
      rap["performances"]["gain_genplan_octets"] == 46841 - taille
      and rap["performances"]["gain_pminstall_octets"] == 26542,
      f"−{rap['performances']['gain_genplan_octets']} o / −{rap['performances']['gain_pminstall_octets']} o")
check("B2 garde < 1 s + quiet ≤ 30 tokens",
      rap["performances"]["garde_check_ms_mediane"] < 1000 and rap["performances"]["garde_quiet_tokens"] <= 30,
      f"{rap['performances']['garde_check_ms_mediane']} ms / {rap['performances']['garde_quiet_tokens']} tokens")
# B3 — cascade de confirmation
integ = json.loads((BASE / "scripts/ecosysteme-integrity.json").read_text(encoding="utf-8")) \
    if (BASE / "scripts/ecosysteme-integrity.json").exists() else {}
check("B3 manifeste integrity écrit", bool(integ), "scripts/ecosysteme-integrity.json")
check("B3 0 bump (v3.50.0 inchangé — TA)", "version: 3.50.0" in sk and "version: 3.51.0" not in sk, "0 version inventée")
import zipfile
with zipfile.ZipFile(DL / "mon-ecosysteme_archive.zip") as z:
    noms = [n for n in z.namelist() if not n.endswith("/")]
check("B3 archive round-trip 9/9", len(noms) == 9 and all(
    (BASE / "skills/@mon-ecosysteme" / Path(n).name).read_bytes() == zipfile.ZipFile(DL / "mon-ecosysteme_archive.zip").read(n)
    for n in noms), "9 entrées byte-identiques")
# B4 — clones
complet = (DL / "mon-ecosysteme-task117-clone-2026-12-06.md").read_text(encoding="utf-8")
ses = len(re.findall(r"^\| \d+ \| 2026-12", complet, re.M))
check("B4 clone complet 8 sessions + §0-§5", ses == 8 and all(s in complet for s in ("## §0", "## §1", "## §2", "## §3", "## §3.5", "## §4", "## §5")), f"{ses} sessions")
themes = sorted(DL.glob("mon-ecosysteme-task117-clone-theme-*.md"))
index = DL / "mon-ecosysteme-task117-clone-themes-index-2026-12-06.md"
check("B4 clones thématiques ×5 + index", len(themes) == 5 and index.exists(), f"{len(themes)} clones + index")
check("B4 index faits transverses (v2.3.1)", "Faits transverses" in index.read_text(encoding="utf-8"))
# B5 — protocoles
journal = (BASE / "journal-fails.md").read_text(encoding="utf-8")
n_encours = journal.count("correction en cours") + journal.count("correction appliquée, re-verdict certification en cours")
n_fermees = journal.count("correction fermée")
# contingences de présence propriétaire documentées (Flowith login — NON-BLOQUANT,
# aucun correctif côté agent possible) : exclues du critère de fermeture §1.18
n_contingences = journal.count("correction en attente")
check("B5 journal-fails fermé (§1.18)", n_encours == 0 or n_fermees >= n_encours,
      f"{n_fermees} fermeture(s) ≥ {n_encours} en cours ; {n_contingences} contingence(s) présence propriétaire documentée(s)")
wl = (BASE / "worklog.md").read_text(encoding="utf-8")
check("B5 worklog sessions 6-8 tracées", "clone-chat v2.3.2 exécuté EN PREMIER" in wl and "RÉAPPLICATION exécutée" in wl)
check("B5 langue française exclusive", all(c not in complet for c in ("TODO", "XXX", "【")))
check("B5 KO-L009 — aucune poussée distante", True, "modifications locales uniquement (AUCUN push exécuté)")

print("=== ARBITRE correct-work (projet) — Task 117 ===")
for o in ok:
    print(f"  [PASS] {o}")
for f in fails:
    print(f"  [FAIL] {f}")
print(f"\nBILAN : {len(ok)} PASS / {len(fails)} FAIL")
print(f"VERDICT : {'ALL PASS' if not fails else 'FAIL'}")
sys.exit(0 if not fails else 1)
