#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""⚙️ CONTEXTE SYSTÈME — Écosystème Knowledge (SHARED v1.7.50)
SKILLS_ROOT = skills/ | KB_PATH = skills/KNOWLEDGE.md | PROFILE = NORMAL
Conventions : kebab-case | semver | #token | {{VARIABLE}} | @historique/ (archive R4)
Règle Zéro : skills auto-contenus, KB source de vérité, dépendances YAML.
Langue : FRANÇAIS exclusif pour les échanges avec le propriétaire (règle d'or n°6 gen-plan — dès le premier mot de toute session ou reprise, aucune dérive).
Règles d'or & lecture SHARED à l'exécution (SHARED §9) : tout élément exécuté lit le §0, ses sections dédiées du PM SHARED (§3/§4/§7) et les règles d'or (résumé §9 — canonique gen-plan §1.5).
Référence canonique skill/agent (SHARED §0/§1.2) : « mon skill X »/« mon agent X » = forme installée skills/X/ à la racine, JAMAIS le PM du corpus @mon-ecosysteme/ (ex-@PM-SKILLS/).
Référence canonique : « mon skill X » = forme installée skills/X/, JAMAIS le PM.
"""

# -*- coding: utf-8 -*-
"""Task 117 — Réapplication post-S3 : restauration du corpus v3.50.0 depuis l'archive
d'intégrité scellée (précédent canonique v3.44.0 — montée perdue au recyclage).

Étapes :
  1. Extraction R4 PRÉALABLE depuis l'état courant (pré-modification) :
     - table §7 du PM-INSTALL v1.10.9 courant → @historique/historiques-par-skill/install-ecosysteme.md
       (verbatim, mention « R4 byte-identité »)
  2. Restauration byte-exact depuis download/mon-ecosysteme_archive.zip (9 entrées scellées v3.50.0) :
     - PROMPT-MAITRE-GEN-PLAN-v3.50.0.md (ajout corpus)
     - PROMPT-MAITRE-INSTALL-ECOSYSTEME.md / PROMPT-MAITRE-SHARED.md / PROMPT-ULTRA-MAITRE-ORCHESTRATION.md
       (écrasement — vérification round-trip SHA)
     - 5 autres entrées : comparaison byte-à-byte, réécriture UNIQUEMENT si divergentes
  3. Archivage R4 du PM v3.49.0 (byte-identité SHA 51a07820… attendue) vers @historique.

Garde anti-perte : toute écriture est précédée d'une vérification SHA ;
round-trip re-lecturé après écriture. Idempotent ×2 (re-jeu sans divergence = no-op).
Codes retour : 0 OK · 1 divergence.
"""
import hashlib
import shutil
import sys
import zipfile
from pathlib import Path

BASE = Path("/home/z/my-project")
ARCHIVE = BASE / "download/mon-ecosysteme_archive.zip"
CORPUS = BASE / "skills/@mon-ecosysteme"
HIST_PM = BASE / "skills/@historique/prompts-maitres/gen-plan"
HIST_HPS = BASE / "skills/@historique/historiques-par-skill"
PMS_SHAS = {
    "PROMPT-MAITRE-CLONE-CHAT-v2.3.2.md": None,
    "PROMPT-MAITRE-CORRECT-WORK-v2.12.2.md": None,
    "PROMPT-MAITRE-INSTALL-ECOSYSTEME.md": None,
    "PROMPT-MAITRE-REFACTOR-GUARD-v1.8.2.md": None,
    "PROMPT-MAITRE-SHARED.md": None,
    "PROMPT-ULTRA-MAITRE-ORCHESTRATION.md": None,
    "README.md": None,
    "SYNC-CONTEXT.md": None,
    "PROMPT-MAITRE-GEN-PLAN-v3.50.0.md": None,
}
sha = lambda b: hashlib.sha256(b).hexdigest()
problemes = []


def ecrire_roundtrip(cible: Path, contenu: bytes, etiquette: str):
    cible.write_bytes(contenu)
    relu = cible.read_bytes()
    if relu != contenu:
        problemes.append(f"ROUND-TRIP {etiquette} : relecture divergente")
    else:
        print(f"  écrit  {etiquette} : {len(contenu)} o, SHA {sha(contenu)[:16]}… — round-trip OK")


# — Étape 1 : extraction R4 préalable (état courant pré-modification) —
pmi_courant = CORPUS / "PROMPT-MAITRE-INSTALL-ECOSYSTEME.md"
txt = pmi_courant.read_text(encoding="utf-8")
if "Version : 1.10.10" in txt:
    print("Étape 1 : corpus déjà restauré (v1.10.10) — extraction R4 sautée (idempotence)")
else:
    t7 = txt.find("## §7")
    if t7 == -1 or "Version : 1.10.9" not in txt[:3000]:
        problemes.append("Étape 1 : ancre §7 ou version 1.10.9 introuvable dans le PM-INSTALL courant")
    else:
        t7f = txt.find("\n---", t7)
        t7f = len(txt) if t7f == -1 else t7f
        bloc7 = txt[t7:t7f].rstrip() + "\n"
        HIST_HPS.mkdir(parents=True, exist_ok=True)
        cible7 = HIST_HPS / "install-ecosysteme.md"
        if not cible7.exists():
            entete = ("# Historique — install-ecosysteme (archive R4 byte-identité)\n\n"
                      "> Table §7 originale du PM-INSTALL (pré-compaction v1.10.10), migrée VERBATIM "
                      "(R4 — une information une source) le 2026-12-05, réapplication Task 117.\n\n")
            ecrire_roundtrip(cible7, (entete + bloc7).encode("utf-8"), "historique §7 install-ecosysteme")
        else:
            print("  historique §7 déjà présent (idempotence)")

# — Étape 2 : restauration byte-exact depuis l'archive scellée —
print("Étape 2 : restauration corpus depuis l'archive scellée")
with zipfile.ZipFile(ARCHIVE) as z:
    noms = [n for n in z.namelist() if not n.endswith("/")]
    if len(noms) != 9:
        problemes.append(f"archive : {len(noms)} entrées, attendu 9")
    for n in noms:
        contenu = z.read(n)
        nom_fichier = Path(n).name
        PMS_SHAS[nom_fichier] = sha(contenu)[:16]
        cible = CORPUS / nom_fichier
        if not cible.exists() or cible.read_bytes() != contenu:
            ecrire_roundtrip(cible, contenu, f"corpus/{nom_fichier}")
        else:
            print(f"  byte-identique corpus/{nom_fichier} — no-op")

# — Étape 3 : archivage R4 du PM v3.49.0 —
print("Étape 3 : archivage R4 du PM v3.49.0")
pm49 = CORPUS / "PROMPT-MAITRE-GEN-PLAN-v3.49.0.md"
pm49_hist = HIST_PM / "PROMPT-MAITRE-GEN-PLAN-v3.49.0.md"
SHA49 = "51a07820fa0aa23e7fb0aba5b27299f76acaa5b3b3f00515bc0850a93c45d28f"
if pm49.exists():
    if sha(pm49.read_bytes()) != SHA49:
        problemes.append("PM v3.49.0 corpus : SHA ≠ 51a07820… (état inattendu)")
    else:
        HIST_PM.mkdir(parents=True, exist_ok=True)
        if not pm49_hist.exists():
            shutil.copy2(pm49, pm49_hist)
            if sha(pm49_hist.read_bytes()) != SHA49:
                problemes.append("PM v3.49.0 archivé : SHA divergent après copie")
            else:
                print("  PM v3.49.0 copié byte-identique vers @historique/prompts-maitres/gen-plan/")
        else:
            print("  PM v3.49.0 déjà archivé (idempotence)")
        pm49.unlink()
        print("  PM v3.49.0 retiré du corpus (retrait sanctionné — session 4, RETRAITS_SANCTIONNES)")
elif sha(pm49_hist.read_bytes()) == SHA49 if pm49_hist.exists() else False:
    print("  déjà traité : PM v3.49.0 absent du corpus et présent en @historique (idempotence)")
else:
    problemes.append("PM v3.49.0 introuvable ni au corpus ni en @historique")

# — Bilan —
print("\n=== BILAN RESTAURATION ===")
for n, s in PMS_SHAS.items():
    print(f"  {n} : {s or 'N/A'}")
if problemes:
    for p in problemes:
        print("PROBLÈME :", p)
    sys.exit(1)
print("VERDICT : RESTAURATION OK (round-trip vérifié, garde anti-perte)")
