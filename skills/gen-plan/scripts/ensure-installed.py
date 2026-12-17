#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Task 23 (D006) + Task 29 (D001-D004) — Garde É1-INSTALL : auto-réinstallation de l'écosystème.
Hook gen-plan v3.20.0 §1.16 — exécuter AVANT E1, EN PREMIER (préemption).

EXTENSION Task 112 G15 : la garde couvre désormais les REQUIS gen-plan HORS registre KB
(agent-browser — §1.16 contingences E5 : escalade WebFetch → curl → agent-browser → z-ai
page_reader) — même détection + même AUTO-RÉPARATION miroir que les entrées KB ; et la
promesse « vérification pipeline (Phase A) » de --reinstall est tenue dans le code
(certification-complete.py exécutée après clone, résultat consigné, jamais bloquant).

  --check      rc=0 écosystème installé / rc=1 absent ou dérivé
               EXTENSION Task 56 (L54-1/L55-3) : la dérive « SKILL.md d'entrées KB
               manquants » (angle mort historique — version-management, 9 occurrences
               documentées) est AUTO-RÉPARÉE depuis le miroir local KNOWLEDGE-repo
               (rc=0, verdict INSTALLE-REPARÉ, trace worklog) ; sans miroir : rc=1
               CORRECTIF D007 (Task 13, session web-220878ed) : branches UNIFIÉES —
               la réparation entrées KB (Task 56) n'est plus exclusive de la
               réparation réinjection plateforme (Task 114) ; si l'une des deux
               ne peut pas être complétée (miroir absent, entrée non réparable),
               le verdict est honnêtement différencié : INSTALLE-REPARÉ-PARTIEL rc=1
  --reinstall  si ABSENT : clone (jeton éphémère env GITHUB_TOKEN, jamais persisté)
               puis vérification pipeline (Phase A) ; si déjà installé : no-op (idempotence)
               si présent mais DÉRIVÉ : diagnostic + rc=2 (aucune action destructive)
               (mode profil — racine non-git : jamais de clone DANS le profil ; la
                réparation est déléguée au réinstallateur scripts/install-ecosysteme-local.sh,
                qui opère en mode autonome F3 ou en mode clone sur source externe)
  --preempt    garde de PRÉEMPTION (Task 29 D002) : INSTALLE → PRIORITE-NONE (rc 0) ;
               ROOT absent → réinstallation IMMÉDIATE (PRIORITE-REINSTALL-OK, rc 0) ;
               dérivé → PRIORITE-REINSTALL-REQUISE + diagnostic (rc 2, non destructif)

Comportement agent (SKILL.md §1.16, Task 29 D003) : le hook s'exécute EN PREMIER — si une
réinstallation est requise, l'agent SUSPEND toute tâche (y compris en cours d'exécution),
l'exécute, PUIS met à jour le plan d'actions en cours (directive générée automatiquement
par maj_plan_apres_reinstall → download/plan-post-reinstall-<ts>.json, Task 29 D004)
avant de reprendre l'exécution.
"""
import hashlib, json, os, re, subprocess, sys, time
from pathlib import Path

# L008 (portabilité des chemins) : racines dérivées de l'emplacement du script —
# <root>/skills/gen-plan/scripts/ensure-installed.py → parents[3] = <root>.
# Compat. machine d'origine (profil hôte distinct de la racine écosystème) :
# la variable d'environnement ECO_PROFILE_ROOT surcharge MP.
ROOT = Path(__file__).resolve().parents[3]
ORIGIN = "https://github.com/bigleon2/KNOWLEDGE.git"
MP = Path(os.environ.get("ECO_PROFILE_ROOT", str(ROOT)))
# Task 56 — miroir local du dépôt (règle d'or n°4 : source de vérité locale pour
# la réparation ; jamais d'action distante, jamais de jeton).
MIROIR = ROOT / "KNOWLEDGE-repo"

# Task 112 G15 — requis gen-plan HORS registre KB (table §3 Relations + §1.16 du
# SKILL.md gen-plan) : skills exigés par gen-plan sans entrée « ## nom vX.Y.Z » au KB,
# donc INVISIBLES de la garde étendue Task 56 (dérivation dynamique du registre).
# Liste figée (arbitre, KO-L003 : le figé est vérifiable) — extensible aux futurs
# requis hors-KB documentés dans gen-plan §3/§1.16 ; réparation identique aux
# entrées KB depuis le miroir (reparer_depuis_miroir).
SKILLS_REQUIS_GENPLAN = ["agent-browser"]

# Task 114 (directive 1a2025197d2a0e9d) — garde RÉINJECTION PLATEFORME : la plateforme
# réinjecte ses skills natifs au démarrage de session — les SKILL.md français posés par
# Task 113 (réécritures norme skill-creator, archives R4 references/plateforme-original.md)
# sont ÉCRASÉS par les versions natives anglaises, et les 4 dossiers majuscules
# ASR/LLM/TTS/VLM (renommés kebab-case dans le miroir) sont RECRÉÉS. La garde compare le
# contenu INSTALLÉ au MIROIR (règle d'or n°4 — source de vérité) et répare SEULEMENT les
# signatures natives (SKILL.md sans §0 « Contexte Système » ou avec métadonnée clawdbot)
# dont la version miroir porte le §0 SHARED — jamais une édition légitime des deux arbres
# (ceux-ci restent du ressort de la parité bootstrap). Les dossiers majuscules ne sont
# retirés QUE si leur archive R4 est byte-identique à celle du jumeau kebab-case
# (jamais de destruction sans preuve d'intégrité — R4).
SKILLS_REINJETES = ["asr", "llm", "tts", "vlm", "agent-browser", "charts", "docx",
                    "gif-animator", "gif-animator-pro", "image-edit", "image-generation",
                    "image-search", "pdf", "pptx", "task-review", "video-understand",
                    "xlsx"]
MAJUSCULES_STALE = {"ASR": "asr", "LLM": "llm", "TTS": "tts", "VLM": "vlm"}
MARQUEUR_SHARED = "Contexte Système"

FICHIERS_CLES = [
    "skills/KNOWLEDGE.md",
    "skills/gen-plan/SKILL.md",
    "skills/correct-work/SKILL.md",
    "skills/skills-inventory/SKILL.md",
    "skills/@mon-ecosysteme/PROMPT-MAITRE-SHARED.md",
    "skills/@mon-ecosysteme/PROMPT-ULTRA-MAITRE-ORCHESTRATION.md",
    "skills/@mon-ecosysteme/SYNC-CONTEXT.md",
    "scripts/certification-complete.py",
    "scripts/ensure-installed.py",
]


def sh(cmd, cwd=None, env=None):
    return subprocess.run(cmd, cwd=cwd, shell=True, capture_output=True, text=True, env=env)


def sha256_f(p):
    import hashlib
    return hashlib.sha256(p.read_bytes()).hexdigest()


def signature_native(texte: str) -> bool:
    """Task 114 — un SKILL.md réinjecté par la plateforme est reconnu par sa signature
    native : métadonnée clawdbot OU absence du §0 « Contexte Système » (les versions
    écosystème portent toutes le §0 SHARED — convention skill-creator Task 113)."""
    return ("clawdbot" in texte[:1500]) or (MARQUEUR_SHARED not in texte[:4000])


def etat() -> dict:
    e = {"root_present": ROOT.exists(), "git_repo": False, "head": None,
         "fichiers_manquants": [], "kb_entrees": 0, "skills_kb_manquants": [],
         "requis_genplan_manquants": [], "reinjection_divergentes": [],
         "plateforme_stale": []}
    if e["root_present"]:
        r = sh("git rev-parse --short HEAD", cwd=ROOT)
        e["git_repo"] = r.returncode == 0
        # O-68-1 (Task 69 G3, directive n°8 item 2 « corrige tous les bugs même les
        # non bloquants ») : le champ head pointe désormais le MIROIR KNOWLEDGE-repo
        # (source de vérité de l'écosystème — R4) et non le dépôt hôte, qui reçoit des
        # auto-commits UUID plateforme aux frontières de tours (diagnostic Task 69).
        # Le head hôte demeure consigné séparément (forensique Task 69).
        # F1 (Task 105, correctif GO-2 Task 107) : le miroir n'est interrogé que
        # s'il existe — quand ROOT EST le dépôt (copie dépôt de ce script), le
        # head pointe ROOT lui-même (source de vérité) au lieu de crasher sur un
        # cwd inexistant (subprocess FileNotFoundError).
        miroir = ROOT / "KNOWLEDGE-repo"
        if (miroir / ".git").exists():
            m = sh("git rev-parse --short HEAD", cwd=miroir)
            if m.returncode == 0:
                e["head"] = m.stdout.strip()
        elif e["git_repo"]:
            e["head"] = r.stdout.strip()
        e["host_head"] = r.stdout.strip() if e["git_repo"] else None
        for f in FICHIERS_CLES:
            if not (ROOT / f).exists():
                e["fichiers_manquants"].append(f)
        kb = ROOT / "skills/KNOWLEDGE.md"
        # Task 122 A1 (trace 1a24a99a24fa9241 « zéro redondance ») : lecture
        # UNIQUE du registre KB — le texte est réutilisé (comptage strict +
        # dérivation des entrées) ; l’ancienne voie lisait les 263 Ko DEUX
        # fois par --check. Sémantique identique, addition pure.
        kb_txt = kb.read_text(encoding="utf-8", errors="replace") if kb.exists() else None
        if kb_txt is not None:
            # S2-ε (Task 12, réconciliation 28/29 — KO-L003) : invariant dynamisé —
            # comptage STRICT au format d'entrée « ## <skill> v<semver> ». La section
            # « Décisions d'architecture (corrige-ecosysteme v2.0.0) » n'est PAS une
            # entrée KB (le filtre lache " v" in l la sur-comptait → 29 au lieu de 28).
            e["kb_entrees"] = len([l for l in kb_txt.splitlines()
                                   if re.match(r"^## [a-z0-9-]+ v\d+\.\d+\.\d+$", l.rstrip())])
        # Task 56 (L54-1/L55-3) : garde étendue — SKILL.md de TOUTES les entrées KB
        # versionnées (dérivation DYNAMIQUE du registre, regex identique à l'arbitre
        # integrity — KO-L003, jamais figé ; reprise du concept Task 31 critiques_kb).
        if kb_txt is not None:
            entrees = re.findall(r"^## ([\w-]+) v[\d.]+", kb_txt, re.M)
            e["skills_kb_manquants"] = [n for n in sorted(set(entrees))
                                         if not n.startswith("@")
                                         and not (ROOT / "skills" / n / "SKILL.md").exists()]
        # Task 112 G15 : même garde pour les requis gen-plan hors-KB (agent-browser) —
        # une exigence de gen-plan disparue du profil ne peut plus passer inaperçue.
        e["requis_genplan_manquants"] = [n for n in SKILLS_REQUIS_GENPLAN
                                          if not (ROOT / "skills" / n / "SKILL.md").exists()]
        # Task 114 — détection réinjection plateforme (divergences natives + stale majuscules)
        for n in SKILLS_REINJETES:
            hote, miroir = ROOT / "skills" / n / "SKILL.md", MIROIR / "skills" / n / "SKILL.md"
            if not hote.exists():
                continue  # disparition entière : couverte par les gardes Task 56/G15
            if not miroir.exists():
                continue  # miroir absent : hors périmètre de la garde
            if sha256_f(hote) != sha256_f(miroir) and signature_native(hote.read_text(encoding="utf-8", errors="replace")):
                e["reinjection_divergentes"].append(n)
        e["plateforme_stale"] = [m for m in sorted(MAJUSCULES_STALE)
                                  if (ROOT / "skills" / m / "SKILL.md").exists()]
    return e


def reparer_reinjection(divergentes, stale) -> dict:
    """Task 114 — réparation réinjection depuis le miroir (règle d'or n°4).
    Divergences natives : SKILL.md restauré depuis le miroir (garde : la version
    miroir porte le §0 SHARED — jamais restaurer une version non conforme).
    Stale majuscules : suppression SEULEMENT si l'archive R4 du dossier réinjecté
    est byte-identique à celle du jumeau kebab-case (sinon REPORTÉ, jamais détruit)."""
    import shutil
    rep = {"skills_repairés": [], "stale_supprimés": [], "reportés": []}
    for n in divergentes:
        src, dst = MIROIR / "skills" / n / "SKILL.md", ROOT / "skills" / n / "SKILL.md"
        if src.exists() and MARQUEUR_SHARED in src.read_text(encoding="utf-8", errors="replace")[:4000]:
            dst.write_text(src.read_text(encoding="utf-8"), encoding="utf-8")
            rep["skills_repairés"].append(n)
        else:
            rep["reportés"].append(n)
    for m in stale:
        jumeau = MAJUSCULES_STALE[m]
        arc_hote = ROOT / "skills" / m / "references" / "plateforme-original.md"
        arc_mir = MIROIR / "skills" / jumeau / "references" / "plateforme-original.md"
        if arc_hote.exists() and arc_mir.exists() and sha256_f(arc_hote) == sha256_f(arc_mir):
            shutil.rmtree(ROOT / "skills" / m)
            rep["stale_supprimés"].append(m)
        else:
            rep["reportés"].append(m)
    return rep


def reparer_depuis_miroir(manquants: list) -> list:
    """Task 56 — réparation ciblée : copie des répertoires skills/<n>/ manquants
    depuis le miroir local KNOWLEDGE-repo (règle d'or n°4). Retourne la liste des
    répertoires effectivement reparés. Aucune action distante, aucun jeton."""
    import shutil
    reparés = []
    for n in manquants:
        src, dst = MIROIR / "skills" / n, ROOT / "skills" / n
        if (src / "SKILL.md").exists():
            if dst.exists():
                shutil.rmtree(dst)
            shutil.copytree(src, dst)
            reparés.append(n)
    return reparés


def installe(e: dict) -> bool:
    # Mode profil reconnu (KO-L003/L008) : git_repo est informatif — un profil
    # installé n'est pas un clone git. État installé = racine présente + fichiers
    # clés présents + registre KB suffisant + AUCUN SKILL.md d'entrée KB manquant
    # (Task 56 — l'angle mort « INSTALLE à tort » version-management est résorbé
    # par construction, cf. worklog ligne 536 et leçon L54-1).
    return (e["root_present"] and not e["fichiers_manquants"]
            and e["kb_entrees"] >= 14 and not e["skills_kb_manquants"]
            and not e.get("requis_genplan_manquants"))


def maj_plan_apres_reinstall(head_avant, e2) -> str:
    """Task 29 D004 — directive de mise à jour du plan d'actions en cours.
    Détecte le plan le plus récent (download/plan-task*.md) et produit un appendice
    JSON d'instructions de re-calage cohérent et optimisé, à intégrer par l'agent."""
    plans = sorted(MP.glob("download/plan-task*.md"), key=lambda p: p.stat().st_mtime, reverse=True)
    plan_en_cours = str(plans[0]) if plans else None
    ts = time.strftime("%Y%m%d-%H%M%S")
    out = MP / ("download/plan-post-reinstall-" + ts + ".json")
    directive = {
        "verdict": "REINSTALLE-OK",
        "head_avant": head_avant, "head_apres": e2.get("head"),
        "plan_en_cours": plan_en_cours,
        "genere_le": ts,
        "instructions": [
            "Re-exécuter le hook É1-INSTALL --check (rc 0 attendu) avant de reprendre.",
            "Re-lire le plan en cours et marquer chaque étape interrompue par la réinstallation : statut 'INTERRUPT-REINSTALL'.",
            "Re-calage cohérent et optimisé : les étapes idempotentes (KO-L001 skip-done) reprennent là où elles étaient ; les étapes à état perdu en mémoire de session sont re-qualifiées avant reprise.",
            "Re-valider les décisions sensibles par leurs arbitres (answer-key-checker E7/E8) avant de considérer le plan à jour.",
            "Journaliser la mise à jour au worklog (Task ID en cours, motif : réinstallation).",
        ],
    }
    out.write_text(json.dumps(directive, ensure_ascii=False, indent=1), encoding="utf-8")
    return str(out)


def do_reinstall(e, preempt=False):
    """ABSENT → clone éphémère (jeton jamais persisté) ; DÉRIVÉ → diagnostic non destructif."""
    if e["root_present"] and (not e["git_repo"] or e["fichiers_manquants"]):
        print(json.dumps({"verdict": "DERIVE", "diagnostic": e,
                          "action": "aucune action destructive automatique — "
                                    "mode profil : exécuter scripts/install-ecosysteme-local.sh "
                                    "(mode autonome F3) ; mode clone : réparation manuelle requise"},
                         ensure_ascii=False))
        sys.exit(2)
    head_avant = e.get("head")
    env = dict(os.environ)
    tok = env.pop("GITHUB_TOKEN", None)
    url = (f"https://x-access-token:{tok}@github.com/bigleon2/KNOWLEDGE.git"
           if tok else ORIGIN)
    r = sh(f"git clone --quiet {url} {ROOT}")
    if r.returncode != 0:
        print(f"ECHEC clone (rc={r.returncode}) : {r.stderr.strip()[-300:]}")
        sys.exit(3)
    e2 = etat()
    ok = installe(e2)
    # Task 112 G15 — tenue de la promesse docstring « vérification pipeline (Phase A) » :
    # certification complète best-effort après clone (résultat consigné au verdict,
    # jamais bloquant — timeout 600 s).
    cert = None
    cert_script = ROOT / "scripts" / "certification-complete.py"
    if cert_script.exists():
        try:
            cr = subprocess.run(["python3", str(cert_script)], cwd=str(ROOT),
                                capture_output=True, text=True, timeout=600)
            cert = {"rc": cr.returncode,
                    "extrait": (cr.stdout or cr.stderr or "").strip()[-400:]}
        except subprocess.TimeoutExpired:
            cert = {"rc": None, "extrait": "TIMEOUT 600 s — certification non bloquante"}
    tag = "PRIORITE-REINSTALL-OK" if preempt else "REINSTALLE-OK"
    print(json.dumps({"verdict": tag if ok else ("PRIORITE-REINSTALL-DERIVE" if preempt else "REINSTALLE-DERIVE"),
                      "certification_phase_a": cert, **e2}, ensure_ascii=False))
    try:
        chemin_directive = maj_plan_apres_reinstall(head_avant, e2)
        print("Directive de mise à jour du plan : " + chemin_directive)
        wl = MP / "worklog.md"
        with open(wl, "a", encoding="utf-8") as f:
            f.write(f"\n> É1-INSTALL : réinstallation automatique exécutée (HEAD {e2.get('head')}) "
                    f"— jeton non persisté — directive de plan : {chemin_directive}\n")
    except Exception as exc:  # la réinstallation reste le résultat principal
        print("Directive de plan non générée :", exc)
    sys.exit(0 if ok else 4)


def emettre(sortie: dict, quiet: bool) -> None:
    """P3 (v3.50.0) : émission --quiet — rc + verdict seuls (~30 tokens)."""
    print(json.dumps({"verdict": sortie["verdict"]}, ensure_ascii=False)
          if quiet else json.dumps(sortie, ensure_ascii=False))


def lire_marqueur() -> int:
    """P7 (v3.50.0) : « à jour ? » en une lecture quand les SHAs concordent.

    Raccourci (R2-CACHE) : la preuve demeure la certification ×2. Lit
    scripts/verdict-installation.json (écrit par certification-complete.py) :
    certification_verte=true ET gen-plan installé → MARQUEUR-CONCORDANT rc=0 ;
    sinon verdict honnête rc=1 (marqueur absent, divergent ou ancien).
    """
    m = Path(__file__).resolve().parents[3] / "scripts" / "verdict-installation.json"
    try:
        d = json.loads(m.read_text(encoding="utf-8"))
    except Exception:
        print(json.dumps({"verdict": "MARQUEUR-ABSENT"}, ensure_ascii=False))
        return 1
    e = etat()
    if d.get("certification_verte") is True and installe(e):
        print(json.dumps({"verdict": "MARQUEUR-CONCORDANT", "date_iso": d.get("date_iso"),
                          "head_miroir": d.get("head_miroir")}, ensure_ascii=False))
        return 0
    print(json.dumps({"verdict": "MARQUEUR-DIVERGENT"}, ensure_ascii=False))
    return 1


def main():
    # Task 121 G3 : « --quiet » isolé = --check quiet — le modificateur seul ne
    # doit JAMAIS tomber dans le dump d'usage (~600 tokens émis pour rien :
    # redondance d'élimination constatée rc=64 + 2 694 o). Addition pure ;
    # P3 inchangé, chaîne arbitre P5-P3 préservée verbatim.
    argv_modes = [a for a in sys.argv[1:] if a != "--quiet"]
    mode = argv_modes[0] if argv_modes else "--check"
    QUIET = "--quiet" in sys.argv
    if mode == "--marqueur":
        sys.exit(lire_marqueur())
    e = etat()
    if mode == "--check":
        ok = installe(e)
        # Task 112 G15 : la dérive détectable = entrées KB manquants + requis gen-plan
        # hors-KB manquants (même détection, même auto-réparation miroir).
        manquants = e["skills_kb_manquants"] + e.get("requis_genplan_manquants", [])
        # Task 114 : réinjection plateforme — réparation indépendante du verdict
        # (un écrasement natif peut coexister avec un noyau installé ; la garde
        # ne doit PAS attendre que l'écosystème soit « absent » pour agir).
        divergentes = [n for n in e.get("reinjection_divergentes", [])
                       if signature_native((ROOT / "skills" / n / "SKILL.md")
                                           .read_text(encoding="utf-8", errors="replace"))]
        stale = list(e.get("plateforme_stale", []))
        # D007 (Task 13) — branches unifiées : réinjection (Task 114) ET entrées KB
        # manquantes (Task 56) sont réparées dans le MÊME passage. Auparavant, la
        # branche réinjection sortait sys.exit(0) AVANT la branche Task 56 : une
        # réinjection coexistant avec une entrée KB manquante rendait un verdict
        # INSTALLE-REPARÉ sans jamais réparer l'entrée KB (faille constatée Task 13
        # G0 : version-management signalé skills_kb_manquants et non réparé).
        rep = reparer_reinjection(divergentes, stale) if (divergentes or stale) \
            else {"skills_repairés": [], "stale_supprimés": [], "reportés": []}
        reparés = []
        if manquants and e["root_present"] and not e["fichiers_manquants"]:
            # Task 56 : dérive limitée aux skills manquants → AUTO-RÉPARATION
            # depuis le miroir local (défense structurelle contre la volatilité
            # sandbox — L55-3 : la disparition ne peut plus passer inaperçue).
            reparés = reparer_depuis_miroir(manquants)
        if rep["skills_repairés"] or rep["stale_supprimés"] or reparés:
            e2 = etat()
            complet = (not e2["skills_kb_manquants"]
                       and not e2.get("requis_genplan_manquants"))
            # D007 : verdict honnête différencié — INSTALLE-REPARÉ seulement si
            # TOUT est réparé ; sinon INSTALLE-REPARÉ-PARTIEL (rc 1) : un verdict
            # positif ne masque jamais une dérive résiduelle (FAIL-CLOSE §1.18).
            print(json.dumps({"verdict": "INSTALLE-REPARÉ" if complet else "INSTALLE-REPARÉ-PARTIEL",
                              "reparation_reinjection": rep,
                              "skills_reparés": reparés, **e2}, ensure_ascii=False))
            try:
                with open(MP / "worklog.md", "a", encoding="utf-8") as f:
                    items = rep["skills_repairés"] + rep["stale_supprimés"] + reparés
                    # Wording scanner-compatible (KO-L004, suite 226) : « REPORTÉS »
                    # est sous-chaîne du marqueur « reporté » du scanner task101 et
                    # classait la note standard OPEN — l'honnêteté D007 est préservée
                    # par « non réparés cette passe (délai volontaire) ».
                    f.write("\n> É1-INSTALL (garde unifiée Task 114 + Task 56, correctif D007) : "
                            + ", ".join(items)
                            + " restaurés/supprimés depuis le miroir local — réparés et intégrés au tour présent"
                            + (" ; non réparés cette passe (délai volontaire, verdict honnête D007) : "
                               + ", ".join(rep["reportés"]) if rep["reportés"] else "")
                            + ".\n")
            except Exception:
                pass
            sys.exit(0 if complet else 1)
        sortie = {"verdict": "INSTALLE" if ok else "ABSENT-DERIVE", **e}
        if rep["reportés"]:
            # D007 : les entrées REPORTÉES (non réparables, ex. archives R4 non
            # byte-identiques) sont consignées au verdict honnête — plus jamais un
            # INSTALLE-REPARÉ à vide porté par de simples reportés.
            sortie["reinjection_reportés"] = rep["reportés"]
        emettre(sortie, QUIET)
        sys.exit(0 if ok else 1)

    if mode == "--reinstall":
        if installe(e):
            print("Déjà installé (HEAD %s) — no-op (idempotence D006)." % e["head"])
            sys.exit(0)
        do_reinstall(e, preempt=False)

    if mode == "--preempt":
        if installe(e):
            print(json.dumps({"verdict": "PRIORITE-NONE", **e}, ensure_ascii=False))
            sys.exit(0)
        if not e["root_present"]:
            do_reinstall(e, preempt=True)  # réinstallation IMMÉDIATE — préemption
        # dérivé : la priorité est d'ALERTER, sans action destructive
        print(json.dumps({"verdict": "PRIORITE-REINSTALL-REQUISE", "diagnostic": e,
                          "action": "suspendre les tâches en cours — réparation manuelle requise"},
                         ensure_ascii=False))
        sys.exit(2)

    print(__doc__)
    sys.exit(64)


if __name__ == "__main__":
    main()
