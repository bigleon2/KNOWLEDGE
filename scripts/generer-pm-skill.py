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
"""generer-pm-skill.py — Génération mécanique du prompt maître à toute montée de version.

Règle KO-L004 v1.1.0 (gen-plan §1.15, leçon L004 matérialisée — directive
utilisateur 2026-10-09) : toute montée de version d'un skill des 4 familles
(gen-plan, correct-work, clone-chat, refactor-guard — décision propriétaire
D009, 2026-10-12 : PMs de la lignée externe ACCEPTÉS non portés — non
verbatim R4 ; le PM canonique démarre à v1.7.0) déclenche, AVANT la certification :
  (1) le recalibrage mécanique des outils dépendants (arbitres, pre-checks,
      skills-meta.json, run-order, SYNC_MAP, miroir, archive) ;
  (2) la génération mécanique du prompt maître de la nouvelle version —
      PROMPT-MAITRE-<famille>-v<version>.md dans skills/@mon-ecosysteme/
      — par le présent script.

Mécanique (méthode B1 généralisée — substitutions verrouillées) :
  - source de vérité : frontmatter `version:` de skills/<famille>/SKILL.md ;
  - base : PM le plus récent du corpus (dérivation dynamique — KO-L003) ;
  - chaque substitution verrouille son motif : si le motif n'apparaît pas
    exactement n fois, ABANDON SANS ÉCRITURE (l'état courant est préservé) ;
  - garde anti-rétrogradation R2 : v_cible < v_PM => ABANDON ;
  - recalibrage croisé inclus : SHARED (référence PM + révision + version),
    PM-INSTALL (ligne §2ter + instantané §A.3 + révision + version, bloc
    CONTEXTE SYSTÈME §0 DÉRIVÉ du SHARED vivant + étiquette §A.3 [Task 95 —
    S4-2, finding R3 Task 91 G2] ; ligne PM-INSTALL §6.1 de SHARED) ;
  - rapport de couverture SKILL.md <-> PM : le script ne masque jamais un
    écart (KO-L003) — les sections du SKILL.md absentes du PM sont listées ;
  - le delta sémantique de la montée (nouvelles sections) n'est PAS inventé :
    il est fourni via --delta <fichier.json> ou complété par l'agent après
    lecture du rapport (le script n'invente jamais de contenu) ;
  - idempotent x2 : re-exécution sur état cohérent = no-op.

Format --delta (JSON) :
  {
    "history": "texte de la ligne d'historique (changements de la montée)",
    "subs": [{"old": "...", "new": "...", "count": 1}, ...]
  }

Usage :
    python3 scripts/generer-pm-skill.py --check
    python3 scripts/generer-pm-skill.py --generate <famille|all> [--delta FILE] [--dry-run]
    python3 scripts/generer-pm-skill.py --refresh-ctx [--dry-run]  # Task 95 — S4-2 : bloc §0 seul

Codes retour : 0 = ok / no-op ; 1 = écart détecté (--check) ; 2 = ABANDON
verrouillé (aucune écriture) ; 3 = usage invalide.
"""

import json
import os
import re
import sys
from datetime import date

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKILLS = os.path.join(BASE, "skills")
CORPUS = os.path.join(SKILLS, "@mon-ecosysteme")
SHARED = os.path.join(CORPUS, "PROMPT-MAITRE-SHARED.md")
PM_INSTALL = os.path.join(CORPUS, "PROMPT-MAITRE-INSTALL-ECOSYSTEME.md")
REPORT = os.path.join(BASE, "scripts", "generer-pm-report.json")

FAMILLES = {
    "gen-plan": "PROMPT-MAITRE-GEN-PLAN",
    "correct-work": "PROMPT-MAITRE-CORRECT-WORK",
    "clone-chat": "PROMPT-MAITRE-CLONE-CHAT",
    # 4e famille — décision propriétaire D009 (2026-10-12, session web-b4d7dd19) :
    # PMs externes ACCEPTÉS non portés (non verbatim, R4) ; PM canonique v1.7.0 bootstrap.
    "refactor-guard": "PROMPT-MAITRE-REFACTOR-GUARD",
}


def abandon(msg, code=2):
    print("ABANDON : %s" % msg)
    sys.exit(code)


def bump_minor(v):
    a, b, c = (int(x) for x in v.split("."))
    return "%d.%d.%d" % (a, b + 1, 0)


def bump_patch(v):
    """Bump PATCH pour le recalibrage SHARED/PM-INSTALL (adaptation locale
    session web-b4d7dd19, règle d'or n°1 — journalisée worklog Task 3) :
    conformité semver (mise à jour de référence interne = PATCH), à
    l'intention consignée D010 du plan certifié (« PM-INSTALL v1.6.1 »)
    et aux précédents mécaniques v3.21.0 (SHARED v1.6.5→v1.6.6,
    PM-INSTALL v1.5.0→v1.5.1). La « Version du prompt » du PM généré
    reste bump_minor (itération substantielle du PM)."""
    a, b, c = (int(x) for x in v.split("."))
    return "%d.%d.%d" % (a, b, c + 1)


def semver_tuple(s):
    m = re.fullmatch(r"(\d+)\.(\d+)\.(\d+)", s.strip())
    if not m:
        abandon("version non semver 3-parties : %r" % s)
    return tuple(int(x) for x in m.groups())


def read(path):
    if not os.path.isfile(path):
        abandon("fichier introuvable : %s" % path)
    with open(path, encoding="utf-8") as f:
        return f.read()


def skill_version(famille):
    content = read(os.path.join(SKILLS, famille, "SKILL.md"))
    m = re.search(r"^version:\s*[\"']?([\d.]+)", content, re.MULTILINE)
    if not m:
        abandon("frontmatter `version:` absent de skills/%s/SKILL.md" % famille)
    return m.group(1)


def pms_of(famille):
    prefix = FAMILLES[famille]
    pms = []
    for name in os.listdir(CORPUS):
        m = re.fullmatch(re.escape(prefix) + r"-v(\d+\.\d+\.\d+)\.md", name)
        if m:
            pms.append((semver_tuple(m.group(1)), m.group(1), name))
    return sorted(pms)


def sub_locked(text, motif, remplace, n, label):
    """Substitution verrouillée : ABANDON sans écriture si count != n."""
    c = text.count(motif)
    if c != n:
        abandon("motif [%s] trouvé %d fois (attendu %d) : %r"
                % (label, c, n, motif[:70]))
    return text.replace(motif, remplace)


# --- D2/D3 (2026-12-30, directive propriétaire « effectue les directives D1 à D6 ») :
# historique vivoté vers l'archive par skill — le PM ne porte que les 3 dernières
# montées (ancre de génération = ligne courante incluse) ; ligne Révision SHARED
# bornée (intégral du lignage à l'archive par skill). ---

HISTO_ARCHIVE = os.path.join(SKILLS, "@historique", "historiques-par-skill")

NOTE_D2 = ("> Historique intégral : `skills/@historique/historiques-par-skill/%s.md` — "
           "§7 borné aux 3 dernières montées (compaction D2, 2026-12-30, directive "
           "propriétaire « effectue les directives D1 à D6 »).")


def archiver_ligne(famille, row):
    """Append dédupliqué (par version) d'une ligne d'historique à l'archive par skill."""
    m = re.match(r"\| (v[\d.]+) ", row)
    if not m:
        return
    path = os.path.join(HISTO_ARCHIVE, "%s.md" % famille)
    if os.path.isfile(path):
        with open(path, encoding="utf-8") as f:
            if any(l.startswith("| %s " % m.group(1)) for l in f):
                return  # déjà archivée — idempotence
    with open(path, "a", encoding="utf-8") as f:
        f.write(row.rstrip("\n") + "\n")


def tronquer_histo7(pm_text, famille, garde=3, note=None):
    """§7 HISTORIQUE DES VERSIONS borné aux `garde` dernières lignes ; les aînées sont
    migrées à l'archive par skill (append dédupliqué). Idempotent : rows <= garde et
    renvoi déjà en place => no-op strict. Retourne (texte, nb_migrées)."""
    marqueur = "compaction D2, 2026-12-30"
    m = re.search(r"^## §7 — (HISTORIQUE DES VERSIONS|Historique)[^\n]*\n", pm_text, re.MULTILINE)
    if not m:
        abandon("%s : en-tête §7 HISTORIQUE DES VERSIONS/Historique introuvable" % famille)
    start = m.end()
    rest = pm_text[start:]
    m2 = re.search(r"^## ", rest, re.MULTILINE)
    section = rest[:m2.start()] if m2 else rest
    lines = section.split("\n")
    idx_rows = [i for i, l in enumerate(lines) if l.startswith("| v")]
    if not idx_rows:
        abandon("%s : aucune ligne d'historique détectée dans §7" % famille)
    rows = [lines[i] for i in idx_rows]
    if len(rows) <= garde:
        if note and marqueur not in section:
            first = idx_rows[0]
            kept = lines[:first] + [note] + lines[first:]
            return pm_text[:start] + "\n".join(kept) + pm_text[start + len(section):], 0
        return pm_text, 0  # déjà borné — idempotence
    for row in rows[garde:]:
        archiver_ligne(famille, row)
    first, last = idx_rows[0], idx_rows[-1]
    kept = lines[:first] + rows[:garde] + ([note] if (note and marqueur not in section) else []) + lines[last + 1:]
    return pm_text[:start] + "\n".join(kept) + pm_text[start + len(section):], len(rows) - garde


def maj_revision(shared, nouvelle_entree):
    """Ligne Révision SHARED BORNÉE (D3, 2026-12-30) : l'entrée courante + renvoi à
    l'archive ; l'ancienne ligne (sortante) est consignée à l'archive par skill avant
    réécriture (ledger append — dédupliqué sur la dernière ligne)."""
    pat = re.compile(r"^> \*\*Révision\*\* : .*$", re.MULTILINE)
    trouves = pat.findall(shared)
    if len(trouves) != 1:
        abandon("SHARED : ligne Révision trouvée %d fois (attendu 1)" % len(trouves))
    path = os.path.join(HISTO_ARCHIVE, "prompt-maitre-shared.md")
    ancienne = trouves[0]
    if os.path.isfile(path):
        with open(path, encoding="utf-8") as f:
            lignes = [l for l in f.read().split("\n") if l.strip()]
        if not lignes or lignes[-1] != ancienne.strip():
            with open(path, "a", encoding="utf-8") as f:
                f.write(ancienne.strip() + "\n")
    else:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write("# Historique des révisions — PROMPT-MAITRE-SHARED.md (ledger D3, 2026-12-30)\n\n"
                    "Lignage intégral des révisions (lignes sortantes, append dédupliqué) — "
                    "source : ligne Révision du SHARED vivant (source unique R4).\n\n" + ancienne.strip() + "\n")
    return pat.sub("> **Révision** : %s Intégral du lignage des révisions : "
                   "`skills/@historique/historiques-par-skill/prompt-maitre-shared.md` (D3, 2026-12-30). "
                   % nouvelle_entree, shared, count=1)


# --- Task 95 (S4-2 — finding R3 Task 91 G2, propositions S4 validées propriétaire
# trace 1a1ded2a59319bb9) : bloc CONTEXTE SYSTÈME de PM-INSTALL DÉRIVÉ du SHARED
# vivant. L'ancien recalibrage §2ter/§A.3 ne touchait jamais le bloc §0 (v1.9.15
# embarquait encore l'extrait v1.7.17 — 21 versions de retard) : la classe de
# drift est éteinte à la source (le générateur ne re-fige plus jamais le §0).
# Sont couverts au passage (même classe, découverts enquête Task 95) :
# l'étiquette §A.3 « Instantané courant (vX, date) » et la colonne « Version
# skill » de la ligne PM-INSTALL au §6.1 de SHARED. ---
CTX_ENTETE = "## ⚙️ CONTEXTE SYSTÈME (Extrait SHARED v"
CTX_INSTRUCTION = "> **INSTRUCTION** : Ce bloc remplace la dépendance de lecture externe."

# D4 (2026-12-30, directive propriétaire « effectue les directives D1 à D6 ») : forme
# canonique COMPACTE du bloc dérivé — l'intégral §0-§1.2 vit dans le SHARED vivant
# (source unique R4) ; le bloc embarqué n'en porte plus une copie (duplication ~5,9 Ko
# éteinte à la source ; l'essentiel opérationnel — variables, conventions, langue,
# référence canonique, protocole de lecture — demeure verbatim ci-dessous).
CTX_COMPACT = (
    "> Écosystème Knowledge : {{SKILLS_ROOT}}=skills/ | {{KB_PATH}}=skills/KNOWLEDGE.md | "
    "{{KB_ENABLED}}=true | {{PROFILE_DEFAULT}}=NORMAL.\n"
    "> Conventions : kebab-case (dossiers/fichiers) | semver | #token (tags) | {{VARIABLE}} | "
    "@mon-ecosysteme/ (PMs — spécifications) | @historique/ (archive documentaire R4 : git mv "
    "byte-identité, jamais édité, jamais source d'installation).\n"
    "> Règle Zéro : skills auto-contenus, versionnés semver, registre KB source de vérité, "
    "dépendances YAML frontmatter, cross-references bidirectionnelles.\n"
    "> Langue : FRANÇAIS exclusif pour tous les échanges avec le propriétaire (règle d'or n°6) — "
    "dès le premier mot de toute session ou reprise ; dérive corrigée immédiatement.\n"
    "> Référence canonique : « mon skill X » = forme installée skills/X/SKILL.md, JAMAIS le PM du "
    "corpus @mon-ecosysteme/ (directive 2026-11-07).\n"
    "> Lecture à l'exécution (SHARED §9) : tout skill/agent/script exécuté lit le §0, ses sections "
    "dédiées du PM SHARED (§3/§4/§7) et les règles d'or (résumé §9 — canonique gen-plan §1.5).\n"
)


def version_shared():
    m = re.search(r"> \*\*Version\*\* : (\d+\.\d+\.\d+)", read(SHARED))
    if not m:
        abandon("version SHARED introuvable dans %s" % SHARED)
    return m.group(1)


def span_ctx_shared(shared_text):
    """Span §0-§1.2 du SHARED vivant (bornes verrouillées : §0 / §1.3)."""
    debut, fin = shared_text.find("## §0 — Règle zéro"), shared_text.find("### §1.3")
    if debut == -1 or fin == -1 or fin <= debut:
        abandon("SHARED : bornes de l'extrait CONTEXTE SYSTÈME (§0 / §1.3) introuvables — état inattendu")
    return shared_text[debut:fin].rstrip() + "\n"


def bloc_ctx(shared_text, sh_version):
    """Bloc CONTEXTE SYSTÈME COMPACT de PM-INSTALL, dérivé du SHARED vivant (KO-L003).
    D4 (2026-12-30) : forme canonique compacte — intégral §0-§1.2 = PROMPT-MAITRE-SHARED.md
    (source unique R4), le bloc dérivé n'embarque plus la copie intégrale."""
    return ("%s%s)\n%s\n%s\n> Intégral §0-§1.2 (source unique R4) : `PROMPT-MAITRE-SHARED.md` — bloc dérivé compact (D4, 2026-12-30).\n---\n"
            % (CTX_ENTETE, sh_version, CTX_INSTRUCTION, CTX_COMPACT))


def refresh_pm_install_ctx(pm_text, shared_text, sh_version):
    """Remplace le bloc CONTEXTE SYSTÈME de PM-INSTALL par l'extrait frais du SHARED vivant.
    Bornes robustes : de l'en-tête §0 jusqu'à l'ancre « ## §0 — Objet et règle zéro »
    (section propre du PM-INSTALL) — insensible au séparateur interne du span."""
    if pm_text.count(CTX_ENTETE) != 1:
        abandon("PM-INSTALL : en-tête CONTEXTE SYSTÈME trouvé %d fois (attendu 1)" % pm_text.count(CTX_ENTETE))
    ancre = "\n## §0 — Objet et règle zéro"
    if pm_text.count(ancre) != 1:
        abandon("PM-INSTALL : ancre « ## §0 — Objet et règle zéro » introuvable ou multiple")
    debut = pm_text.index(CTX_ENTETE)
    fin = pm_text.index(ancre, debut)
    region = pm_text[debut:fin]
    if not region.rstrip().endswith("---"):
        abandon("PM-INSTALL : terminaison « --- » du bloc CONTEXTE SYSTÈME introuvable")
    return pm_text[:debut] + bloc_ctx(shared_text, sh_version) + "\n---\n" + pm_text[fin:]


def maj_ligne_install_shared(shared_text, pi_version):
    """SHARED §6.1 : colonne « Version skill » de la ligne PM-INSTALL portée à la
    version réelle (drift v1.8.0 résorbé — même classe que R3, découverte enquête Task 95)."""
    pat = re.compile(r"^(\| `PROMPT-MAITRE-INSTALL-ECOSYSTEME\.md` \|.*\|) v(\d+\.\d+\.\d+) \|$",
                     re.MULTILINE)
    trouves = list(pat.finditer(shared_text))
    if len(trouves) != 1:
        abandon("SHARED §6.1 : ligne PM-INSTALL trouvée %d fois (attendu 1)" % len(trouves))
    if trouves[0].group(2) == pi_version:
        return shared_text  # déjà frais — idempotence
    return pat.sub(lambda m: "%s v%s |" % (m.group(1), pi_version), shared_text, count=1)


def maj_etiquette_instantane(pm_text, pi_version, aujourdhui):
    """Étiquette §A.3 « Instantané courant (vX, date) » rafraîchie (drift v1.9.4/2026-11-07
    résorbé — précédent Task 76 : étiquette de date §2ter jamais rafraîchie)."""
    pm_text, n = re.subn(r"^Instantané courant \([^)]*\) :",
                         "Instantané courant (v%s, %s) :" % (pi_version, aujourdhui),
                         pm_text, count=1, flags=re.MULTILINE)
    if n != 1:
        abandon("PM-INSTALL §A.3 : ligne « Instantané courant » introuvable (attendue 1)")
    return pm_text


def sections_of(text):
    return sorted(set(re.findall(r"§(\d+(?:\.\d+)*)", text)))


def coverage(skill_text, pm_text):
    sk = sections_of(skill_text)
    pm = sections_of(pm_text)
    return [s for s in sk if s not in pm], sk, pm


def cmd_check():
    report = {"mode": "check", "date": date.today().isoformat(), "familles": {}}
    ecart = False
    for famille in FAMILLES:
        sv = skill_version(famille)
        pms = pms_of(famille)
        pname = pms[-1][2] if pms else None
        st = {"skill": sv, "pm": pname}
        if not pms:
            st["etat"] = "PM-ABSENT"
            ecart = True
        elif semver_tuple(pms[-1][1]) == semver_tuple(sv):
            st["etat"] = "COHERENT"
        elif semver_tuple(pms[-1][1]) < semver_tuple(sv):
            st["etat"] = "PM-ANTERIEUR (KO-L004 v1.1.0 : generer-pm-skill.py --generate %s)" % famille
            ecart = True
        else:
            st["etat"] = "PM-POSTERIEUR (garde R2 : forme installée fait foi — jamais de rétrogradation)"
            ecart = True
        report["familles"][famille] = st
        print("[%s] %-13s SKILL.md v%-7s PM %s" % (st["etat"].split(" ")[0], famille, sv, pname or "ABSENT"))
    with open(REPORT, "w", encoding="utf-8") as f:
        json.dump(report, f, indent=2, ensure_ascii=False)
    print("Rapport : %s" % REPORT)
    sys.exit(1 if ecart else 0)


def generate_famille(famille, delta, dry):
    sv = skill_version(famille)
    pms = pms_of(famille)
    if not pms:
        abandon("aucun PM %s au corpus — génération impossible sans base (fournir le PM initial)" % famille)
    _, old, base_name = pms[-1]
    if semver_tuple(sv) == semver_tuple(old):
        print("[NO-OP] %s déjà cohérent (SKILL.md v%s = PM v%s)" % (famille, sv, old))
        return None
    if semver_tuple(sv) < semver_tuple(old):
        abandon("rétrogradation interdite R2 : SKILL.md v%s < PM v%s" % (sv, old))
    base = read(os.path.join(CORPUS, base_name))
    new = sv
    t = base
    t = sub_locked(t, "— Installation du skill %s v%s" % (famille, old),
                   "— Installation du skill %s v%s" % (famille, new), 1, "titre")
    t = sub_locked(t, "> **Skill cible** : %s v%s" % (famille, old),
                   "> **Skill cible** : %s v%s" % (famille, new), 1, "skill cible")
    m = re.search(r"> \*\*Version du prompt\*\* : (\d+\.\d+\.\d+)", t)
    if not m:
        abandon("« Version du prompt » introuvable dans le PM de base")
    t = sub_locked(t, "> **Version du prompt** : %s" % m.group(1),
                   "> **Version du prompt** : %s" % bump_minor(m.group(1)), 1, "version prompt")
    t = sub_locked(t, "> **Date** : %s" % base_date(base),
                   "> **Date** : %s" % date.today().isoformat(), 1, "date")
    n_yaml = t.count("version: %s" % old)
    if n_yaml == 0:
        print("[WARN] aucun exemplaire YAML `version: %s` dans le PM de base (écart consigné — KO-L003)" % old)
    else:
        t = t.replace("version: %s" % old, "version: %s" % new)
    history_txt = (delta or {}).get("history") or (
        "Génération mécanique KO-L004 v1.1.0 (`scripts/generer-pm-skill.py`) : "
        "montée %s v%s -> v%s — deltas sémantiques à complétion agent "
        "(rapport de couverture : scripts/generer-pm-report.json) ; recalibrage "
        "croisé KO-L004 : SHARED §6.1, PM-INSTALL §2ter/§A.3" % (famille, old, new))
    anchor = "\n| v%s | " % old
    c_anchor = t.count(anchor)
    if c_anchor < 1:
        abandon("ligne d'historique v%s introuvable dans le PM de base" % old)
    idx = t.index(anchor)
    t = t[:idx] + "\n| v%s | %s | %s |" % (new, date.today().isoformat(), history_txt) + t[idx:]
    # D2 (2026-12-30) : la nouvelle ligne vit à l'archive par skill ; le PM ne porte
    # que les 3 dernières montées (ancre de génération = ligne courante incluse).
    archiver_ligne(famille, "| v%s | %s | %s |" % (new, date.today().isoformat(), history_txt))
    t, _migr = tronquer_histo7(t, famille, note=NOTE_D2 % famille)
    # Task 95 (S4-2, extension de classe) : en-tête du bloc §0 Contexte Système
    # du PM de famille rafraîchi à la version SHARED vivante à chaque montée (le
    # recalibrage de ce même tour bump SHARED — d'où bump_patch ci-dessous ; le
    # contenu L2 du bloc demeure la spécification historique du PM — KO-L003).
    t, _n_ctx = re.subn(r"^## §0 — Contexte Système \(SHARED v[\d.]+\)$",
                        "## §0 — Contexte Système (SHARED v%s)" % bump_patch(version_shared()),
                        t, count=1, flags=re.MULTILINE)
    if _n_ctx == 0:
        print("[WARN] %s : aucun en-tête §0 Contexte Système à rafraîchir (écart consigné — KO-L003)" % famille)
    elif _n_ctx > 1:
        abandon("%s : en-têtes §0 Contexte Système multiples (%d) — état inattendu" % (famille, _n_ctx))
    for s in (delta or {}).get("subs", []):
        t = sub_locked(t, s["old"], s["new"], int(s.get("count", 1)),
                       "delta %s" % famille)
    missing, sk_secs, pm_secs = coverage(read(os.path.join(SKILLS, famille, "SKILL.md")), t)
    return {"famille": famille, "old": old, "new": new, "text": t,
            "yaml_subs": n_yaml, "coverage_missing": missing,
            "skill_sections": len(sk_secs), "pm_sections": len(pm_secs)}


def base_date(text):
    m = re.search(r"> \*\*Date\*\* : (\d{4}-\d{2}-\d{2})", text)
    return m.group(1) if m else abandon("date du PM de base introuvable")


def recalibrage(results, dry):
    """SHARED (§6.1 + révision + version) et PM-INSTALL (§2ter + §A.3 + révision + version)."""
    today = date.today().isoformat()
    shared = read(SHARED)
    pm_install = read(PM_INSTALL)
    sh_old = re.search(r"> \*\*Version\*\* : (\d+\.\d+\.\d+)", shared).group(1)
    sh_new = bump_patch(sh_old)
    pi_old = re.search(r"^Version : (\d+\.\d+\.\d+)", pm_install, re.MULTILINE).group(1)
    pi_new = bump_patch(pi_old)
    fams = " · ".join("%s v%s→v%s" % (r["famille"], r["old"], r["new"]) for r in results)
    for r in results:
        f, old, new = r["famille"], r["old"], r["new"]
        ref = "%s-v%s.md" % (FAMILLES[f], old)
        c = shared.count(ref)
        if c == 0:
            print("[WARN] SHARED : référence %r absente (écart consigné — KO-L003)" % ref)
        else:
            shared = shared.replace(ref, "%s-v%s.md" % (FAMILLES[f], new))
        pat = re.compile(r"^\| %s \| `%s-v%s\.md` \| %s v%s \| (\d+) \|\s*$"
                         % (f, FAMILLES[f], re.escape(old), f, re.escape(old)), re.MULTILINE)
        m = pat.findall(pm_install)
        if len(m) != 1:
            abandon("PM-INSTALL §2ter : ligne %s v%s trouvée %d fois (attendu 1)" % (f, old, len(m)))
        pm_install = pat.sub("| %s | `%s-v%s.md` | %s v%s | %s |" % (f, FAMILLES[f], new, f, new, m[0]),
                             pm_install, count=1)
        mi = re.search(r"^Instantané courant \([^)]*\) : (.+)$", pm_install, re.MULTILINE)
        if mi and ("%s v%s" % (f, old)) in mi.group(1):
            ligne_new = mi.group(0).replace("%s v%s" % (f, old), "%s v%s" % (f, new))
            pm_install = sub_locked(pm_install, mi.group(0), ligne_new, 1, "instantané §A.3")
    # Task 76 (faille F5) : rafraîchissement de l'étiquette de date §2ter — le
    # générateur mettait à jour la table mais jamais son en-tête daté, laissant
    # une étiquette périmée (constaté v1.9.8→v1.9.10 : table à jour, étiquette
    # restée « au 2026-10-12 »). Substitution verrouillée (abandon si absente).
    pm_install, _n_date = re.subn(
        r"(### PMs sources des étapes 3-6 \(dernières versions au )\d{4}-\d{2}-\d{2}(\))",
        r"\g<1>%s\g<2>" % today, pm_install, count=1)
    if _n_date != 1:
        abandon("PM-INSTALL §2ter : étiquette de date « dernières versions au » introuvable (attendue 1 fois)")
    # Task 95 (S4-2 — finding R3 Task 91 G2) : bloc CONTEXTE SYSTÈME de PM-INSTALL
    # dérivé du SHARED vivant à CHAQUE montée (extinction de la classe « §0 figé »),
    # étiquette §A.3 et ligne PM-INSTALL §6.1 (SHARED) rafraîchies au passage.
    pm_install = refresh_pm_install_ctx(pm_install, shared, sh_new)
    pm_install = maj_etiquette_instantane(pm_install, pi_new, today)
    shared = maj_ligne_install_shared(shared, pi_new)
    shared = sub_locked(shared, "> **Version** : %s" % sh_old, "> **Version** : %s" % sh_new, 1, "version SHARED")
    shared = maj_revision(shared, "%s (montée %s, KO-L004 v1.1.0) — **v%s** : §6.1 — référence(s) PM portée(s) "
                          "à la/les version(s) générée(s) mécaniquement (`scripts/generer-pm-skill.py` — substitutions "
                          "verrouillées, recalibrage inclus). " % (today, fams, sh_new))
    pm_install = sub_locked(pm_install, "Version : %s" % pi_old, "Version : %s" % pi_new, 1, "version PM-INSTALL")
    anchor = "\n| v%s | " % pi_old
    if pm_install.count(anchor) < 1:
        abandon("PM-INSTALL : ligne d'historique v%s introuvable" % pi_old)
    idx = pm_install.index(anchor)
    row = "\n| v%s | %s | KO-L004 v1.1.0 — génération mécanique du PM à toute montée de version (`scripts/generer-pm-skill.py`) : %s ; recalibrage croisé : SHARED v%s (§6.1), §2ter, §A.3 |" % (
        pi_new, today, fams, sh_new)
    pm_install = pm_install[:idx] + row + pm_install[idx:]
    # D5 (2026-12-30) : même discipline que les familles — ligne archivée, §7 borné.
    archiver_ligne("install-ecosysteme", row.strip())
    pm_install, _migr = tronquer_histo7(pm_install, "install-ecosysteme")
    if dry:
        print("[DRY-RUN] aucune écriture — SHARED v%s→v%s, PM-INSTALL v%s→v%s" % (sh_old, sh_new, pi_old, pi_new))
        return
    with open(SHARED, "w", encoding="utf-8") as f:
        f.write(shared)
    with open(PM_INSTALL, "w", encoding="utf-8") as f:
        f.write(pm_install)
    print("Recalibrage écrit : SHARED v%s, PM-INSTALL v%s" % (sh_new, pi_new))
    return sh_new, pi_new


def refresh_ctx(dry):
    """Task 95 (S4-2 — finding R3 Task 91 G2) : rafraîchit SOLO le bloc CONTEXTE
    SYSTÈME de PM-INSTALL depuis le SHARED vivant (+ étiquette §A.3 + ligne §6.1
    de SHARED), SANS montée de famille — PM-INSTALL +1 PATCH, SHARED +1 PATCH
    (référence §6.1). Idempotent : NO-OP (aucune écriture, aucun bump) si frais."""
    today = date.today().isoformat()
    shared = read(SHARED)
    pm_install = read(PM_INSTALL)
    sh_old = re.search(r"> \*\*Version\*\* : (\d+\.\d+\.\d+)", shared).group(1)
    pi_old = re.search(r"^Version : (\d+\.\d+\.\d+)", pm_install, re.MULTILINE).group(1)
    if bloc_ctx(shared, sh_old) in pm_install and maj_ligne_install_shared(shared, pi_old) == shared:
        print("[NO-OP] bloc CONTEXTE SYSTÈME déjà frais (extrait SHARED v%s embarqué ; ligne §6.1 à v%s) — rien à faire."
              % (sh_old, pi_old))
        return
    sh_new, pi_new = bump_patch(sh_old), bump_patch(pi_old)
    # (1) SHARED : ligne PM-INSTALL §6.1 + version + révision
    shared = maj_ligne_install_shared(shared, pi_new)
    shared = sub_locked(shared, "> **Version** : %s" % sh_old, "> **Version** : %s" % sh_new, 1, "version SHARED")
    shared = maj_revision(shared, "%s (Task 95 — refresh-ctx S4-2, finding R3 Task 91 G2 résorbé, propositions S4 validées trace 1a1ded2a59319bb9) — **v%s** : §6.1 — ligne PM-INSTALL portée à v%s ; bloc CONTEXTE SYSTÈME de PM-INSTALL désormais DÉRIVÉ du SHARED vivant (`--refresh-ctx` + recalibrage étendu aux montées). "
                          % (today, sh_new, pi_new))
    # (2) PM-INSTALL : bloc §0 <- extrait frais + étiquette §A.3 + version + historique
    pm_install = refresh_pm_install_ctx(pm_install, shared, sh_new)
    pm_install = maj_etiquette_instantane(pm_install, pi_new, today)
    pm_install = sub_locked(pm_install, "Version : %s" % pi_old, "Version : %s" % pi_new, 1, "version PM-INSTALL")
    anchor = "\n| v%s | " % pi_old
    if pm_install.count(anchor) < 1:
        abandon("PM-INSTALL : ligne d'historique v%s introuvable" % pi_old)
    idx = pm_install.index(anchor)
    row = ("\n| v%s | %s | Task 95 — S4-2 (finding R3 Task 91 G2, propositions S4 validées trace 1a1ded2a59319bb9) : extension du générateur au bloc CONTEXTE SYSTÈME — l'extrait §0-§1.2 est désormais DÉRIVÉ du SHARED vivant (mode --refresh-ctx + recalibrage étendu ; extinction de la classe de drift « §0 figé v1.7.17 ») ; étiquette §A.3 rafraîchie (v1.9.4 stale) ; ligne PM-INSTALL §6.1 SHARED portée v1.8.0→v%s |"
           % (pi_new, today, pi_new))
    pm_install = pm_install[:idx] + row + pm_install[idx:]
    # D5 (2026-12-30) : même discipline que les familles — ligne archivée, §7 borné.
    archiver_ligne("install-ecosysteme", row.strip())
    pm_install, _migr = tronquer_histo7(pm_install, "install-ecosysteme")
    if dry:
        print("[DRY-RUN] aucune écriture — SHARED v%s→v%s, PM-INSTALL v%s→v%s (bloc CONTEXTE SYSTÈME ← extrait SHARED v%s)"
              % (sh_old, sh_new, pi_old, pi_new, sh_new))
        return
    with open(SHARED, "w", encoding="utf-8") as f:
        f.write(shared)
    with open(PM_INSTALL, "w", encoding="utf-8") as f:
        f.write(pm_install)
    print("Refresh-ctx écrit : SHARED v%s, PM-INSTALL v%s (bloc CONTEXTE SYSTÈME ← extrait SHARED v%s)"
          % (sh_new, pi_new, sh_new))


def run_generate(target, delta_path, dry):
    familles = list(FAMILLES) if target == "all" else [target]
    if target != "all" and target not in FAMILLES:
        abandon("famille inconnue : %s (attendu : %s)" % (target, ", ".join(FAMILLES)), 3)
    delta = json.load(open(delta_path, encoding="utf-8")) if delta_path else {}
    results = [r for r in (generate_famille(f, delta, dry) for f in familles) if r]
    if not results:
        with open(REPORT, "w", encoding="utf-8") as f:
            json.dump({"mode": "generate", "date": date.today().isoformat(), "resultat": "no-op"}, f, indent=2, ensure_ascii=False)
        print("Rien à générer — corpus cohérent.")
        return
    if not dry:
        for r in results:
            out = os.path.join(CORPUS, "%s-v%s.md" % (FAMILLES[r["famille"]], r["new"]))
            with open(out, "w", encoding="utf-8") as f:
                f.write(r["text"])
            print("PM écrit : %s (%d lignes)" % (out, r["text"].count("\n")))
    recalibrage(results, dry)
    rep = {"mode": "generate", "date": date.today().isoformat(), "dry_run": dry,
           "familles": [{"famille": r["famille"], "old": r["old"], "new": r["new"],
                         "yaml_subs": r["yaml_subs"], "coverage_missing": r["coverage_missing"],
                         "skill_sections": r["skill_sections"], "pm_sections": r["pm_sections"]} for r in results]}
    with open(REPORT, "w", encoding="utf-8") as f:
        json.dump(rep, f, indent=2, ensure_ascii=False)
    for r in results:
        if r["coverage_missing"]:
            print("[WARN] couverture %s : sections SKILL.md absentes du PM : %s (complétion agent — KO-L003)"
                  % (r["famille"], ", ".join("§" + s for s in r["coverage_missing"])))
        else:
            print("[OK] couverture %s : toutes les sections SKILL.md représentées dans le PM" % r["famille"])
    print("Rapport : %s" % REPORT)


def main():
    args = sys.argv[1:]
    if "--check" in args:
        cmd_check()
    elif "--generate" in args:
        i = args.index("--generate")
        target = args[i + 1] if i + 1 < len(args) else abandon("--generate exige <famille|all>", 3)
        dry = "--dry-run" in args
        delta_path = args[args.index("--delta") + 1] if "--delta" in args else None
        run_generate(target, delta_path, dry)
    elif "--refresh-ctx" in args:
        refresh_ctx("--dry-run" in args)
    else:
        print(__doc__)
        sys.exit(3)


if __name__ == "__main__":
    main()
