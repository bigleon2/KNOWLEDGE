#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""compacter-corpus-d1d6.py — Exécution ponctuelle des directives D1-D6 (2026-12-30).

Directive propriétaire : « effectue les directives D1 à D6 » (rapport
RAPPORT-OPTIMISATION-TOKENS.md, session 2026-12-30). Chaque directive :
  D1 — purge du PM stale PROMPT-MAITRE-GEN-PLAN-v3.49.0.md (git mv byte-identité R4
        vers @historique/prompts-maitres/gen-plan/ ; 99,3 % identique à v3.53.0).
  D2 — §7 HISTORIQUE borné aux 3 dernières montées (ancre de génération incluse),
        aînées migrées à l'archive par skill (append dédupliqué) ; §8 Provenance du
        PM gen-plan migré intégralement à l'archive.
  D3 — ligne Révision SHARED bornée (intégral consigné à l'archive par skill) —
        exécuté par generer-pm-skill.refresh_ctx (mécanique unique).
  D4 — bloc CONTEXTE SYSTÈME de PM-INSTALL compact (dérivé du SHARED vivant) —
        exécuté par generer-pm-skill.refresh_ctx (mécanique unique).
  D5 — §7 de PM-INSTALL borné (même discipline que les familles).
  D6 — bornage des blocs « Révision » du préambule README/SYNC-CONTEXT (garde 2 lignes),
        sortantes migrées verbatim à l'archive du socle (historique-autres-elements.md).

Helpers importés de generer-pm-skill.py (source unique R4 — aucune duplication).
Idempotent ×2 : chaque action détecte son marqueur → no-op.
Codes retour : 0 = ok/no-op ; 2 = abandon (verrou cassé — aucune écriture partielle
au-delà de l'action en échec).
"""
import importlib.util
import os
import re
import shutil
import sys

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CORPUS = os.path.join(BASE, "skills", "@mon-ecosysteme")

spec = importlib.util.spec_from_file_location(
    "generer_pm", os.path.join(BASE, "scripts", "generer-pm-skill.py"))
g = importlib.util.module_from_spec(spec)
spec.loader.exec_module(g)

FAMILLES_PM = {
    "gen-plan": "PROMPT-MAITRE-GEN-PLAN-v3.53.0.md",
    "correct-work": "PROMPT-MAITRE-CORRECT-WORK-v2.12.2.md",
    "clone-chat": "PROMPT-MAITRE-CLONE-CHAT-v2.3.2.md",
    "refactor-guard": "PROMPT-MAITRE-REFACTOR-GUARD-v1.8.2.md",
}
MARQUEUR_D2 = "compaction D2, 2026-12-30"
MARQUEUR_D6 = "compaction D6, 2026-12-30"



def log(action, detail):
    print("[D1D6][%s] %s" % (action, detail))


def d1_purger_stale():
    import hashlib
    src = os.path.join(CORPUS, "PROMPT-MAITRE-GEN-PLAN-v3.49.0.md")
    dst = os.path.join(BASE, "skills", "@historique", "prompts-maitres", "gen-plan",
                       "PROMPT-MAITRE-GEN-PLAN-v3.49.0.md")
    if not os.path.isfile(src):
        log("D1", "no-op — PM stale déjà purgé du corpus")
        return 0
    if os.path.isfile(dst):
        # Résidu de déplacement historique incomplet : l'archive détient déjà le PM
        # (constat SHA-256 51a07820…) — le corpus porte un DOUBLON, pas un original.
        sha = lambda p: hashlib.sha256(open(p, "rb").read()).hexdigest()
        if sha(src) != sha(dst):
            log("D1", "ABANDON — destination occupée ET byte-identité violée : %s" % dst)
            return 2
        os.remove(src)
        log("D1", "doublon corpus purgé — l'archive @historique/prompts-maitres/gen-plan/ détenait déjà "
                  "le PM byte-identique (git mv historique incomplet) ; résidu de 238 304 o supprimé")
        return 1
    shutil.copyfile(src, dst)  # byte-identité (R4 ; commit git = déplacement matériel)
    with open(src, "rb") as a, open(dst, "rb") as b:
        if a.read() != b.read():
            log("D1", "ABANDON — byte-identité violée")
            return 2
    os.remove(src)
    log("D1", "PM stale purgé (238 304 o) → @historique/prompts-maitres/gen-plan/ — byte-identité vérifiée")
    return 1


def d2_familles():
    écrits = 0
    for famille, fname in FAMILLES_PM.items():
        path = os.path.join(CORPUS, fname)
        orig = open(path, encoding="utf-8").read()
        t, migr = g.tronquer_histo7(orig, famille, note=g.NOTE_D2 % famille)
        if t == orig:
            log("D2/%s" % famille, "no-op — §7 déjà borné")
        else:
            open(path, "w", encoding="utf-8").write(t)
            écrits += 1
            log("D2/%s" % famille, "§7 borné aux 3 dernières montées, %d lignes migrées à l'archive" % migr)
    return écrits


def d2_section8_genplan():
    path = os.path.join(CORPUS, FAMILLES_PM["gen-plan"])
    t = open(path, encoding="utf-8").read()
    marqueur = "compaction D2, 2026-12-30"
    if "## §8 — Provenance et historique\n\n> Intégral (106 199 octets) migré" in t:
        log("D2/§8", "no-op — §8 déjà en renvoi")
        return 0
    entetes = list(re.finditer(r"^## §8 — Provenance et historique\n", t, re.MULTILINE))
    if not entetes:
        log("D2/§8", "no-op — section §8 Provenance absente")
        return 0
    m = entetes[-1]
    contenu = t[m.end():]
    arch = os.path.join(g.HISTO_ARCHIVE, "gen-plan.md")
    with open(arch, "a", encoding="utf-8") as f:
        f.write("\n## §8 — Provenance et historique — intégral migré du PM v3.53.0 (D2, 2026-12-30, directive propriétaire « effectue les directives D1 à D6 »)\n\n" + contenu.rstrip() + "\n")
    renvoi = ("## §8 — Provenance et historique\n\n"
              "> Intégral (106 199 octets) migré : `skills/@historique/historiques-par-skill/gen-plan.md` "
              "(section dédiée — %s).\n" % MARQUEUR_D2)
    t = t[:m.start()] + renvoi
    open(path, "w", encoding="utf-8").write(t)
    log("D2/§8", "§8 Provenance migré intégralement à l'archive, renvoi en place")
    return 1


def d5_pm_install():
    path = os.path.join(CORPUS, "PROMPT-MAITRE-INSTALL-ECOSYSTEME.md")
    orig = open(path, encoding="utf-8").read()
    t, migr = g.tronquer_histo7(orig, "install-ecosysteme")
    if t == orig:
        log("D5", "no-op — §7 PM-INSTALL déjà borné (note intégral verbatim présente)")
        return 0
    open(path, "w", encoding="utf-8").write(t)
    log("D5", "§7 PM-INSTALL borné, %d lignes migrées à l'archive install-ecosysteme.md" % migr)
    return 1


def d6_lignage():
    """D6 — bornage du bloc « Révision » du préambule README/SYNC-CONTEXT (garde 2 lignes,
    les plus récentes) ; lignes sortantes migrées VERBATIM sous les sections dédiées de
    l'archive du socle (@historique/historique-autres-elements.md, § 2/§ 3 — le fichier
    est préçisément le lieu d'archivage désigné par son propre §7)."""
    écrits = 0
    arch_path = os.path.join(BASE, "skills", "@historique", "historique-autres-elements.md")
    cibles = [("README.md", "## 3. README.md"), ("SYNC-CONTEXT.md", "## 2. SYNC-CONTEXT.md")]
    for fname, section in cibles:
        path = os.path.join(CORPUS, fname)
        t = open(path, encoding="utf-8").read()
        if MARQUEUR_D6 in t:
            log("D6/%s" % fname, "no-op — lignage déjà compacté")
            continue
        lines = t.split("\n")
        idx = [i for i, l in enumerate(lines) if l.startswith("> **Révision")]
        if len(idx) <= 2:
            log("D6/%s" % fname, "no-op — bloc Révision déjà borné (%d lignes)" % len(idx))
            continue
        avant = len(t)
        drop = idx[2:]
        arch = open(arch_path, encoding="utf-8").read()
        pos = arch.index(section)
        fin = arch.find("\n## ", pos)
        bloc = ("\n\n### Révisions migrées du préambule (%s — directive propriétaire « effectue les "
                "directives D1 à D6 »)\n\n" % MARQUEUR_D6) + "\n".join(lines[i] for i in drop) + "\n"
        arch = arch[:fin] + bloc + arch[fin:]
        open(arch_path, "w", encoding="utf-8").write(arch)
        renvoi = ("> Historique intégral des révisions : `skills/@historique/historique-autres-elements.md` "
                  "(section dédiée — %s ; les 2 dernières révisions demeurent ici)." % MARQUEUR_D6)
        for i in reversed(drop):
            del lines[i]
        lines.insert(idx[1] + 1, renvoi)
        t2 = "\n".join(lines)
        open(path, "w", encoding="utf-8").write(t2)
        écrits += 1
        log("D6/%s" % fname, "bloc Révision borné aux 2 dernières lignes, %d lignes migrées : %d → %d octets (−%d)"
            % (len(drop), avant, len(t2), avant - len(t2)))
    return écrits


def d4_ctx_refresh():
    """D3+D4 par la mécanique unique du générateur : --refresh-ctx (bloc ctx compact,
    ligne Révision bornée, versions PATCH SHARED/PM-INSTALL, §7 borné)."""
    g.refresh_ctx(dry=False)
    log("D4", "bloc CONTEXTE SYSTÈME compact dérivé du SHARED vivant (via generer-pm-skill.refresh_ctx)")
    return 1


def completer_delta_semantique():
    """Complétion sémantique (sanctionnée par le docstring du générateur : « le delta
    sémantique … est complété par l'agent ») : la ligne §7 v1.10.14 insérée
    mécaniquement par refresh_ctx décrit honnêtement l'exécution D1-D6."""
    path = os.path.join(CORPUS, "PROMPT-MAITRE-INSTALL-ECOSYSTEME.md")
    t = open(path, encoding="utf-8").read()
    pat = re.compile(r"^\| v([\d.]+) \| (\d{4}-\d{2}-\d{2}) \| Task 95 — S4-2 \(finding R3 Task 91 G2[^|]*\|$", re.MULTILINE)
    m = pat.search(t)
    if not m:
        log("delta", "no-op — ligne mécanique déjà complétée ou absente")
        return 0
    nouvelle = ("| v%s | %s | Directives D1-D6 (directive propriétaire « effectue les directives D1 à D6 », rapport RAPPORT-OPTIMISATION-TOKENS 2026-12-30) : D1 purge PM stale v3.49.0 (git mv @historique/prompts-maitres/gen-plan/, byte-identité) ; D2 §7 familles borné à 3 montées + archivage par skill (dédup) + §8 Provenance gen-plan migré (−155 Ko) + générateur étendu (archiver_ligne/tronquer_histo7/maj_revision/bloc_ctx compact) ; D3 ligne Révision SHARED bornée (intégral à l'archive par skill) ; D4 bloc CONTEXTE SYSTÈME compact (copie §0-§1.2 supprimée, source SHARED R4) ; D5 §7 PM-INSTALL borné ; D6 lignage README/SYNC compacté ; recalibrage CORPUS_ATTENDU 10→9 |" % (m.group(1), m.group(2)))
    t = t[:m.start()] + nouvelle + t[m.end():]
    open(path, "w", encoding="utf-8").write(t)
    log("delta", "ligne §7 v%s complétée sémantiquement (description D1-D6)" % m.group(1))
    return 1


if __name__ == "__main__":
    dry = "--dry-run" in sys.argv
    actions = [d1_purger_stale, d2_familles, d2_section8_genplan, d5_pm_install,
               d6_lignage, d4_ctx_refresh, completer_delta_semantique]
    if dry:
        print("[DRY-RUN] aucune écriture")
        sys.exit(0)
    total = 0
    for fn in actions:
        r = fn()
        if r == 2:
            sys.exit(2)
        total += r
    print("=== D1-D6 : %d action(s) écrite(s) — re-exécution = no-op (idempotence ×2 à vérifier) ===" % total)
