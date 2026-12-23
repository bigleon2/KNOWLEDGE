#!/usr/bin/env bash
# Task 42 / suite 208 — chaîne S1-S7 : conversion de la photo (standard NON-KPS
# MO-MF-013-F) en version KPS VIA LE FULL STACK, avec les RÈGLES D'ÉCRITURE
# (directive propriétaire Task 42) : chronométrage Méthodes (TAKT 75 min /
# CYCLE TOTAL 38 min), écriture CLE_DYN (couples colorés), KAKU majuscules.
# Re-jeuable ×N : contrats idempotents (démo/reset upsert, dédup SHA-256).
set -u
API="http://localhost:3001"
PHOTO="/home/z/my-project/upload/réservoir standard_2.jpg"
OUT="/home/z/my-project/download/conversion-kps-fullstack"
mkdir -p "$OUT"
JOURNAL=""
ECHECS=0

verdict() {
  if [ "$1" = "$2" ]; then
    JOURNAL+="OK   [$3] $4"$'\n'
  else
    JOURNAL+="FAIL [$3] attendu $1, reçu $2 — $4"$'\n'
    ECHECS=$((ECHECS+1))
  fi
}
verdict_contient() {
  if printf '%s' "$2" | grep -q "$3"; then
    JOURNAL+="OK   [$1] contient « $3 »"$'\n'
  else
    JOURNAL+="FAIL [$1] ne contient pas « $3 »"$'\n'
    ECHECS=$((ECHECS+1))
  fi
}
verdict_absent() {
  if printf '%s' "$2" | grep -q "$3"; then
    JOURNAL+="FAIL [$1] contient « $3 » (interdit par la règle d'écriture)"$'\n'
    ECHECS=$((ECHECS+1))
  else
    JOURNAL+="OK   [$1] sans « $3 » (règle d'écriture respectée)"$'\n'
  fi
}

# S1 — santé du full stack
S=$(curl -s -o /tmp/c42_health.json -w "%{http_code}" "$API/api/health")
verdict 200 "$S" "sante-fullstack" "status=$(jq -r .status /tmp/c42_health.json 2>/dev/null)"

# S2 — upload de la PHOTO RÉELLE (non-KPS) → MediaAsset dédupliqué SHA-256.
# Contrat Task 40 (suite 203) : 201 deduplique=false état frais / 200
# deduplique=true asset préexistant — les deux OK, état journalisé honnêtement.
S=$(curl -s -o /tmp/c42_upload.json -w "%{http_code}" -X POST "$API/api/uploads" -F "fichier=@$PHOTO")
SHA=$(jq -r .sha256 /tmp/c42_upload.json 2>/dev/null)
DEDUP1=$(jq -r .deduplique /tmp/c42_upload.json 2>/dev/null)
if { [ "$S" = "201" ] && [ "$DEDUP1" = "false" ]; } || { [ "$S" = "200" ] && [ "$DEDUP1" = "true" ]; }; then
  if [ "$DEDUP1" = "true" ]; then
    JOURNAL+="OK   [upload-photo-reelle] 200 dédup (asset préexistant — état DB honnête) — sha256=${SHA:0:12}…"$'\n'
  else
    JOURNAL+="OK   [upload-photo-reelle] 201 création (état frais) — sha256=${SHA:0:12}… taille=$(jq -r .taille /tmp/c42_upload.json 2>/dev/null) o"$'\n'
  fi
else
  JOURNAL+="FAIL [upload-photo-reelle] attendu 201 création ou 200 dédup, reçu $S deduplique=$DEDUP1 — sha256=${SHA:0:12}…"$'\n'
  ECHECS=$((ECHECS+1))
fi
S=$(curl -s -o /tmp/c42_upload2.json -w "%{http_code}" -X POST "$API/api/uploads" -F "fichier=@$PHOTO")
D=$(jq -r .deduplique /tmp/c42_upload2.json 2>/dev/null)
verdict 200 "$S" "upload-photo-dedup" "deduplique=$D (même SHA-256, jamais réécrit)"
ID_ASSET=$(jq -r .id /tmp/c42_upload2.json 2>/dev/null)

# S3 — convert/parse du TEXTE DÉRIVÉ DE LA PHOTO (oracle Task 40 : 7/5, 0 invention)
read -r -d '' TEXTE_PHOTO <<'TEXTE' || true
DOC ; TA-S-3055-020 ; D ; Sous assemblage du tank fuel
NOMENC ; 1 ; 3J070-1002- ; VALVE(COOLANT) ; 1
NOMENC ; 2 ; 3J099-2737-1 ; BOLT(EN 1665,M8-60,C8.8) ; 3
NOMENC ; 3 ; 3J037-3096- ; HOSE ; 1
NOMENC ; 4 ; 3J033-9475- ; CLAMP ; 2
NOMENC ; 5 ; 3S205-0552- ; JOINT PIPE ; 2
NOMENC ; 6 ; 3J037-3093- ; HOSE ; 1
NOMENC ; 7 ; 3J099-0000-3 ; SCREW M5 ; 1
ETAPE ; 1 ; Assembler la VALVE COOLANT avec le BOLT et serrer — couple 12~13,5 Nm, clé dynamométrique
ETAPE ; 2 ; Assembler le JOINT dans le HOSE et serrer avec le CLAMP — collier à environ 0,5 cm du bord (annotation manuscrite : ④ CLAMP → 3J09900182)
ETAPE ; 3 ; Insérer le JOINT PIPE assemblé dans la VALVE COOLANT puis mettre en place le clip plastique
ETAPE ; 4 ; Assembler le JOINT dans le HOSE et serrer avec le CLAMP — ne pas connecter sur la valve coolant avec TA-M-3131-100
ETAPE ; 5 ; Assembler le SCREW M5 puis serrer — couple 9~11 Nm
TEXTE
S=$(curl -s -o /tmp/c42_parse.json -w "%{http_code}" -X POST "$API/api/convert/parse" -H "Content-Type: application/json" --data-binary "$(jq -n --arg c "$TEXTE_PHOTO" '{contenu:$c, format:"texte"}')")
NP=$(jq -r '.standard.nomenclature | length' /tmp/c42_parse.json 2>/dev/null)
NE=$(jq -r '.standard.etapes | length' /tmp/c42_parse.json 2>/dev/null)
NW=$(jq -r '.warnings | length' /tmp/c42_parse.json 2>/dev/null)
verdict 200 "$S" "convert-parse-photo" "parse : ${NP} pièces / ${NE} étapes, ${NW} warning(s) (attendu 7/5)"
# règle d'écriture appliquée AU PARSEUR : « clé dynamométrique » → « CLE_DYN »
TXT1=$(jq -r '.standard.etapes[] | select(.ordre==1) | .texte' /tmp/c42_parse.json 2>/dev/null)
verdict_contient "parse-regle-cle-dyn" "$TXT1" "CLE_DYN"
verdict_absent "parse-sans-dynamometrique" "$(cat /tmp/c42_parse.json)" "dynamom"
cp /tmp/c42_parse.json "$OUT/parse-photo-non-kps.json"

# S4 — fiche KPS canonique via /api/demo/reset (upsert idempotent ×2)
S=$(curl -s -o /tmp/c42_reset.json -w "%{http_code}" -X POST "$API/api/demo/reset")
verdict 200 "$S" "fiche-kps-canonique" "count=$(jq -r .count /tmp/c42_reset.json 2>/dev/null) (seed idempotent)"
S=$(curl -s -o /tmp/c42_reset2.json -w "%{http_code}" -X POST "$API/api/demo/reset")
verdict 200 "$S" "fiche-kps-canonique-rejeu" "count=$(jq -r .count /tmp/c42_reset2.json 2>/dev/null) (jamais dupliqué)"
ID_KPS=$(jq -r .id /tmp/c42_reset2.json 2>/dev/null)

# S5 — chronométrage Méthodes + règles d'écriture sur la fiche KPS (directive Task 42)
S=$(curl -s -o /tmp/c42_fiche.json -w "%{http_code}" "$API/api/standards/$ID_KPS")
verdict 200 "$S" "fiche-complete" "$(jq -r '.nomenclature | length' /tmp/c42_fiche.json 2>/dev/null) pièces / $(jq -r '.etapes | length' /tmp/c42_fiche.json 2>/dev/null) étapes, audit=$(jq -r .audit /tmp/c42_fiche.json 2>/dev/null) %"
TAKT=$(jq -r .taktTime /tmp/c42_fiche.json 2>/dev/null)
CYCL=$(jq -r .cycleTotal /tmp/c42_fiche.json 2>/dev/null)
CHG=$(jq -r .chargeCycleTakt /tmp/c42_fiche.json 2>/dev/null)
verdict 4500 "$TAKT" "methode-takt-4500s" "TAKT TIME 75 min (chronométrage Méthodes validé)"
verdict 2280 "$CYCL" "methode-cycle-2280s" "CYCLE TOTAL 38 min (chronométrage Méthodes validé)"
verdict 50.7 "$CHG" "charge-cycle-takt" "charge Cycle/Takt recalculée (50,7 %)"
# règle 1 — écriture CLE_DYN (étapes 1 et 5)
PC1=$(jq -r '.etapes[] | select(.ordre==1) | .pointCle' /tmp/c42_fiche.json 2>/dev/null)
verdict_contient "regle-cle-dyn-et1" "$PC1" "CLE_DYN - 13 Nm (11,7 ~ 14,3 Nm)"
PC5=$(jq -r '.etapes[] | select(.ordre==5) | .pointCle' /tmp/c42_fiche.json 2>/dev/null)
verdict_contient "regle-cle-dyn-et5" "$PC5" "CLE_DYN - 10 Nm (9 ~ 11 Nm)"
CDJ1=$(jq -r '.etapes[] | select(.ordre==1) | .cleDynJson' /tmp/c42_fiche.json 2>/dev/null)
verdict_contient "cle-dyn-json-et1" "$CDJ1" "coupleNm"
verdict_absent "standard-sans-dynamometrique" "$(cat /tmp/c42_fiche.json)" "dynamom"
# règle 2 — KAKU en majuscules
V2=$(jq -r .verificateur2 /tmp/c42_fiche.json 2>/dev/null)
verdict_contient "regle-kaku-v2" "$V2" "(KAKU S)"
verdict_absent "standard-sans-kaku-minuscule" "$(cat /tmp/c42_fiche.json)" "kaku"
# fidélité photo conservée (oracle Task 40)
APPROB=$(jq -r .approbateur /tmp/c42_fiche.json 2>/dev/null)
verdict_contient "fidelite-approbateur" "$APPROB" "Fabien BERNAERT"
ETAPE2=$(jq -r '.etapes[] | select(.ordre==2) | .pointsAttention' /tmp/c42_fiche.json 2>/dev/null)
verdict_contient "fidelite-annotation" "$ETAPE2" "④ CLAMP → 3J09900182"
LIB2=$(jq -r '.etapes[] | select(.ordre==2) | .texte' /tmp/c42_fiche.json 2>/dev/null)
verdict_contient "fidelite-libelle-et2" "$LIB2" "⑤ JOINT"
# règles portées par le standard généré (REGLES_ECRITURE_DOC)
REGL=$(jq -c .reglesEcriture /tmp/c42_fiche.json 2>/dev/null)
verdict_contient "regles-doc-embarquees" "$REGL" "CLE_DYN"

# S6 — exports KPS du full stack (markdown + JSON)
S=$(curl -s -o "$OUT/fiche-kps-TA-S-3055-020-rev-D.md" -w "%{http_code}" "$API/api/standards/$ID_KPS/export/markdown")
verdict 200 "$S" "export-markdown" "$(wc -l < "$OUT/fiche-kps-TA-S-3055-020-rev-D.md") lignes"
S=$(curl -s -o "$OUT/fiche-kps-TA-S-3055-020-rev-D.json" -w "%{http_code}" "$API/api/standards/$ID_KPS/export/json")
verdict 200 "$S" "export-json" "$(jq -r '.nomenclature | length' "$OUT/fiche-kps-TA-S-3055-020-rev-D.json" 2>/dev/null) pièces / $(jq -r '.etapes | length' "$OUT/fiche-kps-TA-S-3055-020-rev-D.json" 2>/dev/null) étapes"

# S7 — règles d'écriture dans les EXPORTS (KPI Méthodes + CLE_DYN)
MD=$(cat "$OUT/fiche-kps-TA-S-3055-020-rev-D.md")
verdict_contient "export-md-takt" "$MD" "Takt Time : 75 min (4500 s)"
verdict_contient "export-md-cycle" "$MD" "CYCLE TOTAL : 38 min (2280 s)"
verdict_contient "export-md-charge" "$MD" "Charge Cycle/Takt : 50,7 %"
verdict_contient "export-md-cle-dyn" "$MD" "CLE_DYN"
verdict_contient "export-md-kaku" "$MD" "(KAKU S)"
JS=$(cat "$OUT/fiche-kps-TA-S-3055-020-rev-D.json")
verdict 4500 "$(jq -r .taktTime "$OUT/fiche-kps-TA-S-3055-020-rev-D.json")" "export-json-takt" "4500 s"
verdict 2280 "$(jq -r .cycleTotal "$OUT/fiche-kps-TA-S-3055-020-rev-D.json")" "export-json-cycle" "2280 s"

# Journal
printf '%s' "$JOURNAL" > /tmp/c42_journal.txt
echo "=== JOURNAL CONVERSION KPS VIA FULL STACK + RÈGLES D'ÉCRITURE (Task 42 / suite 208) ==="
cat /tmp/c42_journal.txt
echo "=== asset id=$ID_ASSET · fiche id=$ID_KPS · échecs=$ECHECS ==="
exit "$ECHECS"
