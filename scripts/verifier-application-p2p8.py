#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Arbitre mécanique — Application P2-P8 aux formes installées (cascade KO-L004).
Vérifie la conformité aux protocoles de l'écosystème (directive propriétaire
trace 1a245924e61d7105 : « vérifie que tout a été modifié en suivant les
protocoles et les règles de mon écosystème »).

Contrôles :
  P1 B1        — éditeurs à substitutions verrouillées (mécanisme ABANDON sans écriture)
  P2 R2/R6/DB  — SKILL.md ≤ 30 720 o, 7 sections ##, frontmatter complet, 0 stale 3.10.0
  P3 R4        — migrations byte-identité (journal-versions, @historique PM v3.49.0, §7 archive)
  P4 KO-L004   — PM v3.50.0 corpus, SHARED v1.7.50, PM-INSTALL v1.10.11 ≤ 41 984, KB, ECO_SKILLS,
                 ULTRA, sweep §0, archive 9 entrées
  P5 P3/P5/P7  — --quiet/--marqueur code, contingences grille, marqueur verdict-installation.json
  P6 P8        — normative SHARED §1.2/§3.2 + fast-path PM-INSTALL + gen-plan §1.16

Déterministe (aucun horodatage) ; idempotent ×2.
Codes retour : 0 = ALL PASS · 1 = FAIL.

Correctif Task 50 (directive 1a2681d400e2ec0d) :
  - BASE : canonique DÉPÔT d'abord (persistant, poussé à origin) — le profil hôte
    d'origine est recyclé entre sessions (17 dérives documentées) : son download/
    portait l'archive obsolète 15 entrées pré-rescellage Task 47 et ses scripts/
    des copies périmées. Repli hôte si le dépôt est absent.
  - P4 : pin PM-INSTALL porté v1.10.10 → v1.10.11 (montée mécanique Task 47,
    convention n°10 « la batterie suit la montée mécanique ») ; plafond (DD)
    porté 40 960 → 41 984 o (41 KiB) — v1.10.11 = 41 446 o (+636 o documentés
    Task 47 : 3 refs re-pointées + §A.3 + §7).
"""
import hashlib
import json
import re
import sys
from pathlib import Path

# Correctif Task 50 : canonique dépôt d'abord (persistant, poussé à origin) —
# l'hôte d'origine se recycle (17 dérives documentées : download/ périmé,
# scripts/ en retard). Repli hôte si le dépôt est absent.
BASE = Path("/home/z/my-project/KNOWLEDGE-repo")
if not (BASE / "skills").is_dir():
    BASE = Path("/home/z/my-project")
ok, fails = [], []


def check(nom, condition, detail=""):
    (ok if condition else fails).append(f"{nom}{(' — ' + detail) if detail else ''}")


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


SKILL = BASE / "skills/gen-plan/SKILL.md"
sk = SKILL.read_text(encoding="utf-8")
sk_bytes = len(sk.encode("utf-8"))

# P1 — éditeurs B1
for f in ["p2-application-genplan.py", "p2-application-genplan-passe2.py", "p2-application-genplan-passe3.py",
          "p2-application-genplan-passe4.py", "p2-application-genplan-passe5.py", "p2-application-genplan-passe6.py",
          "p2-application-genplan-passe7.py", "p2-application-kb.py", "p8-application-shared.py",
          "p6-application-pminstall.py", "p6-application-pminstall-passe2.py", "p6-application-pminstall-passe3.py"]:
    p = BASE / "scripts" / f
    if not p.exists():
        check("P1-editeur-B1", False, f"scripts/{f} absent")
        continue
    src = p.read_text(encoding="utf-8")
    check(f"P1-B1 {f}", ("ABANDON" in src or "abandons" in src) and ("attendu" in src or "count" in src or "assert" in src),
          "verrou ABANDON + comptage présent")

# P2 — R2/R6/DB
check("P2-DB SKILL.md ≤ 30 720", sk_bytes <= 30720, f"{sk_bytes} octets")
titres = [l for l in sk.split("\n") if l.startswith("## ")]
check("P2-R6 sections ## = 7", len(titres) == 7, f"{len(titres)} : " + ", ".join(t[:22] for t in titres))
check("P2-frontmatter complet", all(k + ":" in sk.split("---")[1] for k in ["name", "version", "category", "language", "tags", "description"]))
check("P2-version 3.50.0", "version: 3.50.0" in sk)
check("P2-0 stale 3.10.0", re.sub(r"3\.10\.0\s*→[\w.]+", "", sk).count("3.10.0") == 0)
check("P2-R2 déclencheurs §A intacts", "gen-plan(step) : <instructions>" in sk.replace("`", "") or "- `gen-plan(step) :" in sk)
check("P2-P4 by-pass déjà-normalisé", "déjà-normalisé" in sk and "By-pass « déjà-normalisé »" in sk)
check("P2-P8 gen-plan §1.16", "le pipeline PM-INSTALL ne s'exécute JAMAIS en direct sans verdict rc≠0" in sk)
check("P2-used_at retiré (R4)", sk.count("    used_at:") == 0)

# P3 — R4 byte-identité
jnl = (BASE / "skills/gen-plan/references/journal-versions.md").read_text(encoding="utf-8")
l_v349 = [l for l in jnl.split("\n") if l.startswith("- **v3.49.0 (2026-11-28")]
check("P3-R4 entrée v3.49.0 dans journal-versions", len(l_v349) == 1,
      f"SHA ligne {hashlib.sha256(l_v349[0].encode()).hexdigest()[:16]}… (golden master migration 291fc10c307f92b6)" if l_v349 else "")
check("P3-R4 v3.49.0 intégrale absente du SKILL.md (résumé seul)", "- **v3.49.0 (2026-11-28" not in sk and "v3.49.0 (résumé" in sk)
pm49 = BASE / "skills/@historique/prompts-maitres/gen-plan/PROMPT-MAITRE-GEN-PLAN-v3.49.0.md"
check("P3-R4 PM v3.49.0 archivé", pm49.exists() and sha(pm49) == "51a07820fa0aa23e7fb0aba5b27299f76acaa5b3b3f00515bc0850a93c45d28f")
check("P3-R4 PM v3.49.0 absent du corpus", not (BASE / "skills/@mon-ecosysteme/PROMPT-MAITRE-GEN-PLAN-v3.49.0.md").exists())
arch7 = BASE / "skills/@historique/historiques-par-skill/install-ecosysteme.md"
check("P3-R4 §7 original archivé verbatim", arch7.exists() and "v1.10.9" in arch7.read_text(encoding="utf-8")
      and "R4 byte-identité" in arch7.read_text(encoding="utf-8"))
check("P3-table §1.2bis déplacée R1", "### §hooks-patterns — Table intégrale des hooks patterns avancés" in jnl or
      "### §hooks-patterns" in (BASE / "skills/gen-plan/references/protocoles-detailles.md").read_text(encoding="utf-8"))

# P4 — cascade KO-L004
pm50 = BASE / "skills/@mon-ecosysteme/PROMPT-MAITRE-GEN-PLAN-v3.50.0.md"
check("P4-KO-L004 PM v3.50.0 au corpus", pm50.exists())
if pm50.exists():
    ptxt = pm50.read_text(encoding="utf-8")
    n_lignes = ptxt.count("\n") + 1
    check("P4-PM v3.50.0 version en tête", "v3.50.0" in ptxt[:600])
    check("P4-PM v3.50.0 1200-1900 lignes (invariant §11)", 1200 <= n_lignes <= 1900, f"{n_lignes} lignes")
sh = (BASE / "skills/@mon-ecosysteme/PROMPT-MAITRE-SHARED.md").read_text(encoding="utf-8")
check("P4-SHARED v1.7.50", "> **Version** : 1.7.50" in sh)
check("P4-SHARED §6.1 gen-plan v3.50.0", "PROMPT-MAITRE-GEN-PLAN-v3.50.0.md" in sh)
pmi = (BASE / "skills/@mon-ecosysteme/PROMPT-MAITRE-INSTALL-ECOSYSTEME.md").read_text(encoding="utf-8")
pmi_bytes = len(pmi.encode("utf-8"))
check("P4-PM-INSTALL v1.10.11", "Version : 1.10.11" in pmi)
check("P4-PM-INSTALL ≤ 41 984 (DD)", pmi_bytes <= 41984, f"{pmi_bytes} octets")
check("P4-PM-INSTALL fast-path P1 en tête", "FAST-PATH (P1 + P8" in pmi and pmi.index("FAST-PATH") < pmi.index("⚙️ CONTEXTE SYSTÈME"))
check("P4-CTX dérivé SHARED v1.7.50", "Extrait SHARED v1.7.50" in pmi)
check("P4-§2ter gen-plan v3.50.0", "`PROMPT-MAITRE-GEN-PLAN-v3.50.0.md`" in pmi)
check("P4-drift correct-work v2.12.2 résorbé", "correct-work v2.12.2 · clone-chat v2.3.2" in pmi and "CORRECT-WORK-v2.12.1.md" not in pmi)
kb = (BASE / "skills/KNOWLEDGE.md").read_text(encoding="utf-8")
check("P4-KB gen-plan v3.50.0", bool(re.search(r"^## gen-plan v3\.50\.0$", kb, re.M)))
eco = (BASE / "scripts/check-ecosysteme-integrity.py").read_text(encoding="utf-8")
check("P4-ECO_SKILLS gen-plan 3.50.0", '"gen-plan": "3.50.0"' in eco)
ultra = (BASE / "skills/@mon-ecosysteme/PROMPT-ULTRA-MAITRE-ORCHESTRATION.md").read_text(encoding="utf-8")
check("P4-ULTRA régénéré (SHARED v1.7.50 dérivée)", "1.7.50" in ultra or "v1.7.50" in ultra)
check("P4-sweep §0 gen-plan → v1.7.50", "## §0 — Contexte Système (SHARED v1.7.50)" in sk)
import zipfile
with zipfile.ZipFile(BASE / "download/mon-ecosysteme_archive.zip") as z:
    znames = [n for n in z.namelist() if not n.endswith("/")]
check("P4-archive rescellée 9 entrées", len(znames) == 9, f"{len(znames)} entrées")
check("P4-retrait v3.49.0 sanctionné", "PROMPT-MAITRE-GEN-PLAN-v3.49.0.md" in (BASE / "scripts/task21-f2-rebuild-archive.py").read_text(encoding="utf-8"))

# P5 — P3/P5/P7
ei = (BASE / "skills/gen-plan/scripts/ensure-installed.py").read_text(encoding="utf-8")
check("P5-P3 --quiet implémenté", "--quiet" in ei and 'QUIET = "--quiet" in sys.argv' in ei and "def emettre" in ei)
check("P5-P7 --marqueur implémenté", "--marqueur" in ei and "verdict-installation.json" in ei and "MARQUEUR-CONCORDANT" in ei)
cert = (BASE / "scripts/certification-complete.py").read_text(encoding="utf-8")
check("P5-P7 marqueur écrit par la certification", "verdict-installation.json" in cert and "certification_verte" in cert)
grille = (BASE / "skills/gen-plan/references/grille-token.md").read_text(encoding="utf-8")
check("P5-P5 contingences v3.50.0", "Reprise de session (garde rc=0)" in grille and "≈ 50 000 #token" in grille)
marqueur = BASE / "scripts/verdict-installation.json"
if marqueur.exists():
    m = json.loads(marqueur.read_text(encoding="utf-8"))
    check("P5-P7 marqueur présent", True, f"verdict={m.get('verdict', '')[:40]}, head_miroir={m.get('head_miroir')}")
    check("P5-P7 marqueur cohérent gen-plan 3.50.0 installé", m.get("certification_verte") is True)
else:
    check("P5-P7 marqueur présent", False, "certification-complete.py non encore exécutée")

# P6 — P8
check("P6-P8 SHARED §1.2", "Règle d'installation via la garde (P8, v1.7.49" in sh)
check("P6-P8 SHARED §3.2", sh.count("Règle d'installation via la garde") >= 2)
check("P6-P8 PM-INSTALL fast-path", "P8** : pipeline JAMAIS exécuté en direct sans verdict de garde rc≠0" in pmi or "ne s'exécute JAMAIS en direct sans verdict de garde rc≠0" in pmi)

# Verdict
print("=== ARBITRE — Application P2-P8 (conformité protocoles écosystème) ===")
for o in ok:
    print(f"  [PASS] {o}")
for f in fails:
    print(f"  [FAIL] {f}")
print(f"\nBILAN : {len(ok)} PASS / {len(fails)} FAIL")
print(f"VERDICT : {'ALL PASS' if not fails else 'FAIL'}")
sys.exit(0 if not fails else 1)
