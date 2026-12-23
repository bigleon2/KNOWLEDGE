# TA-S-3055-020 rév. D — Sous assemblage du tank fuel

- Modèle : S/P/H
- Takt Time : 75 min (4500 s)
- CYCLE TOTAL : 38 min (2280 s)
- Charge Cycle/Takt : 50,7 %
- SWIP : 1
- Audit KPS C1-C10 : 100 %
- Règle d'anomalie : En cas d'anomalie pièce, couple ou outil (visseuses marquage jaune P20 / marquage blanc) : arrêter l'opération, isoler la pièce et alerter le Team Leader.
- Rédacteur : Maxence DEGROOTE (Floteur qualité) · Approbateur : Fabien BERNAERT (Team leader)
- Vérificateur 1 : Camille DEBRUGNE (Team Leader FLQ / FLQ multilignes) · Vérificateur 2 : Kazumi D. (Assistant production / Quality control (KAKU S))

## Nomenclature

| # | Référence | Désignation | Qté |
|---|---|---|---|
| 1 | 3J070-1002- | VALVE (COOLANT) | 1 |
| 2 | 3J099-2737-1 | BOLT (EN 1665, M8-60, C8.8) | 3 |
| 3 | 3J037-3096- | HOSE | 1 |
| 4 | 3J033-9475- | CLAMP | 2 |
| 5 | 3S205-0552- | JOINT PIPE | 2 |
| 6 | 3J037-3093- | HOSE | 1 |
| 7 | 3J099-0000-3 | SCREW M5 | 1 |

## Étapes

### Étape 1 — Assembler ① VALVE COOLANT avec ② BOLT (x3) et serrer
- Temps : 57 s (manuel 38 / machine 15 / marche 4)
- Point clé : Visseuse 12V puis CLE_DYN - 13 Nm (11,7 ~ 14,3 Nm)
- Raison : Garantir le couple de serrage et éviter la défaillance de la pièce
- Contrôle : Couple de serrage
- Écriture CLE_DYN : {"coupleNm":13} (couple coloré rgb(71, 94, 248) au rendu fiche)
- Flag qualité : QG2

### Étape 2 — Assembler ⑤ JOINT PIPE dans ③ HOSE et serrer avec ④ CLAMP
- Temps : 36 s (manuel 25 / machine 8 / marche 3)
- Point clé : Visseuse 12V marquage jaune (puissance 20) + douille ø 7 (distinguer de la visseuse marquage blanc) ; positionner le collier à ~0,5 cm du bord du hose
- Raison : Assurer l'étanchéité et le maintien mécanique du collier
- Contrôle : Positionnement collier et serrage
- Flag qualité : QG2

### Étape 3 — Insérer l'ensemble ⑤+③ dans ① VALVE COOLANT et verrouiller le clip
- Temps : 14 s (manuel 12 / machine 0 / marche 2)
- Point clé : Vérifier que le clip plastique du ⑤ JOINT PIPE maintient les deux parties (joint pipe + valve coolant)
- Raison : Éviter tout déboîtement ou fuite en service
- Contrôle : Verrouillage clip plastique
- Flag qualité : QG2

### Étape 4 — Assembler ⑤ JOINT PIPE dans ⑥ HOSE et serrer avec ④ CLAMP
- Temps : 27 s (manuel 18 / machine 6 / marche 3)
- Point clé : Visseuse 12V marquage jaune (P20) + douille ø 7 ; ne pas connecter sur la valve coolant (voir TA-M-3131-100)
- Raison : Respecter le routage du sous-assemblage avant montage final
- Contrôle : Routage conforme TA-M-3131-100
- Flag qualité : Aucun

### Étape 5 — Assembler ⑦ SCREW M5 et serrer
- Temps : 10 s (manuel 9 / machine 0 / marche 1)
- Point clé : CLE_DYN - 10 Nm (9 ~ 11 Nm)
- Raison : Éviter le desserrage et détecter toute pièce oxydée (rouille / défaut d'aspect)
- Contrôle : Couple de serrage + contrôle aspect
- Écriture CLE_DYN : {"coupleNm":10} (couple coloré rgb(71, 94, 248) au rendu fiche)
- Flag qualité : Aucun