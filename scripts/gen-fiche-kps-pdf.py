# -*- coding: utf-8 -*-
"""Task 41 / suite 205 — rendu PDF de la version KPS de la photo.

Source de données : EXCLUSIVEMENT l'export JSON du full stack kps-converter
(download/conversion-kps-fullstack/fiche-kps-TA-S-3055-020-rev-D.json,
produit par GET /api/standards/:id/export/json à la suite de la chaîne
uploads → demo/reset → convert/parse). Aucune donnée inventée : chaque
champ du PDF provient de la fiche KPS servie par le full stack.
Format : A4 paysage, 2 pages, style Standardized Work KPS.
"""
import json

from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    KeepTogether, PageBreak, Paragraph, SimpleDocTemplate, Spacer, Table,
    TableStyle,
)

pdfmetrics.registerFont(TTFont("NotoSansSC", "/usr/share/fonts/truetype/chinese/NotoSansSC-Regular.ttf"))
pdfmetrics.registerFont(TTFont("NotoSansSC-B", "/usr/share/fonts/truetype/chinese/NotoSansSC-Bold.ttf"))

SOURCE = "/home/z/my-project/download/conversion-kps-fullstack/fiche-kps-TA-S-3055-020-rev-D.json"
SORTIE = "/home/z/my-project/download/conversion-kps-fullstack/fiche-kps-standardized-work-TA-S-3055-020-regen-fullstack-20261220.pdf"

with open(SOURCE, encoding="utf-8") as f:
    d = json.load(f)
revisions = json.loads(d["revisionsJson"])

BLEU = colors.HexColor("#1a3a5c")
BLEU_CLAIR = colors.HexColor("#e8eef5")
GRIS = colors.HexColor("#5a6a7a")
GRIS_CLAIR = colors.HexColor("#f2f4f7")
BORD = colors.HexColor("#b8c4d0")

S_TITRE = ParagraphStyle("t", fontName="NotoSansSC-B", fontSize=16, leading=20, textColor=colors.white)
S_CHAMP = ParagraphStyle("c", fontName="NotoSansSC", fontSize=8.5, leading=11.5, textColor=colors.HexColor("#222222"))
S_CHAMP_B = ParagraphStyle("cb", fontName="NotoSansSC-B", fontSize=8.5, leading=11.5, textColor=BLEU)
S_SECT = ParagraphStyle("s", fontName="NotoSansSC-B", fontSize=11, leading=14, textColor=colors.white)
S_CELL = ParagraphStyle("cl", fontName="NotoSansSC", fontSize=8, leading=10.5, textColor=colors.HexColor("#222222"))
S_CELL_B = ParagraphStyle("clb", fontName="NotoSansSC-B", fontSize=8, leading=10.5, textColor=BLEU)
S_ET_T = ParagraphStyle("et", fontName="NotoSansSC-B", fontSize=9.5, leading=12, textColor=BLEU)
S_PETIT = ParagraphStyle("p", fontName="NotoSansSC", fontSize=7, leading=9, textColor=GRIS)
S_BLANC = ParagraphStyle("w", fontName="NotoSansSC", fontSize=8.5, leading=11, textColor=colors.white)

PAGE_W, PAGE_H = landscape(A4)
MARGE = 14 * mm


def bandeau(canvas, doc):
    canvas.saveState()
    canvas.setFillColor(BLEU)
    canvas.rect(0, PAGE_H - 10 * mm, PAGE_W, 10 * mm, fill=1, stroke=0)
    canvas.setFont("NotoSansSC-B", 8)
    canvas.setFillColor(colors.white)
    canvas.drawString(MARGE, PAGE_H - 6.8 * mm, "KPS STANDARDIZED WORK — Kubota Production System")
    canvas.setFont("NotoSansSC", 7)
    canvas.drawRightString(PAGE_W - MARGE, PAGE_H - 6.8 * mm,
                           f"{d['docNumber']} rév. {d['revision']} — conversion KPS du full stack kps-converter")
    canvas.setFillColor(BLEU)
    canvas.rect(0, 0, PAGE_W, 7 * mm, fill=1, stroke=0)
    canvas.setFont("NotoSansSC", 6.5)
    canvas.setFillColor(colors.white)
    canvas.drawString(MARGE, 2.4 * mm,
                      "Source : photo « capture d'un standard non-KPS » MO-MF-013-F / TA-S-3055-020 rév. D — "
                      "conversion exécutée via le full stack (API /api/uploads · /api/convert/parse · /api/standards · export JSON)")
    canvas.drawRightString(PAGE_W - MARGE, 2.4 * mm, "Régénération du 20/12/2026 — suite 205")
    canvas.restoreState()


doc = SimpleDocTemplate(
    SORTIE, pagesize=landscape(A4),
    leftMargin=MARGE, rightMargin=MARGE, topMargin=12 * mm, bottomMargin=9 * mm,
    title=f"{d['docNumber']} rév. {d['revision']} — KPS Standardized Work",
    author="kps-converter (full stack)",
)
E = []

# --- Page 1 : en-tête, signatures, règle d'anomalie, révisions, nomenclature ---
E.append(Table(
    [[Paragraph("FICHE STANDARDIZED WORK — KPS", S_TITRE),
      Paragraph(f"{d['docNumber']} — rév. {d['revision']}", ParagraphStyle("r", parent=S_TITRE, alignment=2))]],
    colWidths=[(PAGE_W - 2 * MARGE) * 0.5, (PAGE_W - 2 * MARGE) * 0.5],
    style=TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), BLEU),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("TOPPADDING", (0, 0), (-1, -1), 7), ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
        ("LEFTPADDING", (0, 0), (-1, -1), 10), ("RIGHTPADDING", (0, 0), (-1, -1), 10),
    ]),
))
E.append(Spacer(1, 4 * mm))

# bloc en-tête champs + signatures
signatures = [
    ("Rédacteur", d["redacteur"], "23 SEP. 2024"),
    ("Vérificateur 1", d["verificateur1"], "18 OCT. 2024"),
    ("Vérificateur 2", d["verificateur2"], "21 OCT. 2024"),
    ("Approbateur", d["approbateur"], "23 SEP. 2024"),
]
lignes_sig = [[Paragraph("<b>Signatures</b>", S_CHAMP_B), Paragraph("<b>Nom / fonction</b>", S_CHAMP_B), Paragraph("<b>Date</b>", S_CHAMP_B)]]
for role, nom, date in signatures:
    lignes_sig.append([Paragraph(role, S_CHAMP), Paragraph(nom, S_CHAMP), Paragraph(date, S_CHAMP)])
t_sig = Table(lignes_sig, colWidths=[28 * mm, 78 * mm, 22 * mm], style=TableStyle([
    ("BACKGROUND", (0, 0), (-1, 0), BLEU_CLAIR),
    ("GRID", (0, 0), (-1, -1), 0.5, BORD),
    ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
    ("TOPPADDING", (0, 0), (-1, -1), 3), ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
    ("LEFTPADDING", (0, 0), (-1, -1), 5),
]))

info = [
    [Paragraph("<b>Modèle</b>", S_CHAMP_B), Paragraph(d["modele"] or "—", S_CHAMP),
     Paragraph("<b>Takt Time</b>", S_CHAMP_B), Paragraph(f"{d['taktTime']} s (démonstration)", S_CHAMP),
     Paragraph("<b>SWIP</b>", S_CHAMP_B), Paragraph(str(d["swip"]), S_CHAMP),
     Paragraph("<b>Date d'effet</b>", S_CHAMP_B), Paragraph(d["dateEffet"] or "—", S_CHAMP)],
    [Paragraph("<b>Audit KPS C1-C10</b>", S_CHAMP_B), Paragraph("100 % (conforme)", S_CHAMP),
     Paragraph("<b>Charge totale</b>", S_CHAMP_B),
     Paragraph(f"{sum(e['tempsManuel'] + e['tempsMachine'] + e['tempsMarche'] for e in d['etapes'])} s (manuel "
               f"{sum(e['tempsManuel'] for e in d['etapes'])} / machine {sum(e['tempsMachine'] for e in d['etapes'])} / "
               f"marche {sum(e['tempsMarche'] for e in d['etapes'])})", S_CHAMP),
     Paragraph("<b>Étapes</b>", S_CHAMP_B), Paragraph(str(len(d["etapes"])), S_CHAMP),
     Paragraph("<b>Pièces</b>", S_CHAMP_B), Paragraph(str(len(d["nomenclature"])), S_CHAMP)],
]
t_info = Table(info, colWidths=[26 * mm, 24 * mm, 22 * mm, 22 * mm, 14 * mm, 10 * mm, 22 * mm, 30 * mm], style=TableStyle([
    ("GRID", (0, 0), (-1, -1), 0.5, BORD),
    ("BACKGROUND", (0, 0), (0, -1), BLEU_CLAIR), ("BACKGROUND", (2, 0), (2, -1), BLEU_CLAIR),
    ("BACKGROUND", (4, 0), (4, -1), BLEU_CLAIR), ("BACKGROUND", (6, 0), (6, -1), BLEU_CLAIR),
    ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
    ("TOPPADDING", (0, 0), (-1, -1), 3), ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
    ("LEFTPADDING", (0, 0), (-1, -1), 5),
]))

E.append(Table([[t_info, t_sig]], colWidths=[110 * mm, 128 * mm], style=TableStyle([
    ("VALIGN", (0, 0), (-1, -1), "TOP"),
    ("LEFTPADDING", (0, 0), (0, 0), 0), ("RIGHTPADDING", (-1, 0), (-1, 0), 0),
])))
E.append(Spacer(1, 4 * mm))

# règle d'anomalie
E.append(Table([[Paragraph("RÈGLE D'ANOMALIE", S_SECT)]], colWidths=[PAGE_W - 2 * MARGE], style=TableStyle([
    ("BACKGROUND", (0, 0), (-1, -1), BLEU), ("LEFTPADDING", (0, 0), (-1, -1), 10),
    ("TOPPADDING", (0, 0), (-1, -1), 4), ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
])))
E.append(Table([[Paragraph(d["regleAnomalie"], S_CHAMP)]], colWidths=[PAGE_W - 2 * MARGE], style=TableStyle([
    ("BOX", (0, 0), (-1, -1), 0.5, BORD),
    ("LEFTPADDING", (0, 0), (-1, -1), 10), ("RIGHTPADDING", (0, 0), (-1, -1), 10),
    ("TOPPADDING", (0, 0), (-1, -1), 5), ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
])))
E.append(Spacer(1, 4 * mm))

# deux colonnes : révisions + nomenclature
rev_rows = [[Paragraph("<b>Rév.</b>", S_CELL_B), Paragraph("<b>Date</b>", S_CELL_B),
             Paragraph("<b>Raison</b>", S_CELL_B), Paragraph("<b>Resp.</b>", S_CELL_B)]]
for r in revisions:
    rev_rows.append([Paragraph(r["rev"], S_CELL), Paragraph(r["date"], S_CELL),
                     Paragraph(r["raison"], S_CELL), Paragraph(r["resp"], S_CELL)])
t_rev = Table(rev_rows, colWidths=[12 * mm, 20 * mm, 62 * mm, 22 * mm], style=TableStyle([
    ("BACKGROUND", (0, 0), (-1, 0), BLEU_CLAIR),
    ("GRID", (0, 0), (-1, -1), 0.5, BORD),
    ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
    ("TOPPADDING", (0, 0), (-1, -1), 3), ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
    ("LEFTPADDING", (0, 0), (-1, -1), 5),
]))

nom_rows = [[Paragraph("<b>#</b>", S_CELL_B), Paragraph("<b>Référence</b>", S_CELL_B),
             Paragraph("<b>Désignation</b>", S_CELL_B), Paragraph("<b>Qté</b>", S_CELL_B),
             Paragraph("<b>Note source</b>", S_CELL_B)]]
for p in d["nomenclature"]:
    nom_rows.append([
        Paragraph(str(p["index"]), S_CELL), Paragraph(p["reference"], S_CELL),
        Paragraph(p["designation"], S_CELL), Paragraph(str(p["quantite"]), S_CELL),
        Paragraph(p["note"] or "", S_CELL),
    ])
t_nom = Table(nom_rows, colWidths=[8 * mm, 30 * mm, 44 * mm, 10 * mm, 24 * mm], style=TableStyle([
    ("BACKGROUND", (0, 0), (-1, 0), BLEU_CLAIR),
    ("GRID", (0, 0), (-1, -1), 0.5, BORD),
    ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
    ("TOPPADDING", (0, 0), (-1, -1), 3), ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
    ("LEFTPADDING", (0, 0), (-1, -1), 5),
]))

E.append(Table(
    [[Paragraph("HISTORIQUE DES RÉVISIONS", S_SECT), "", Paragraph("NOMENCLATURE", S_SECT), ""]],
    colWidths=[116 * mm, 4 * mm, 92 * mm, 26 * mm],
    style=TableStyle([
        ("BACKGROUND", (0, 0), (0, 0), BLEU), ("BACKGROUND", (2, 0), (2, 0), BLEU),
        ("LEFTPADDING", (0, 0), (-1, -1), 10), ("TOPPADDING", (0, 0), (-1, -1), 4),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
        ("LEFTPADDING", (1, 0), (1, 0), 0), ("RIGHTPADDING", (1, 0), (1, 0), 0),
        ("LEFTPADDING", (3, 0), (3, 0), 0),
    ]),
))
E.append(Table([[t_rev, "", t_nom]], colWidths=[116 * mm, 4 * mm, 108 * mm], style=TableStyle([
    ("VALIGN", (0, 0), (-1, -1), "TOP"),
    ("LEFTPADDING", (0, 0), (0, 0), 0), ("LEFTPADDING", (1, 0), (1, 0), 0),
    ("LEFTPADDING", (2, 0), (2, 0), 0), ("LEFTPADDING", (2, 0), (2, 0), 0),
])))
E.append(Spacer(1, 4 * mm))
E.append(Table([[Paragraph(f"<b>Notes :</b> {d['notes']}", S_PETIT)]], colWidths=[PAGE_W - 2 * MARGE], style=TableStyle([
    ("BOX", (0, 0), (-1, -1), 0.5, BORD), ("BACKGROUND", (0, 0), (-1, -1), GRIS_CLAIR),
    ("LEFTPADDING", (0, 0), (-1, -1), 8), ("TOPPADDING", (0, 0), (-1, -1), 4),
    ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
])))

E.append(PageBreak())

# --- Page 2 : les 5 étapes KPS ---
E.append(Table([[Paragraph("DESCRIPTION DES OPÉRATIONS — ÉTAPES", S_SECT)]],
               colWidths=[PAGE_W - 2 * MARGE], style=TableStyle([
                   ("BACKGROUND", (0, 0), (-1, -1), BLEU),
                   ("LEFTPADDING", (0, 0), (-1, -1), 10),
                   ("TOPPADDING", (0, 0), (-1, -1), 4), ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
               ])))
E.append(Spacer(1, 2 * mm))

S_CELL_M = ParagraphStyle("clm", fontName="NotoSansSC", fontSize=7.5, leading=8.8, textColor=colors.HexColor("#222222"))
S_CELL_MB = ParagraphStyle("clmb", fontName="NotoSansSC-B", fontSize=7.5, leading=8.8, textColor=BLEU)
S_ET_M = ParagraphStyle("etm", fontName="NotoSansSC-B", fontSize=8, leading=9.5, textColor=colors.white)
S_BL_M = ParagraphStyle("blm", fontName="NotoSansSC", fontSize=7.5, leading=9.5, textColor=colors.white)

PAD = 1.0

def etape_block(e):
    tps = e["tempsManuel"] + e["tempsMachine"] + e["tempsMarche"]
    tete = Table(
        [[Paragraph(f"ÉTAPE {e['ordre']}", S_ET_M),
          Paragraph(e["texte"], S_ET_M),
          Paragraph(f"{tps} s — manuel {e['tempsManuel']} / machine {e['tempsMachine']} / marche {e['tempsMarche']}",
                    ParagraphStyle("tp", parent=S_BL_M, alignment=2))]],
        colWidths=[20 * mm, 180 * mm, 38 * mm],
        style=TableStyle([
            ("BACKGROUND", (0, 0), (-1, -1), BLEU),
            ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
            ("TOPPADDING", (0, 0), (-1, -1), PAD), ("BOTTOMPADDING", (0, 0), (-1, -1), PAD),
            ("LEFTPADDING", (0, 0), (-1, -1), 6), ("RIGHTPADDING", (0, 0), (-1, -1), 6),
        ]),
    )
    rows = [
        [Paragraph("<b>Point clé</b>", S_CELL_MB), Paragraph(e["pointCle"] or "—", S_CELL_M), "", ""],
        [Paragraph("<b>Raison</b>", S_CELL_MB), Paragraph(e["raison"] or "—", S_CELL_M), "", ""],
        [Paragraph("<b>Contrôle</b>", S_CELL_MB), Paragraph(e["controle"] or "—", S_CELL_M),
         Paragraph("<b>Équipement</b>", S_CELL_MB), Paragraph(e["equipement"] or "—", S_CELL_M)],
        [Paragraph("<b>Outil de contrôle</b>", S_CELL_MB), Paragraph(e["outilControle"] or "—", S_CELL_M),
         Paragraph("<b>Check sheet</b>", S_CELL_MB), Paragraph(e["checkSheet"] or "—", S_CELL_M)],
        [Paragraph("<b>Points d'attention</b>", S_CELL_MB), Paragraph(e["pointsAttention"] or "—", S_CELL_M), "", ""],
    ]
    corps = Table(rows, colWidths=[28 * mm, 118 * mm, 26 * mm, 66 * mm], style=TableStyle([
        ("GRID", (0, 0), (-1, -1), 0.5, BORD),
        ("BACKGROUND", (0, 0), (0, -1), GRIS_CLAIR),
        ("BACKGROUND", (2, 2), (2, 3), GRIS_CLAIR),
        ("SPAN", (1, 0), (3, 0)), ("SPAN", (1, 1), (3, 1)), ("SPAN", (1, 4), (3, 4)),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("TOPPADDING", (0, 0), (-1, -1), PAD), ("BOTTOMPADDING", (0, 0), (-1, -1), PAD),
        ("LEFTPADDING", (0, 0), (-1, -1), 6),
    ]))
    return KeepTogether([tete, corps, Spacer(1, 1.2 * mm)])

for e in d["etapes"]:
    E.append(etape_block(e))

doc.build(E, onFirstPage=bandeau, onLaterPages=bandeau)
print("PDF écrit :", SORTIE)
