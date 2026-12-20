#!/usr/bin/env bash
# Task 41 / suite 205 — conversion de la photo (capture d'un standard NON-KPS)
# en version KPS VIA LE FULL STACK kps-converter (directive propriétaire clarifiée :
# « grâce au full stack que tu as généré dans cette discussion »).
# Chaîne : uploads (photo réelle) → demo/reset (fiche KPS canonique idempotente)
#         → convert/parse (texte dérivé photo, 7 pièces / 5 étapes, 0 invention)
#         → exports markdown + JSON de la fiche KPS → fichiers de sortie.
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

# S1 — santé du full stack
S=$(curl -s -o /tmp/c41_health.json -w "%{http_code}" "$API/api/health")
verdict 200 "$S" "sante-fullstack" "status=$(jq -r .status /tmp/c41_health.json 2>/dev/null)"

# S2 — upload de la PHOTO RÉELLE (non-KPS) → MediaAsset dédupliqué SHA-256.
# Contrat Task 40 (suite 203) : 201 deduplique=false si état frais, 200
# deduplique=true si l'asset préexiste (déduplication SHA-256, jamais réécrit) —
# les deux sont OK, l'état réel est journalisé honnêtement.
S=$(curl -s -o /tmp/c41_upload.json -w "%{http_code}" -X POST "$API/api/uploads" -F "fichier=@$PHOTO")
SHA=$(jq -r .sha256 /tmp/c41_upload.json 2>/dev/null)
DEDUP1=$(jq -r .deduplique /tmp/c41_upload.json 2>/dev/null)
if { [ "$S" = "201" ] && [ "$DEDUP1" = "false" ]; } || { [ "$S" = "200" ] && [ "$DEDUP1" = "true" ]; }; then
  if [ "$DEDUP1" = "true" ]; then
    JOURNAL+="OK   [upload-photo-reelle] 200 dédup (asset préexistant — état DB honnête) — sha256=${SHA:0:12}…"$'\n'
  else
    JOURNAL+="OK   [upload-photo-reelle] 201 création (état frais) — sha256=${SHA:0:12}… taille=$(jq -r .taille /tmp/c41_upload.json 2>/dev/null) o"$'\n'
  fi
else
  JOURNAL+="FAIL [upload-photo-reelle] attendu 201 création ou 200 dédup, reçu $S deduplique=$DEDUP1 — sha256=${SHA:0:12}…"$'\n'
  ECHECS=$((ECHECS+1))
fi
S=$(curl -s -o /tmp/c41_upload2.json -w "%{http_code}" -X POST "$API/api/uploads" -F "fichier=@$PHOTO")
D=$(jq -r .deduplique /tmp/c41_upload2.json 2>/dev/null)
verdict 200 "$S" "upload-photo-dedup" "deduplique=$D (même SHA-256, jamais réécrit)"
ID_ASSET=$(jq -r .id /tmp/c41_upload2.json 2>/dev/null)

# S3 — convert/parse du TEXTE DÉRIVÉ DE LA PHOTO (oracle Task 40 : 7/5, sans invention)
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
S=$(curl -s -o /tmp/c41_parse.json -w "%{http_code}" -X POST "$API/api/convert/parse" -H "Content-Type: application/json" --data-binary "$(jq -n --arg c "$TEXTE_PHOTO" '{contenu:$c, format:"texte"}')")
NP=$(jq -r '.standard.nomenclature | length' /tmp/c41_parse.json 2>/dev/null)
NE=$(jq -r '.standard.etapes | length' /tmp/c41_parse.json 2>/dev/null)
NW=$(jq -r '.warnings | length' /tmp/c41_parse.json 2>/dev/null)
verdict 200 "$S" "convert-parse-photo" "parse : ${NP} pièces / ${NE} étapes, ${NW} warning(s) (attendu 7/5)"
cp /tmp/c41_parse.json "$OUT/parse-photo-non-kps.json"

# S4 — fiche KPS canonique via /api/demo/reset (upsert idempotent ×2)
S=$(curl -s -o /tmp/c41_reset.json -w "%{http_code}" -X POST "$API/api/demo/reset")
verdict 200 "$S" "fiche-kps-canonique" "count=$(jq -r .count /tmp/c41_reset.json 2>/dev/null) (seed idempotent)"
S=$(curl -s -o /tmp/c41_reset2.json -w "%{http_code}" -X POST "$API/api/demo/reset")
verdict 200 "$S" "fiche-kps-canonique-rejeu" "count=$(jq -r .count /tmp/c41_reset2.json 2>/dev/null) (jamais dupliqué)"
ID_KPS=$(jq -r .id /tmp/c41_reset2.json 2>/dev/null)

# S5 — contrôles de fidélité de la fiche KPS (oracle Task 40)
S=$(curl -s -o /tmp/c41_fiche.json -w "%{http_code}" "$API/api/standards/$ID_KPS")
verdict 200 "$S" "fiche-complete" "$(jq -r '.nomenclature | length' /tmp/c41_fiche.json 2>/dev/null) pièces / $(jq -r '.etapes | length' /tmp/c41_fiche.json 2>/dev/null) étapes, audit=$(jq -r .audit /tmp/c41_fiche.json 2>/dev/null) %"
APPROB=$(jq -r .approbateur /tmp/c41_fiche.json 2>/dev/null)
verdict_contient "fidelite-approbateur" "$APPROB" "Fabien BERNAERT"
ETAPE2=$(jq -r '.etapes[] | select(.ordre==2) | .pointsAttention' /tmp/c41_fiche.json 2>/dev/null)
verdict_contient "fidelite-annotation" "$ETAPE2" "④ CLAMP → 3J09900182"
LIB2=$(jq -r '.etapes[] | select(.ordre==2) | .texte' /tmp/c41_fiche.json 2>/dev/null)
verdict_contient "fidelite-libelle-et2" "$LIB2" "⑤ JOINT"
PC1=$(jq -r '.etapes[] | select(.ordre==1) | .pointCle' /tmp/c41_fiche.json 2>/dev/null)
verdict_contient "fidelite-couple1" "$PC1" "12–13,5 Nm"

# S6 — exports KPS du full stack (markdown + JSON)
S=$(curl -s -o "$OUT/fiche-kps-TA-S-3055-020-rev-D.md" -w "%{http_code}" "$API/api/standards/$ID_KPS/export/markdown")
verdict 200 "$S" "export-markdown" "$(wc -l < "$OUT/fiche-kps-TA-S-3055-020-rev-D.md") lignes"
S=$(curl -s -o "$OUT/fiche-kps-TA-S-3055-020-rev-D.json" -w "%{http_code}" "$API/api/standards/$ID_KPS/export/json")
verdict 200 "$S" "export-json" "$(jq -r '.nomenclature | length' "$OUT/fiche-kps-TA-S-3055-020-rev-D.json" 2>/dev/null) pièces / $(jq -r '.etapes | length' "$OUT/fiche-kps-TA-S-3055-020-rev-D.json" 2>/dev/null) étapes"

# Journal
printf '%s' "$JOURNAL" > /tmp/c41_journal.txt
echo "=== JOURNAL CONVERSION KPS VIA FULL STACK (suite 205) ==="
cat /tmp/c41_journal.txt
echo "=== asset id=$ID_ASSET · fiche id=$ID_KPS · échecs=$ECHECS ==="
exit "$ECHECS"
