#!/usr/bin/env python3
"""Archive ZIP des clones produits au tour 220 (suite 220) par les deux commandes clone-chat.

Structure — un dossier par commande :
  clone-chat-ALL/     -> 4 clones thématiques delta 20261213 + index 20261213
                         + 3 clones hérités byte-stables 20261129 (thèmes clôturés)
  clone-chat-projet/  -> clone complet 18e génération (coupe suite 219)

Nom du ZIP : clone-chat-suite220-web-220878ed-20261213.zip
Sorties    : download/ hôte + KNOWLEDGE-repo/download/ (commis puis poussé).
"""

# ⚙️ CONTEXTE SYSTÈME — Écosystème Knowledge (SHARED v1.7.50)
# SKILLS_ROOT = skills/ | KB_PATH = skills/KNOWLEDGE.md | PROFILE = NORMAL
# Conventions : kebab-case | semver | #token | {{VARIABLE}} | @historique/ (archive R4)
# Règle Zéro : skills auto-contenus, KB source de vérité, dépendances YAML.
# Langue : FRANÇAIS exclusif pour les échanges avec le propriétaire (règle d'or n°6 gen-plan — dès le premier mot de toute session ou reprise, aucune dérive).
# Règles d'or & lecture SHARED à l'exécution (SHARED §9) : tout élément exécuté lit le §0, ses sections dédiées du PM SHARED (§3/§4/§7) et les règles d'or (résumé §9 — canonique gen-plan §1.5).
# Référence canonique skill/agent (SHARED §0/§1.2) : « mon skill X »/« mon agent X » = forme installée skills/X/ à la racine, JAMAIS le PM du corpus @mon-ecosysteme/ (ex-@PM-SKILLS/).

import hashlib
import shutil
import zipfile
from pathlib import Path

REPO = Path("/home/z/my-project/KNOWLEDGE-repo")
HOST_DL = Path("/home/z/my-project/download")
ZIP_NAME = "clone-chat-suite220-web-220878ed-20261213.zip"

# Contenu par commande : (nom interne, chemin source)
ALL_FILES = [
    # delta 20261213 (produits au tour 220 — dépôt)
    ("clone-session-web-220878ed-clone-theme-installation-ecosysteme-20261213.md", REPO / "download" / "clone-session-web-220878ed-clone-theme-installation-ecosysteme-20261213.md"),
    ("clone-session-web-220878ed-clone-theme-gen-plan-optimisation-20261213.md", REPO / "download" / "clone-session-web-220878ed-clone-theme-gen-plan-optimisation-20261213.md"),
    ("clone-session-web-220878ed-clone-theme-git-pendances-20261213.md", REPO / "download" / "clone-session-web-220878ed-clone-theme-git-pendances-20261213.md"),
    ("clone-session-web-220878ed-clone-theme-clone-chat-archivage-20261213.md", REPO / "download" / "clone-session-web-220878ed-clone-theme-clone-chat-archivage-20261213.md"),
    ("clone-session-web-220878ed-clone-themes-index-20261213.md", REPO / "download" / "clone-session-web-220878ed-clone-themes-index-20261213.md"),
    # hérités byte-stables 20261129 (thèmes CLÔTURés — copie hôte, référencés par l'index)
    ("clone-session-web-220878ed-clone-theme-kps-conversion-20261129.md", HOST_DL / "clone-session-web-220878ed-clone-theme-kps-conversion-20261129.md"),
    ("clone-session-web-220878ed-clone-theme-ecosysteme-gif-photo-20261129.md", HOST_DL / "clone-session-web-220878ed-clone-theme-ecosysteme-gif-photo-20261129.md"),
    ("clone-session-web-220878ed-clone-theme-caches-semantiques-20261129.md", HOST_DL / "clone-session-web-220878ed-clone-theme-caches-semantiques-20261129.md"),
]
PROJET_FILES = [
    ("clone-session-web-220878ed-20261213-suite219-archive-complete.md", REPO / "download" / "clone-session-web-220878ed-20261213-suite219-archive-complete.md"),
]


def main() -> int:
    missing = [str(p) for _, p in ALL_FILES + PROJET_FILES if not p.is_file()]
    if missing:
        print("FICHIERS MANQUANTS :", missing)
        return 1
    zip_repo = REPO / "download" / ZIP_NAME
    with zipfile.ZipFile(zip_repo, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as zf:
        for name, src in ALL_FILES:
            zf.write(src, arcname=f"clone-chat-ALL/{name}")
        for name, src in PROJET_FILES:
            zf.write(src, arcname=f"clone-chat-projet/{name}")
    # copie hôte (livrable utilisateur)
    shutil.copy2(zip_repo, HOST_DL / ZIP_NAME)
    # vérification : entrées + intégrité + tailles + empreinte
    with zipfile.ZipFile(zip_repo) as zf:
        bad = zf.testzip()
        names = zf.namelist()
    print("ENTREES:", len(names))
    for n in names:
        print("  ", n)
    print("TESTZIP (None = integre):", bad)
    h = hashlib.sha256(zip_repo.read_bytes()).hexdigest()
    print("TAILLE:", zip_repo.stat().st_size, "octets")
    print("SHA256:", h)
    return 0 if bad is None and len(names) == 9 else 2


if __name__ == "__main__":
    raise SystemExit(main())
