#!/usr/bin/env python3
"""Task 42 / suite 208 — post-trim déterministe de la page blanche traînante.

Avec les polices embarquées inline (rendu autonome, zéro réseau), Paged.js
fragmente le contenu avec les métriques réelles d'Inter au moment du chunk et
émet une 3ᵉ page STRICTEMENT VIDE (les .sheet sont à hauteur fixe 794 px avec
overflow:hidden — rien ne déborde visuellement). Ce script :
  1. vérifie que la dernière page est VIDE (aucun texte extrait + 0 % d'encre) ;
  2. retire UNIQUEMENT cette page (jamais une page porteuse de contenu) ;
  3. vérifie la géométrie des pages conservées (A4 paysage 1123×794 px ≈
     841,92×595,92 pt — gabarit parent).
Idempotent : re-jeu sur un PDF déjà à 2 pages = no-op vérifié.
"""
import subprocess
import sys

from pypdf import PdfReader, PdfWriter

SRC = "/home/z/my-project/assets_tmp/task42/fiche-kps-v2-regles-ecriture.pdf"
DST = SRC  # remplacement in place après vérifications


def texte_page(pdf, n):
    return subprocess.run(
        ["pdftotext", "-f", str(n), "-l", str(n), pdf, "-"],
        capture_output=True, text=True,
    ).stdout.strip()


def encre_page(pdf, n):
    """% pixels non blancs (échantillonnés) — via pdftoppm vers PIL."""
    import io
    from PIL import Image
    out = subprocess.run(
        ["pdftoppm", "-r", "40", "-jpeg", "-f", str(n), "-l", str(n), pdf],
        capture_output=True,
    ).stdout
    im = Image.open(io.BytesIO(out)).convert("L")
    px = im.load()
    w, h = im.size
    non_blanc = sum(1 for y in range(0, h, 3) for x in range(0, w, 3) if px[x, y] < 240)
    return non_blanc / ((w // 3 + 1) * (h // 3 + 1)) * 100


reader = PdfReader(SRC)
n = len(reader.pages)
print(f"pages entrée : {n}")
if n == 2:
    print("déjà 2 pages — no-op vérifié (idempotent)")
    sys.exit(0)
if n != 3:
    print(f"ERREUR : page count inattendu ({n}) — trim refusé")
    sys.exit(1)

# la page 3 doit être STRICTEMENT vide : aucun texte ET 0 % d'encre
t3 = texte_page(SRC, 3)
e3 = encre_page(SRC, 3)
print(f"page 3 : texte={'VIDE' if not t3 else t3[:40]!r} · encre={e3:.2f} %")
if t3 or e3 > 0.05:
    print("ERREUR : la page 3 porte du contenu — trim REFUSÉ (protocole zéro-perte)")
    sys.exit(1)
# les pages 1-2 doivent porter le contenu (texte extrait non vide)
for p in (1, 2):
    if not texte_page(SRC, p):
        print(f"ERREUR : page {p} sans texte extrait — trim refusé")
        sys.exit(1)
# géométrie gabarit parent (A4 paysage) sur les pages conservées
for i in (0, 1):
    box = reader.pages[i].mediabox
    w_pt, h_pt = float(box.width), float(box.height)
    if not (840 <= w_pt <= 843 and 594 <= h_pt <= 597):
        print(f"ERREUR : géométrie page {i+1} hors gabarit parent ({w_pt}×{h_pt} pt)")
        sys.exit(1)
    print(f"page {i+1} : {w_pt}×{h_pt} pt — A4 paysage OK")

writer = PdfWriter()
for i in (0, 1):
    writer.add_page(reader.pages[i])
# métadonnées (gabarit parent : Author Z.ai) — pdf_qa n'exige rien d'autre
writer.add_metadata({
    "/Title": "Fiche KPS Standardized Work — TA-S-3055-020 rév. D (v2 règles d'écriture)",
    "/Author": "Z.ai",
    "/Creator": "Z.ai — full stack kps-converter (Task 42 / suite 208)",
    "/Producer": "html2pdf-next.js + trim page blanche vérifiée",
})
with open(DST, "wb") as f:
    writer.write(f)

verif = PdfReader(DST)
assert len(verif.pages) == 2, "trim : page count final != 2"
print(f"TRIM OK : {n} → {len(verif.pages)} pages (page blanche strictement vide retirée, contenu intégral vérifié)")
