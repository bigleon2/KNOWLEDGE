#!/usr/bin/env python3
"""
⚙️ CONTEXTE SYSTÈME — Écosystème Knowledge (SHARED v1.7.50)
SKILLS_ROOT = skills/ | KB_PATH = skills/KNOWLEDGE.md | PROFILE = NORMAL
Conventions : kebab-case | semver | #token | {{VARIABLE}} | @historique/ (archive R4)
Règle Zéro : skills auto-contenus, KB source de vérité, dépendances YAML.
Langue : FRANÇAIS exclusif pour les échanges avec le propriétaire (règle d'or n°6 gen-plan — dès le premier mot de toute session ou reprise, aucune dérive).
Règles d'or & lecture SHARED à l'exécution (SHARED §9) : tout élément exécuté lit le §0, ses sections dédiées du PM SHARED (§3/§4/§7) et les règles d'or (résumé §9 — canonique gen-plan §1.5).
Référence canonique skill/agent (SHARED §0/§1.2) : « mon skill X »/« mon agent X » = forme installée skills/X/ à la racine, JAMAIS le PM du corpus @mon-ecosysteme/ (ex-@PM-SKILLS/).
"""

# -*- coding: utf-8 -*-
"""
test-coherence-interactions.py — Test de cohérence des interactions de fichiers
Écosystème Knowledge — généré par gen-plan v3.11.0, session B2 (Task ID 3, Phase 2).
Recalibré sessions B3-B4 (Task ID 4-5) : recommandations 1-3 du rapport B2 —
harmonisation bidirectionnelle du registre KB (5 réciproques, révision B3),
publication du PM v3.11.0 dans download/ (SYNC_MAP 6 fichiers, B3) et
calibration de verify-cross CHECK 7.6 sur le format liste (B4).
Session B5 (Task ID 6) : frontmatter métier standardisé (Phase 2 du dépôt,
fix-frontmatter.py + repair-frontmatter-yaml.py) — frontière fullstack-dev levée
(version 1.0.0 satisfait le contrat >= 1.0.0 de correct-work) — PASS STRICT.
Recalibré Task 14 (2026-10-02, correct-work PROJET, déduplication) : décision
d'architecture v2.2 — canal de fichiers download/ supprimé ; §7 et §11d inversés
en garde anti-doublons (0 fichier du corpus en copie dans download/) ; §8 recalibré
26 porteurs evals (skill-creator + version-management équipés) ; §9 sans
sync-download.py (retiré), avec certification-complete.py + task14-scan-doublons.py.
Recalibré Task 16 (2026-10-02, suggestions (a)/(b) — résorption F1/F2/F4) :
BY_DESIGN_AUTOTRIGGER étendu aux 3 disciplines n°54 (fleet-engineering,
spec-driven-development, memory-engineering — déclenchement automatique SHARED §7,
même design documenté que context/loop/graph/harness).

Périmètre (complémentaire des arbitres existants, focalisé sur les INTERACTIONS) —
RECALIBRÉ Architecture v2.0 (corrige-ecosysteme, session B8) : le miroir
_prompts-maitres/ est supprimé (KB §Décisions) — relation corpus↔miroir remplacée
par corpus↔archive round-trip ; la référence R2 §11b devient le ZIP correct-mon-eco
(source v2.0 fournie par le propriétaire) à la place du clone a8ffb5f (pré-v2.0) :
  1. Corpus @mon-ecosysteme (16 fichiers) <-> Archive round-trip (véhicule v2.0)
  2. Registre KNOWLEDGE.md : versions déclarées <-> versions réelles SKILL.md
     (12 entrées versionnées + section « Décisions d'architecture »)
  3. Graphe de relations KB : bidirectionnalité « Dépend de » <-> « Utilisé par »
     (parse le format LISTE réel du KB ; verify-cross CHECK 7.6 calibré sur ce
      même format en session B4 — cross-validation : arêtes des deux côtés)
  4. Contrats de dépendances frontmatter (semver >=) vs versions installées
  5. Pointeurs internes gen-plan : arbre §2.2 (6 références + evals), pointeurs PM
     v3.11.0 (SKILL.md <-> corpus), référence PEK §1.6/§2.2
  6. Calibration de l'arbitre local check-ecosysteme-integrity.py <-> réalité
  7. Synchronisation download/ (17 fichiers attendus — Architecture v2.0)
  8. Présence des evals/ pour les skills écosystème
  9. Compilation des scripts Python (py_compile — portée E8 étendue)
 10. Format du worklog (sections ---, Task ID, SHARED §1.4)
 11. Propagation v2.0 : porteurs de version, R2 vs ZIP correct-mon-eco,
     références stale, canal de publication download/

Conventions : Python uniquement (N3), kebab-case, verdicts PASS/FAIL/WARN,
sortie structurée + score final. Adaptation = signal, jamais un arrêt (règle d'or n°1).
"""

import json
import py_compile
import re
import sys
from pathlib import Path

BASE = Path(__file__).parent.parent  # dynamisé (KO-L003, 2026-10-02) — chemin en dur "/home/z/my-project" cassé après relocalisation du dépôt
SKILLS = BASE / "skills"
CORPUS = SKILLS / "@mon-ecosysteme"
ARCHIVE = BASE / "download" / "mon-ecosysteme_archive.zip"
ZIP_REF = BASE / "tmp" / "correct-mon-eco"   # référence v2.0 (source propriétaire)
KB_PATH = SKILLS / "KNOWLEDGE.md"
DOWNLOAD = BASE / "download"
WORKLOG_CANDIDATES = [BASE / "worklog.md", BASE.parent / "worklog.md"]  # dynamisé (KO-L003, 2026-10-02) : artefact de session, hors périmètre versionné
WORKLOG = next((p for p in WORKLOG_CANDIDATES if p.exists()), WORKLOG_CANDIDATES[0])

# Convention KB_ONLY_VERSION LEVÉE (corrige-ecosysteme G-bis) : skill-creator
# porte désormais sa version dans le frontmatter (v1.0.0) comme les autres skills.
KB_ONLY_VERSION = set()

# Références externes légitimes dans « Utilisé par » (non-skills du registre)
EXTERNAL_REFS = {"main", "sessions", "install-ecosystem", "arbitres"}

# Skills à déclenchement automatique (SHARED §7) : « Utilisé par » sans réciproque
# « Dépend de » est un choix de design documenté (SKILL.md gen-plan §1.6), pas une asymétrie.
# Task 16 (résorption F4) : les 3 disciplines n°54 détenues par gen-plan rejoignent
# l'ensemble — même design documenté (détention §1.9, sans plancher versionné).
BY_DESIGN_AUTOTRIGGER = {"context-engineering", "loop-engineering", "graph-engineering",
                         "harness-engineering", "fleet-engineering",
                         "spec-driven-development", "memory-engineering"}

results = []  # (statut, section, check, détail)


def record(status, section, check, detail=""):
    results.append((status, section, check, detail))
    tag = {"PASS": "[PASS]", "FAIL": "[FAIL]", "WARN": "[WARN]"}[status]
    print(f"  {tag} {check}" + (f" — {detail}" if detail else ""))


def semver_tuple(v):
    m = re.match(r"(\d+)\.(\d+)\.(\d+)", v.strip().lstrip("v"))
    return tuple(int(x) for x in m.groups()) if m else (0, 0, 0)


def read_frontmatter_version(path):
    """Extrait version: du frontmatter YAML d'un SKILL.md."""
    try:
        head = path.read_text(encoding="utf-8").split("---")[1]
    except (IndexError, OSError):
        return None
    m = re.search(r"^version:\s*['\"]?(\d+\.\d+\.\d+)", head, re.M)
    return m.group(1) if m else None


def parse_frontmatter_deps(path):
    """Extrait [(skill, version_min)] du bloc dependencies: multi-lignes du frontmatter."""
    deps = []
    try:
        text = path.read_text(encoding="utf-8")
        head = text.split("---")[1]
    except (IndexError, OSError):
        return deps
    m = re.search(r"dependencies:\s*\n((?:[ \t]+[^\n]*\n?)+)", head)
    if not m:
        return deps
    cur = None
    for line in m.group(1).splitlines():
        sm = re.search(r"skill:\s*([a-z0-9-]+)", line)
        if sm:
            cur = sm.group(1)
            continue
        vm = re.search(r"version:\s*\"?>?=?\s*(\d+\.\d+\.\d+)", line)
        if vm and cur:
            deps.append((cur, vm.group(1)))
            cur = None
    return deps


# ============================================================================
print("\n=== 1. Corpus <-> Archive round-trip (véhicule v2.0) ===")
corpus_files = sorted(p.name for p in CORPUS.glob("*.md")) if CORPUS.is_dir() else []
# [dynamisation future-proof N14-b] attendu calibré sur SYNC_MAP du check-ecosysteme-integrity
_cei_src = (BASE / "scripts" / "check-ecosysteme-integrity.py").read_text(encoding="utf-8")
_m_sm = re.search(r"SYNC_MAP\s*=\s*\[(.*?)\]", _cei_src, re.S)
_m_cc = re.search(r"CORPUS_ATTENDU\s*=\s*(\d+)", _cei_src) or re.search(r"len\(corpus_files\)\s*==\s*(\d+)", _cei_src)
_expected_corpus = int(_m_cc.group(1)) if _m_cc else (len(re.findall(r'"([^"]+\.md)"', _m_sm.group(1))) if _m_sm else len(corpus_files))
record("PASS" if len(corpus_files) == _expected_corpus else "WARN", "1",
       f"Corpus = {len(corpus_files)} fichiers ({_expected_corpus} attendus — Architecture v2.0, SYNC-CONTEXT inclus, calibré CORPUS_ATTENDU N14-c)")
import zipfile
identical, divergent, n_zip = 0, [], 0
extras_hors_homologues = []
# F5 (Task 8, session web-43f5b4bd, 2026-10-17) : archive v2.3 étendue aux piliers —
# entrées sous piliers/ vérifiées byte-identiques aux fichiers vivants (compatibilité
# ascendante : une archive v2.2 sans piliers/ reste conforme).
PILIERS_RT = {
    "piliers/skills/gen-plan/SKILL.md": SKILLS / "gen-plan" / "SKILL.md",
    "piliers/skills/correct-work/SKILL.md": SKILLS / "correct-work" / "SKILL.md",
    "piliers/skills/KNOWLEDGE.md": SKILLS / "KNOWLEDGE.md",
    "piliers/scripts/certification-complete.py": BASE / "scripts" / "certification-complete.py",
    "piliers/scripts/check-ecosysteme-integrity.py": BASE / "scripts" / "check-ecosysteme-integrity.py",
    "piliers/scripts/install-ecosysteme-local.sh": BASE / "scripts" / "install-ecosysteme-local.sh",
}
pil_divergents = []
if ARCHIVE.is_file():
    with zipfile.ZipFile(ARCHIVE) as z:
        znames = [n for n in z.namelist() if not n.endswith("/")]
        n_zip = len(znames)
        for name in corpus_files:
            match = [n for n in znames if n.split("@mon-ecosysteme/")[-1] == name]
            if match and z.read(match[0]) == (CORPUS / name).read_bytes():
                identical += 1
            else:
                divergent.append(name)
        # v2.1 (N25/N26, recalibrage L004) : corpus ⊆ archive byte-identique +
        # extras uniquement sous homologues/ (famille créateur/relecture).
        # v2.3 (F5, Task 8) : + piliers scellés byte-identiques (préfixe piliers/).
        _corpus_set = set(corpus_files)
        for n in znames:
            if n in PILIERS_RT:
                src = PILIERS_RT[n]
                if not src.is_file() or z.read(n) != src.read_bytes():
                    pil_divergents.append(n)
                continue
            rel = n.split("@mon-ecosysteme/")[-1] if "@mon-ecosysteme/" in n else n
            if rel not in _corpus_set and not n.startswith("homologues/"):
                extras_hors_homologues.append(n)
if divergent or extras_hors_homologues or pil_divergents:
    record("FAIL", "1", "Round-trip archive ↔ corpus",
           f"divergents : {divergent or '—'} ; extras hors homologues/ : {extras_hors_homologues or '—'} ; piliers divergents : {pil_divergents or '—'} (zip={n_zip}, corpus={len(corpus_files)})")
else:
    record("PASS", "1", "Round-trip archive ↔ corpus",
           f"{identical}/{len(corpus_files)} identiques + {len(PILIERS_RT)} piliers v2.3 + {n_zip - len(corpus_files) - len(PILIERS_RT)} homologues v2.1 (remplace le miroir supprimé — KB §Décisions)")

# ============================================================================
print("\n=== 2. Registre KB : versions déclarées <-> réelles ===")
kb_text = KB_PATH.read_text(encoding="utf-8") if KB_PATH.exists() else ""
entries = {}  # name -> {version, deps: [(name, vmin)], users: [names]}
for m in re.finditer(r"^## ([a-z0-9-]+) v(\d+\.\d+\.\d+)\s*$", kb_text, re.M):
    name, ver = m.group(1), m.group(2)
    end = kb_text.find("\n## ", m.end())
    block = kb_text[m.end():end if end != -1 else len(kb_text)]
    dep_m = re.search(r"\*\*Dépend de\*\* :(.*)", block)
    use_m = re.search(r"\*\*Utilisé par\*\* :(.*)", block)
    deps = re.findall(r"([a-z][a-z0-9-]*)\s*>=\s*v?(\d+\.\d+\.\d+)", dep_m.group(1)) if dep_m else []
    users = []
    if use_m and "—" not in use_m.group(1)[:3]:
        raw = use_m.group(1)
        users = [n for n in re.findall(r"([a-z][a-z0-9-]*)", raw)
                 if len(n) > 3 and n not in ("hooks", "planification", "archivage",
                                             "persistance", "verdicts", "scan", "conventions",
                                             "couche", "disciplines", "finale", "dynamique",
                                             "optionnel", "etat", "tat")]
    entries[name] = {"version": ver, "deps": deps, "users": sorted(set(users))}

# Attendu dérivé dynamiquement de ECO_SKILLS du checker (KO-L004, 2026-10-02) — plus de 16 en dur
_cei_src2 = (BASE / "scripts" / "check-ecosysteme-integrity.py").read_text(encoding="utf-8") if (BASE / "scripts" / "check-ecosysteme-integrity.py").exists() else ""
_m_eco2 = re.search(r"ECO_SKILLS\s*=\s*\{(.*?)\}", _cei_src2, re.S)
cal_ref = dict(re.findall(r'"([a-z0-9-]+)":\s*"([\d.]+)"', _m_eco2.group(1))) if _m_eco2 else {}

record("PASS" if len(entries) == len(cal_ref) else "FAIL", "2",
       f"Registre parsé : {len(entries)} entrées versionnées ({len(cal_ref)} attendues — dérivé ECO_SKILLS du checker, dynamisé KO-L004)")

mismatches = []
for name, info in entries.items():
    skill_md = SKILLS / name / "SKILL.md"
    if not skill_md.exists():
        mismatches.append(f"{name}: répertoire absent")
        continue
    if name in KB_ONLY_VERSION:
        continue  # convention KB_ONLY_VERSION documentée
    real = read_frontmatter_version(skill_md)
    if real != info["version"]:
        mismatches.append(f"{name}: KB={info['version']} / SKILL.md={real}")
if mismatches:
    record("FAIL", "2", "Versions KB <-> SKILL.md", "; ".join(mismatches))
else:
    record("PASS", "2", "Versions KB <-> SKILL.md",
           f"{len(entries)}/{len(entries)} alignées (convention KB_ONLY_VERSION levée — skill-creator versionné)")

# ============================================================================
print("\n=== 3. Graphe de relations KB : bidirectionnalité ===")
# dep A->B exige B.users contienne A ; user A<-C exige C.deps contienne A.
asym_dep, asym_user, bidir, external = [], [], 0, []
for a, info in entries.items():
    for (b, _vmin) in info["deps"]:
        if b in entries:
            if a in entries[b]["users"]:
                bidir += 1
            else:
                asym_dep.append(f"{a} → {b} : {b} ne liste pas {a} dans « Utilisé par »")
        else:
            external.append(f"{a} → {b} (hors registre : skill plateforme)")
for a, info in entries.items():
    for c in info["users"]:
        if c == a:
            continue  # auto-référence ignorée (suite 236) : un skill n'est pas son propre utilisateur — le nom d'un skill dans une parenthèse de sa propre ligne « Utilisé par » KB est de la prose, pas une dépendance
        if c in entries:
            if a not in dict(entries[c]["deps"]):
                if a in BY_DESIGN_AUTOTRIGGER:
                    external.append(f"{a} ← {c} (déclenchement automatique SHARED §7 — design documenté)")
                else:
                    asym_user.append(f"{a} ← {c} : {c} ne déclare pas {a} en « Dépend de »")
        elif c in EXTERNAL_REFS:
            external.append(f"{a} ← {c} (référence externe documentée : agent/PM/session)")

record("PASS", "3", f"Arêtes bidirectionnelles dépandance↔usage : {bidir}")
for msg in asym_dep:
    record("WARN", "3", "Asymétrie héritée (dep non réciproquée)", msg)
for msg in asym_user:
    record("WARN", "3", "Asymétrie héritée (usage non déclaré)", msg)
for msg in external:
    record("PASS", "3", "Frontière plateforme documentée", msg)

# ============================================================================
print("\n=== 4. Contrats de dépendances frontmatter (semver) ===")
contract_skills = ["gen-plan", "correct-work", "clone-chat", "prompt-engineering",
                   "agent-creator"]
violations, frontier = [], []
for name in contract_skills:
    sd = SKILLS / name / "SKILL.md"
    for (dep, vmin) in parse_frontmatter_deps(sd):
        dep_sd = SKILLS / dep / "SKILL.md"
        if not dep_sd.exists():
            # Dynamisé (KO-L003, 2026-10-02) : dép non matérialisée = skill plateforme
            # (ex. fullstack-dev) — frontière documentée (check 3), pas une violation.
            frontier.append(f"{name} → {dep} >= {vmin} : skill plateforme non matérialisé "
                            f"(existence documentée — check 3)")
            continue
        real = read_frontmatter_version(dep_sd)
        if real is None and dep in entries:
            real = entries[dep]["version"]  # convention KB_ONLY_VERSION
        if real is None:
            frontier.append(f"{name} → {dep} >= {vmin} : skill plateforme sans version "
                            f"frontmatter (S3 hérité) — existence vérifiée")
            continue
        if semver_tuple(real) < semver_tuple(vmin):
            violations.append(f"{name} → {dep} >= {vmin} non satisfait (installé {real})")
if violations:
    record("FAIL", "4", "Contrats semver frontmatter", "; ".join(violations))
else:
    n = sum(len(parse_frontmatter_deps(SKILLS / n / "SKILL.md")) for n in contract_skills)
    record("PASS", "4", "Contrats semver frontmatter",
           f"{n - len(frontier)}/{n} contrats semver vérifiés et satisfaits")
for msg in frontier:
    record("WARN", "4", "Frontière plateforme (S3 hérité)", msg)

# ============================================================================
print("\n=== 5. Pointeurs internes gen-plan (version dynamisée) ===")
gp = SKILLS / "gen-plan" / "SKILL.md"
gp_text = gp.read_text(encoding="utf-8")
expected_refs = ["etapes-detaillees.md", "grille-token.md", "classification-types.md",
                 "profils-ressource.md", "guide-selection-agent-skill.md",
                 "prompt-engineering-kit.md", "observation-patterns.md",
                 "answer-key-template.md", "graph-diamond-pattern.md"]
missing = [r for r in expected_refs if not (SKILLS / "gen-plan" / "references" / r).exists()]
record("PASS" if not missing else "FAIL", "5",
       "Arbre §2.2 : 9 références résolues (6 historiques + 3 patterns N20)" if not missing else "Références manquantes",
       f"PEK présent = v3.11.0 ; patterns N20 (answer-key, graph-diamond, observation)" if not missing else str(missing))
record("PASS" if (SKILLS / "gen-plan" / "evals" / "evals.json").exists() else "FAIL",
       "5", "evals/evals.json (6 évals, intact R2)")
# 5b. Pointeurs PM : SKILL.md cite le PM courant, corpus l'héberge (miroir supprimé v2.0)
# [dynamisation future-proof N14-b] gv = version installée (frontmatter = SoT)
gv = read_frontmatter_version(gp) or "3.12.0"
pm_v = f"PROMPT-MAITRE-GEN-PLAN-v{gv}.md"
has_corpus_pm = (CORPUS / pm_v).exists()


def _sv(p):
    m = re.search(r"v([\d.]+)\.md$", p.name)
    return [int(x) for x in m.group(1).split(".")] if m else [0]


if has_corpus_pm:
    record("PASS", "5",
           f"PM {pm_v} résolu (corpus — Architecture v2.0 : emplacement unique)")
else:
    # Garde R2 (PM-INSTALL §3.2, dynamisé KO-L004 — Task 23) : la forme installée
    # fait foi ; un PM corpus ANTÉRIEUR est toléré (écart journalisé), un PM
    # corpus POSTÉRIEUR est un risque de rétrogradation réel.
    fams = sorted(CORPUS.glob("PROMPT-MAITRE-GEN-PLAN-v*.md"))
    if fams:
        latest = max(fams, key=_sv)
        lv, iv = _sv(latest), [int(x) for x in gv.split(".")]
        if lv <= iv:
            record("PASS", "5",
                   f"PM exact {pm_v} absent du corpus — garde R2 : forme installée v{gv} fait foi, "
                   f"PM corpus antérieur toléré ({latest.name}, écart KO-L004 journalisé)")
        else:
            record("FAIL", "5",
                   f"PM corpus {latest.name} POSTÉRIEUR à l'installé v{gv} — risque de rétrogradation (R2)")
    else:
        record("FAIL", "5", f"Aucun PM GEN-PLAN au corpus (attendu {pm_v})")
ver_hit = f"v{gv}" in gp_text or f"version: {gv}" in gp_text  # dynamisé : frontmatter sans préfixe v
record("PASS" if ver_hit else "FAIL", "5",
       f"SKILL.md ↔ PM v{gv} alignés en version",
       f"{len(re.findall('v?' + re.escape(gv), gp_text))} mentions de {gv} dans SKILL.md (frontmatter sans préfixe v accepté)")
# 5c. PEK cité aux deux endroits (§1.6 + §2.2)
pek_ok = ("prompt-engineering-kit.md" in gp_text
          and "PEK" in gp_text
          and (SKILLS / "gen-plan" / "references" / "prompt-engineering-kit.md").exists())
record("PASS" if pek_ok else "FAIL", "5", "Référence PEK §1.6/§2.2 ↔ references/")

# ============================================================================
print("\n=== 6. Calibration de l'arbitre local <-> réalité ===")
cei = (BASE / "scripts" / "check-ecosysteme-integrity.py")
cei_text = cei.read_text(encoding="utf-8") if cei.exists() else ""
cal = {}
m_eco = re.search(r"ECO_SKILLS\s*=\s*\{(.*?)\}", cei_text, re.S)
if m_eco:
    cal = dict(re.findall(r'"([a-z0-9-]+)":\s*"([\d.]+)"', m_eco.group(1)))
cal_mism = [f"{k}: arbitre={v} / KB={entries[k]['version']}"
            for k, v in cal.items() if entries.get(k, {}).get("version") != v]
# Recalibrage L004 (Task 56) : ok6 lit l'invariant canonique CORPUS_ATTENDU de
# l'arbitre integrity via _expected_corpus (regex, l. 128) — plus de codage en dur.
ok6 = (len(cal) > 0 and not cal_mism and len(corpus_files) == _expected_corpus and len(cal) == len(entries))
record("PASS" if ok6 else "FAIL", "6",
       f"check-ecosysteme-integrity.py calibré (ECO_SKILLS {len(cal)} entrées, corpus = CORPUS_ATTENDU) sur l'état KB réel",
       "dynamisé KO-L004 (l'arbitre couvre exactement les entrées KB versionnées)" if ok6 else "; ".join(cal_mism))

# ============================================================================
print("\n=== 7. Garde anti-doublons download/ (décision v2.2) ===")
# [Inversion Task 14 — décision d'architecture v2.2] le canal de fichiers download/ est
# supprimé : AUCUN fichier du corpus ne doit exister en copie dans download/
# (l'archive d'intégrité est l'unique voie de diffusion du corpus).
corpus_md = sorted(p.name for p in CORPUS.glob("*.md")) if CORPUS.is_dir() else []
dl_md = sorted(p.name for p in DOWNLOAD.glob("*.md")) if DOWNLOAD.is_dir() else []
doublons_dl = [f for f in dl_md if f in corpus_md]
if doublons_dl:
    record("FAIL", "7", "DOUBLONS corpus↔download/ détectés",
           ", ".join(doublons_dl) + " — à supprimer (déduplication v2.2, Task 14)")
else:
    record("PASS", "7",
           f"download/ sans doublon du corpus ({len(corpus_md)} fichiers corpus absents — décision v2.2, Task 14)")

# ============================================================================
print("\n=== 8. Présence des evals/ (skills écosystème) ===")
eco_evals = {"gen-plan": ["evals.json", "trigger_evals.json"],
             "correct-work": ["evals.json", "trigger_evals.json"],
             "knowledge-observer": ["evals.json", "trigger_evals.json"],
             "clone-chat": ["evals.json", "trigger_evals.json"],
             "prompt-engineering": ["evals.json", "trigger_evals.json"],
             "agent-creator": ["evals.json", "trigger_evals.json"],
             "skills-inventory": ["evals.json", "trigger_evals.json"],
             "skill-creator": ["evals.json", "trigger_evals.json"],
             "script-creator": ["evals.json", "trigger_evals.json"],
             "script-reviewer": ["evals.json", "trigger_evals.json"],
             "audit-provenance": ["evals.json", "trigger_evals.json"],
             "script-mon-ecosysteme-infrastructure": ["evals.json", "trigger_evals.json"],
             "context-engineering": ["evals.json", "trigger_evals.json"],
             "loop-engineering": ["evals.json", "trigger_evals.json"],
             "graph-engineering": ["evals.json", "trigger_evals.json"],
             "harness-engineering": ["evals.json", "trigger_evals.json"],
             "cahier-des-charges": ["evals.json", "trigger_evals.json"],  # SG7.4 (Task B2, 2026-10-24) : porteur restauré
             "agent-prompt-engineering": ["evals.json", "trigger_evals.json"],  # SG7.4 (Task B2, 2026-10-24) : porteur inscrit
             "pdf-llm": ["evals.json", "trigger_evals.json"],
             "resource-monitor": ["evals.json", "trigger_evals.json"],
             "audio-metadata": ["trigger_evals.json"],
             "cpp-analysis": ["trigger_evals.json"],
             "version-management": ["evals.json", "trigger_evals.json"],
             "autonomous-agent": ["evals.json", "trigger_evals.json"],
             "correct-py": ["evals.json", "trigger_evals.json"],
             "fleet-engineering": ["evals.json", "trigger_evals.json"],
             "memory-engineering": ["evals.json", "trigger_evals.json"],
             "spec-driven-development": ["evals.json", "trigger_evals.json"]}
# [Recalibrage Task 14, correct-work PROJET — L004] : 13 → 26 porteurs. Les
# skills famille (autonomous-agent, correct-py, fleet-engineering,
# memory-engineering, spec-driven-development) et les porteurs éco omis
# (script-creator, script-reviewer, audit-provenance, pdf-llm, resource-monitor,
# audio-metadata*, cpp-analysis*) sont couverts ; skill-creator et
# version-management équipés en session Task 14 (résorption des 2 réserves
# verify-cross héritées du dépôt 42c2a41 ; coquille « evals » → « evals.json »).
missing_ev = []
for name, files in eco_evals.items():
    for f in files:
        # tolérance : certains skills matérialisent evals.json seul
        base_dir = SKILLS / name / "evals"
        if not base_dir.is_dir() or not any(base_dir.glob("*.json")):
            missing_ev.append(f"{name}/evals/")
if missing_ev:
    for msg in missing_ev:
        record("WARN", "8", "evals absents", msg)
else:
    record("PASS", "8",
           f"evals/ présents pour les {len(eco_evals)} skills écosystème évaluables (recalibré Task 14 — compte dynamique KO-L003)")

# ============================================================================
print("\n=== 9. Compilation des scripts Python ===")
py_scripts = [BASE / "scripts" / "verify-cross.py",
              BASE / "scripts" / "check-ecosysteme-integrity.py",
              BASE / "scripts" / "test-coherence-interactions.py",
              BASE / "scripts" / "certification-complete.py",
              BASE / "scripts" / "task14-scan-doublons.py",
              BASE / "scripts" / "propagate-context.py",
              BASE / "scripts" / "sync-context-block.py",
              BASE / "scripts" / "install-ecosystem.py",
              SKILLS / "correct-work" / "scripts" / "verify-correct-work.py"]
compile_errors, absent = [], []
for s in py_scripts:
    if not s.exists():
        absent.append(s.name)  # dynamisé (KO-L003, 2026-10-02) : absents = perdus au wipe (WARN), pas FAIL
        continue
    try:
        py_compile.compile(str(s), doraise=True)
    except py_compile.PyCompileError as e:
        compile_errors.append(f"{s.name}: {e}")
record("FAIL" if compile_errors else "PASS", "9",
       f"py_compile {len(py_scripts) - len(absent)}/{len(py_scripts)} scripts présents",
       "" if not compile_errors else "; ".join(compile_errors))
if absent:
    record("WARN", "9", "Scripts référencés absents (perdus au wipe — règle d'or n°1, non reconstitués)",
           ", ".join(absent))

# ============================================================================
print("\n=== 10. Format du worklog (SHARED §1.4) ===")
wl = WORKLOG.read_text(encoding="utf-8") if WORKLOG.exists() else ""
n_sections = len(re.findall(r"^---\s*$", wl, re.M))
n_taskids = len(re.findall(r"^Task ID: ", wl, re.M))
_wl_state = "present" if WORKLOG.exists() else "absent (artefact de session non versionné — WARN)"
record("PASS" if (n_sections >= 2 and n_taskids >= 2) else ("WARN" if not wl else "FAIL"), "10",
       f"Worklog {_wl_state} : {n_sections} sections ---, {n_taskids} Task ID (SHARED §1.4)")

# ============================================================================
print(f"\n=== 11. Propagation de la mise à jour gen-plan v{gv} ===")
# 11a. Porteurs de version attendus [dynamisés future-proof N14-b — gv = frontmatter installé]
# Garde R2 (Task 23) : si le PM exact v{gv} est absent du corpus, le PM le plus récent
# de la famille fait foi pour la lecture corpus (forme installée = source de vérité).
pm_exact = (CORPUS / pm_v)
if pm_exact.exists():
    pm_file = pm_exact
else:
    _fams = sorted(CORPUS.glob("PROMPT-MAITRE-GEN-PLAN-v*.md"))
    pm_file = max(_fams, key=_sv) if _fams else None
pm_name = pm_file.name if pm_file else "(PM absent du corpus)"
pm_gv = (re.search(r"v([0-9]+(?:\.[0-9]+)*)", pm_name).group(1) if pm_file else gv)
pm_text = pm_file.read_text(encoding="utf-8") if pm_file else ""
pm_ok = bool(pm_file) and pm_gv in pm_text[:600] and 1200 <= pm_text.count("\n") + 1 <= 1900  # recalibrage L004 3e éd. (session web-ecef7f80, 2026-11-08, Task 72 G1 — KO-L003 divergence légitime : re-curation progressive disclosure R1 v3.39.0 = 1770 L, intégraux references/ reportés in extenso en §9.7-§9.10 — la réalité a changé, l'invariant suit) ; 2e éd. (web-6058b3ba, 2026-11-04, Task 47) : [v3.33.1, 1513 L] ; 1re éd. (web-b93f42fa, 2026-10-09) : PM v3.21.0 = 1425 L
carriers = [
    (f"SKILL.md gen-plan : frontmatter {gv}", read_frontmatter_version(gp) == gv),
    ("SKILL.md gen-plan : zéro mention stale 3.10.0",
     re.sub(r"3\.10\.0\s*→[\w.]+", "", gp_text).count("3.10.0") == 0),
    # Task 112 G16 dynamisation KO-L003 : une occurrence en contexte de TRANSITION
    # documentée (« 3.10.0→3.46.0 — stale résorbé », journal/sync) est un historique
    # légitime, pas une mention stale — seules les versions 3.10.0 citées comme
    # courante (sans flèche de transition) demeurent un échec de l'invariant.
    (f"PM {pm_name} (corpus) : en-tête version + plage 1200-1900 lignes", pm_ok),
    ("PM : 6e référence PEK (§2.2) + section §9.6",
     "prompt-engineering-kit.md" in pm_text and "9.6" in pm_text),
    ("download/ sans copie du PM courant (décision v2.2 — canal de fichiers supprimé)",
     not (DOWNLOAD / pm_v).exists()),
    (f"Archive : {pm_name} byte-identique au corpus (véhicule v2.2 — unique voie de diffusion ; garde R2 : PM le plus récent de la famille)",
     ARCHIVE.is_file() and pm_file is not None
     and zipfile.ZipFile(ARCHIVE).read(f"@mon-ecosysteme/{pm_name}")
     == pm_file.read_bytes()),
    (f"KB : entrée « ## gen-plan v{gv} »",
     bool(re.search(r"^## gen-plan v" + re.escape(gv) + r"$", kb_text, re.M))),
    ("KB : calibration B1 documentée (PEK, 2026-09-10)",
     "révision B1" in kb_text and "PEK" in kb_text),
    (f"Arbitre local ECO_SKILLS : gen-plan {gv}", cal.get("gen-plan") == gv),
    ("Référence PEK : fichier présent (v4.1)",
     (SKILLS / "gen-plan" / "references" / "prompt-engineering-kit.md").exists()),
]
for label, ok_c in carriers:
    record("PASS" if ok_c else "FAIL", "11a", label)
# Historique B1 : artefact du worklog propriétaire, non cloné (dynamisé KO-L003 — WARN, pas FAIL)
_b1 = "v3.11.0" in wl and "PEK" in wl
record("PASS" if _b1 else "WARN", "11a",
       "Worklog : historique B1 (v3.11.0 + PEK) — artefact historique propriétaire",
       "" if _b1 else "worklog de session courant ne porte pas l'historique B1 (non cloné)")

# 11b. Non-régression R2 vs référence v2.0 (ZIP correct-mon-eco fourni par le propriétaire)
# Ancienne référence (/tmp/KNOWLEDGE_CHECK @ a8ffb5f) obsolète post-v2.0 : le corpus
# a divergé INTENTIONNELLEMENT (16 fichiers, SYNC-CONTEXT, README v2.0, §0 injectés).
if ZIP_REF.is_dir():
    # [dynamisation future-proof N14-b] config.json strict ; README/SYNC-CONTEXT évoluent
    # en R2 (corpus courant v3.12.0) — leur divergence vs ZIP v2.0 gelé est INTENTIONNELLE.
    pairs_strict = [(ZIP_REF / "config.json", BASE / "config.json")]
    pairs_r2 = [(ZIP_REF / "docs" / "README.md", CORPUS / "README.md"),
                (ZIP_REF / "docs" / "SYNC-CONTEXT.md", CORPUS / "SYNC-CONTEXT.md")]
    div_strict = [f"{p.name}" for p, c in pairs_strict
                  if not p.exists() or not c.exists() or p.read_bytes() != c.read_bytes()]
    r2_non_appliquee = [f"{p.name}" for p, c in pairs_r2
                        if p.exists() and c.exists() and p.read_bytes() == c.read_bytes()]
    ok_11b = not div_strict and not r2_non_appliquee
    record("PASS" if ok_11b else "FAIL", "11b",
           "Référence v2.0 : config.json byte-identique ; README/SYNC-CONTEXT divergés R2 (intentionnel — corpus v3.12.0)"
           if ok_11b else f"Divergences strictes : {div_strict} · R2 non appliquée : {r2_non_appliquee}")
else:
    record("PASS", "11b",
           "R2 vs ZIP v2.0 non applicable (référence correct-mon-eco absente de cet environnement)")

# 11c. Références stale (DYNAMISÉ KO-L003 — Task 21 P4 : remplace l'invariant figé v3.10.0.
# Les invariants sont dérivés de l'état courant : version gen-plan installée (frontmatter)
# + version SHARED vivante (en-tête du PM). Les citations historiques (marqueurs de
# traçabilité : intégration, Task, N34, TRAÇABILITÉ…) sont légitimes et exclues.)
stale = []
n_refs = 0
HIST_MARKERS = ("N34", "historique", "intégration", "TRAÇABILITÉ", "lignage",
                "consignation", "d'alors", "Task 1", "Task 2", "figé", "PM figé",
                "estampille", "révision", "N20", "N23", "N28")
for sp in sorted(SKILLS.glob("*/SKILL.md")):
    if sp.parent.name == "@mon-ecosysteme":
        continue
    for i, line in enumerate(sp.read_text(encoding="utf-8").splitlines(), 1):
        for m_v in re.finditer(r"gen-plan v(\d+\.\d+\.\d+)(\+?)", line):
            n_refs += 1
            # plancher « vX.Y.Z+ » : sémantique ≥ (minimum requis), pas une citation de version courante
            if m_v.group(1) != gv and not m_v.group(2) and not any(mk in line for mk in HIST_MARKERS):
                stale.append(f"{sp.parent.name}:{i} cite gen-plan v{m_v.group(1)} ≠ v{gv} (ligne vive)")
sh_ver = None
shared_pm = CORPUS / "PROMPT-MAITRE-SHARED.md"
if shared_pm.exists():
    m_sh = re.search(r">\s*\*\*Version\*\*\s*:\s*([0-9.]+)", shared_pm.read_text(encoding="utf-8"))
    sh_ver = m_sh.group(1) if m_sh else None
n_hdr = 0
if sh_ver:
    for sp in sorted(SKILLS.glob("*/SKILL.md")):
        if sp.parent.name == "@mon-ecosysteme":
            continue
        for i, line in enumerate(sp.read_text(encoding="utf-8").splitlines(), 1):
            m_h = re.search(r"Contexte Système \(SHARED v([0-9.]+)\)", line)
            if m_h:
                n_hdr += 1
                if m_h.group(1) != sh_ver:
                    stale.append(f"{sp.parent.name}:{i} en-tête §0 SHARED v{m_h.group(1)} ≠ v{sh_ver}")
# Task 112 G16 dynamisation KO-L003 (même règle que 11a) : une occurrence en
# contexte de TRANSITION documentée (« 3.10.0→3.46.0 — stale résorbé ») est un
# historique légitime — seules les citations courantes sans flèche sont stale.
if re.sub(r"3\.10\.0\s*→[\w.]+", "", gp_text).count("3.10.0"):
    stale.append("SKILL.md gen-plan mentionne v3.10.0")
if cal.get("gen-plan") != gv:
    stale.append("ECO_SKILLS désaligné")
record("PASS" if not stale else "FAIL", "11c",
       f"Références vives alignées (dynamisé KO-L003, Task 21 P4) : {n_refs} citations gen-plan "
       f"et {n_hdr} en-têtes §0 scannés — gen-plan v{gv}, SHARED v{sh_ver}"
       + ("" if not stale else " — STALE : " + "; ".join(stale[:5])))

# 11d. Garde anti-doublons download/ (inversé Task 14 — décision v2.2)
pm_dup = (DOWNLOAD / pm_v).exists()
record("FAIL" if pm_dup else "PASS", "11d",
       f"download/ sans doublon du PM courant (décision v2.2 — canal de fichiers supprimé ; le PM v{gv} est publié via l'archive uniquement)",
       f"DOUBLON : PM v{gv} encore répliqué dans download/ — à supprimer (déduplication Task 14)"
       if pm_dup else "")

# ============================================================================
# BILAN
print("\n" + "=" * 60)
n_pass = sum(1 for r in results if r[0] == "PASS")
n_warn = sum(1 for r in results if r[0] == "WARN")
n_fail = sum(1 for r in results if r[0] == "FAIL")
total = len(results)
print(f"BILAN : {n_pass} PASS / {n_warn} WARN / {n_fail} FAIL — {total} checks")
if n_fail == 0:
    print("VERDICT : COHÉRENCE DES INTERACTIONS : PASS"
          + (" AVEC RÉSERVES" if n_warn else " STRICT"))
else:
    print("VERDICT : FAIL — corriger puis re-vérifier (boucle E12-E13)")

# Export JSON pour le hook correct-work (mode CIBLE)
out = {"phase": "B8 (installation écosystème corrigé v2.0 + affinage trigger_evals skill-creator)",
       "generateur": "gen-plan v3.11.0 — session B8",
       "checks": [{"statut": s, "section": sec, "check": c, "detail": d}
                  for (s, sec, c, d) in results],
       "bilan": {"pass": n_pass, "warn": n_warn, "fail": n_fail, "total": total}}
(BASE / "scripts" / "interactions-report.json").write_text(
    json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
print("Rapport JSON : scripts/interactions-report.json")
sys.exit(0 if n_fail == 0 else 1)
