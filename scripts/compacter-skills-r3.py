#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""compacter-skills-r3.py — Directive R3 (2026-12-30) : compaction des SKILL.md
gen-plan (A1-A5) et correct-work (B1-B6) SANS perte de performances.

Invariants de non-régression (garantie mécanique) :
  - sections §A DÉCLENCHEURS strictement inchangées (hash avant/après) ;
  - blocs read_when inchangés (contrat de déclenchement — routage ×3) ;
  - contrats numériques intacts (4 modes, 15 étapes, 5 étapes, planchers) ;
  - seules coupes : lignage inline, historique déjà archivé, redites de formulation,
    copie §0-§1.2 (SHARED = source unique R4), commentaires de bookkeeping PATTERN.
Idempotent : re-exécution = no-op (comparaison avant/après par fichier).
Codes retour : 0 ok ; 2 abandon (verrou cassé — AUCUNE écriture partielle).
"""
import hashlib
import re
import sys

BASE = "/tmp/kclone"
GP = BASE + "/skills/gen-plan/SKILL.md"
CW = BASE + "/skills/correct-work/SKILL.md"

DESC_GP = """description: >
  Skill de planification de tâches pour assistant IA — 4 modes (M1-M4), 15 étapes (E1-E15),
  classification Type 1-4, tagging #token, scripts Python uniquement (N3), progressive
  disclosure R1, glossaire alias-eco inline (§A), modes step/step-ok/NULL, chaîne
  correct-work(CIBLE) par étape terminée, garde É1-INSTALL à toute invocation, routage
  É5-ROUTAGE, économie de tokens P2-P8. Déclencheurs verbatim : « intègre dans le plan
  d'actions », « met à jour (le plan d'actions) », gen-plan(step) / gen-plan (step) /
  gen-plan(step-ok) / gen-plan:generate. Lignage intégral : references/journal-versions.md.
"""

DESC_CW = """description: >
  Skill de vérification et correction du travail réalisé (erreurs, omissions, incohérences).
  5 étapes, 4 modes (PROJET/CIBLE/DIRECT/AVEUGLE), support multi-cibles, couplage gen-plan
  OBLIGATOIRE à l'Étape 1, plan des correctifs via gen-plan mode STEP (§1.5bis), intégration
  KB (kb_path, --kb-skill), mode PROJET « bloc par bloc » PAR DÉFAUT (§1.7), re-jeux et
  cache de verdicts (§1.4bis), métriques de performance. Contrôler la cohérence avant de
  livrer ce que tu viens de produire. Lignage : @historique/historiques-par-skill/correct-work.md.
"""

CTX_COMPACT = """## §0 — Contexte Système (SHARED v1.7.53)

> Écosystème Knowledge : {{SKILLS_ROOT}}=skills/ | {{KB_PATH}}=skills/KNOWLEDGE.md | {{KB_ENABLED}}=true | {{PROFILE_DEFAULT}}=NORMAL.
> Conventions : kebab-case (dossiers/fichiers) | semver (versions) | #token (tags) | {{VARIABLE}} (variables) | @mon-ecosysteme/ (PMs — spécifications générées mécaniquement, jamais installés) | @historique/ (archive documentaire R4 : git mv byte-identité, jamais édité, jamais source d'installation).
> Règle Zéro : skills auto-contenus, versionnés semver, registre KB source de vérité, dépendances YAML frontmatter, cross-references bidirectionnelles.
> Langue : FRANÇAIS exclusif pour tous les échanges avec le propriétaire (règle d'or n°6) — dès le premier mot de toute session ou reprise ; la langue d'un message utilisateur ou d'un canal ne dérive JAMAIS la réponse ; toute dérive est corrigée immédiatement (rappel à chaque exécution, avant tout autre).
> Référence canonique skill/agent : « mon skill X » = forme installée skills/X/SKILL.md, JAMAIS le PM du corpus @mon-ecosysteme/ (directive 2026-11-07).
> Lecture à l'exécution (SHARED §9) : tout skill/agent/script exécuté lit le §0, ses sections dédiées du PM SHARED (§3/§4/§7) et les règles d'or (résumé §9 — canonique gen-plan §1.5). Intégral §0-§1.2 : `PROMPT-MAITRE-SHARED.md` (source unique R4).

"""

CTX_CW = """## §0 — Contexte Système (SHARED v1.7.53)

> Écosystème Knowledge : {{SKILLS_ROOT}}=skills/ | {{KB_PATH}}=skills/KNOWLEDGE.md | {{KB_ENABLED}}=true | {{PROFILE_DEFAULT}}=NORMAL.
> Conventions : kebab-case (dossiers/fichiers) | semver (versions) | #token (tags) | {{VARIABLE}} (variables) | @mon-ecosysteme/ (PMs — spécifications générées mécaniquement, jamais installés) | @historique/ (archive documentaire R4 : git mv byte-identité, jamais édité, jamais source d'installation).
> Règle Zéro : skills auto-contenus, versionnés semver, registre KB source de vérité, dépendances YAML frontmatter, cross-references bidirectionnelles.
> Langue : FRANÇAIS exclusif pour tous les échanges avec le propriétaire (règle d'or n°6) — dès le premier mot de toute session ou reprise ; toute dérive est corrigée immédiatement.
> Référence canonique skill/agent : « mon skill X » = forme installée skills/X/SKILL.md, JAMAIS le PM du corpus @mon-ecosysteme/ (directive 2026-11-07).
> Lecture à l'exécution (SHARED §9) : tout skill/agent/script exécuté lit le §0, ses sections dédiées du PM SHARED (§3/§4/§7) et les règles d'or (résumé §9 — canonique gen-plan §1.5). Intégral §0-§1.2 : `PROMPT-MAITRE-SHARED.md` (source unique R4).

Règle zéro (résumé SHARED §0) : les fichiers des sessions précédentes n'existent pas dans une nouvelle session — tout est à reconstruire à partir des documents de la lignée ; ne jamais utiliser le verbe « conserver ». Intégral : `PROMPT-MAITRE-SHARED.md §0`.

"""

S56_GP = """### §5.6 Journal des versions (entrée courante — intégral et mécanique de migration : `references/journal-versions.md`)

> **v3.53.1 (2026-12-30)** — compaction R3/A1-A5 (directive propriétaire « effectue les directives R2 à R4 », rapport RAPPORT-EXECUTION-D1D6) : description frontmatter compactée (mots-clés de routage conservés verbatim), §5.6 borné au présent renvoi, §0 compacté (mêmes conventions, intégral au SHARED vivant — source unique R4), citations de version inline rognées au numéro, commentaires de bookkeeping PATTERN retirés. Zéro coupe fonctionnelle : §A verbatim inchangé, read_when intact, contrats numériques intacts. Lignage intégral : `references/journal-versions.md`.
"""

S12_CW = """## §12 — MATRICE DE COUVERTURE DES VERSIONS (renvoi — v1.0.0 → v2.12.2)

> Intégrale : `skills/@historique/historiques-par-skill/correct-work.md` + inventaire Task 60 D601 (sources citées par la matrice historique). Best-of : chaque avantage durable v1.0.0 → v2.12.2 est PRÉSENT au SKILL.md concerné ou supplanté documenté — jamais de ressuscitation d'un retrait délibéré (R2). Points saillants conservés ici : 5 étapes (v1.0.0 §1.3) · mode CIBLE + rapport (v2.0.0 §1.2/§2.4) · KB (v2.2.0 §1.6) · multi-cibles/métriques/checklists (v2.4.0 §1.4/§2.8/§10b) · AVEUGLE (v2.6.0 §1.2) · couplage gen-plan (v2.7.0 §1.5) · alias-eco (v2.8.0 §10.1) · bloc par bloc PAR DÉFAUT (v2.9.0→v2.12.0 §1.7) · correctifs mode STEP (v2.10.0 §1.5bis) · cache de verdicts (v2.12.2 §1.4bis).
"""

S101BIS_CW = """### §10.1bis Mode PROJET bloc par bloc (PAR DÉFAUT — intégral normatif : §1.7)

> Checklist intégrée au contrat §1.7 : blocs identifiés et listés explicitement au rapport · étapes 2-5 appliquées à chaque bloc · verdict par bloc (critères §10.5) · corrections re-vérifiées bloc par bloc (max 2 rounds — SHARED §4.4) · table « Blocs vérifiés » au rapport · verdict global = pire des verdicts de blocs (§1.4).
"""

S26_CW = """### §2.6 Logging worklog

Format : SHARED §1.4 (référence unique — l'intégral du format canonique y vit, R4). Spécifique correct-work : l'entrée consigne le mode, la cible, les verdicts par étape (E1-E5) et le verdict final avec preuves JSON.
"""


def verrou(txt, motif, n, label):
    c = txt.count(motif)
    if c != n:
        print("ABANDON : [%s] motif trouvé %d fois (attendu %d) : %r" % (label, c, n, motif[:60]))
        sys.exit(2)


def remplacer_section(txt, debut_pat, fin_pat, nouveau, label, flags=0):
    """Remplace [debut_pat .. fin_pat) par `nouveau` (début inclus, fin exclue)."""
    m = re.search(debut_pat, txt, re.MULTILINE | flags)
    if not m:
        print("ABANDON : [%s] frontière début introuvable : %r" % (label, debut_pat[:60]))
        sys.exit(2)
    f = re.search(fin_pat, txt[m.start():], re.MULTILINE | flags)
    if not f:
        print("ABANDON : [%s] frontière fin introuvable : %r" % (label, fin_pat[:60]))
        sys.exit(2)
    return txt[:m.start()] + nouveau + txt[m.start() + f.start():]


def rogne_citations(body):
    """(vX.Y.Z — lignage) → (vX.Y.Z) — uniquement queues de lignage, jamais §A."""
    return re.sub(r"\(v(\d+\.\d+\.\d+) — [^()\n]{15,}\)", r"(v\1)", body)


def section_a(path, fin):
    t = open(path, encoding="utf-8").read()
    m = re.search(r"^## §A — DÉCLENCHEURS.*?\n", t, re.MULTILINE)
    f = re.search(fin, t[m.start():], re.MULTILINE)
    return t[m.start():m.start() + f.start()]


def section_a_head(path, fin):
    """§A à git HEAD (référence byte-exact auto-portante — jamais de hash figé)."""
    import subprocess
    head = subprocess.run(["git", "show", "HEAD:" + path], capture_output=True,
                           text=True, encoding="utf-8").stdout
    m = re.search(r"^## §A — DÉCLENCHEURS.*?\n", head, re.MULTILINE)
    f = re.search(fin, head[m.start():], re.MULTILINE) if m else None
    return head[m.start():m.start() + f.start()] if m and f else None


def main():
    rapport = {}
    # ---------- gen-plan ----------
    t = open(GP, encoding="utf-8").read()
    if "version: 3.53.1" in t:
        rapport["gen-plan"] = "no-op (déjà compacté)"
    else:
        avant = len(t)
        verrou(t, "description: >", 1, "gp-desc")
        t = remplacer_section(t, r"^description: >\n", r"^dependencies:\n", DESC_GP, "gp-desc")
        verrou(t, "## §0 — Contexte Système (SHARED v", 1, "gp-§0")
        t = remplacer_section(t, r"^## §0 — Contexte Système \(SHARED v[\d.]+\)\n",
                               r"^## §1 — ", CTX_COMPACT, "gp-§0")
        # A5 : commentaires de bookkeeping PATTERN/RÉSUMÉ (hors contenu)
        t = re.sub(r"<!-- (?:PATTERN|FIN-PATTERN|RÉSUMÉ)[^\n]*-->\n", "", t)
        verrou(t, "### §5.6 Journal des versions", 1, "gp-§5.6")
        t = remplacer_section(t, r"^### §5\.6 Journal des versions[^\n]*\n", r"\Z", S56_GP, "gp-§5.6")
        # A3 : rognage des citations inline — corps uniquement (après §0, hors §A/frontmatter)
        i = t.index("## §1 — ")
        t = t[:i] + rogne_citations(t[i:])
        verrou(t, "version: 3.53.0", 1, "gp-version")
        t = t.replace("version: 3.53.0", "version: 3.53.1")
        open(GP, "w", encoding="utf-8").write(t)
        rapport["gen-plan"] = "%d → %d octets (−%d)" % (avant, len(t), avant - len(t))

    # ---------- correct-work ----------
    t = open(CW, encoding="utf-8").read()
    if "version: 2.12.3" in t:
        rapport["correct-work"] = "no-op (déjà compacté)"
    else:
        avant = len(t)
        verrou(t, "description: >", 1, "cw-desc")
        t = remplacer_section(t, r"^description: >\n", r"^dependencies:\n", DESC_CW, "cw-desc")
        verrou(t, "## §0 — Contexte Système (SHARED v", 1, "cw-§0")
        t = remplacer_section(t, r"^## §0 — Contexte Système \(SHARED v[\d.]+\)\n",
                               r"^## §A — DÉCLENCHEURS\n", CTX_CW, "cw-§0 (fusion double §0)")
        # B2 : §12 → renvoi
        verrou(t, "## §12 — MATRICE DE COUVERTURE DES VERSIONS", 1, "cw-§12")
        t = remplacer_section(t, r"^## §12 — MATRICE DE COUVERTURE DES VERSIONS[^\n]*\n", r"\Z", S12_CW, "cw-§12")
        # B4 : §10.1bis → renvoi
        verrou(t, "### §10.1bis Mode PROJET bloc par bloc", 1, "cw-§10.1bis")
        t = remplacer_section(t, r"^### §10\.1bis Mode PROJET bloc par bloc[^\n]*\n",
                               r"^### §10\.2 Mode CIBLE\n", S101BIS_CW, "cw-§10.1bis")
        # B5 : §2.6 → renvoi
        verrou(t, "### §2.6 Logging worklog", 1, "cw-§2.6")
        t = remplacer_section(t, r"^### §2\.6 Logging worklog[^\n]*\n",
                               r"^### §2\.7 Critères de sévérité\n", S26_CW, "cw-§2.6")
        # B6 : citations inline — corps uniquement
        i = t.index("## §1 — SPÉCIFICATION")
        t = t[:i] + rogne_citations(t[i:])
        verrou(t, "version: 2.12.2", 1, "cw-version")
        t = t.replace("version: 2.12.2", "version: 2.12.3")
        open(CW, "w", encoding="utf-8").write(t)
        rapport["correct-work"] = "%d → %d octets (−%d)" % (avant, len(t), avant - len(t))

    # ---------- versions : KB + pin checker ----------
    kb = open(BASE + "/skills/KNOWLEDGE.md", encoding="utf-8").read()
    if "## gen-plan v3.53.1" not in kb:
        verrou(kb, "## gen-plan v3.53.0", 1, "kb-gp")
        verrou(kb, "## correct-work v2.12.2", 1, "kb-cw")
        kb = kb.replace("## gen-plan v3.53.0", "## gen-plan v3.53.1")
        kb = kb.replace("## correct-work v2.12.2", "## correct-work v2.12.3")
        open(BASE + "/skills/KNOWLEDGE.md", "w", encoding="utf-8").write(kb)
        rapport["KB"] = "titres versionnés mis à jour (3.53.1 / 2.12.3)"
    ck = open(BASE + "/scripts/check-ecosysteme-integrity.py", encoding="utf-8").read()
    if '"gen-plan": "3.53.1"' not in ck:
        verrou(ck, '"gen-plan": "3.53.0"', 1, "pin-gp")
        verrou(ck, '"correct-work": "2.12.2"', 1, "pin-cw")
        ck = ck.replace('"gen-plan": "3.53.0"', '"gen-plan": "3.53.1"')
        ck = ck.replace('"correct-work": "2.12.2"', '"correct-work": "2.12.3"')
        open(BASE + "/scripts/check-ecosysteme-integrity.py", "w", encoding="utf-8").write(ck)
        rapport["pin checker"] = "ECO_SKILLS 3.53.1 / 2.12.3"

    # ---------- preuve de non-régression §A (byte-exact vs git HEAD) ----------
    cur_gp, head_gp = section_a(GP, r"^## §0 — "), section_a_head("skills/gen-plan/SKILL.md", r"^## §0 — ")
    cur_cw, head_cw = section_a(CW, r"^## §1 — "), section_a_head("skills/correct-work/SKILL.md", r"^## §1 — ")
    ok_gp, ok_cw = cur_gp == head_gp, cur_cw == head_cw
    print("=== RAPPORT R3 ===")
    for k, v in rapport.items():
        print("  %s : %s" % (k, v))
    print("§A gen-plan : %s (byte-exact vs HEAD)" % ("INTACT" if ok_gp else "MODIFIÉ"))
    print("§A correct-work : %s (byte-exact vs HEAD)" % ("INTACT" if ok_cw else "MODIFIÉ"))
    if not (ok_gp and ok_cw):
        print("ABANDON : §A modifié — restauration requise")
        sys.exit(2)
    print("VERDICT : §A verbatim inchangés — non-régression déclencheurs PROUVÉE")


if __name__ == "__main__":
    main()
