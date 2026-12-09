# L'ébullition — contexte

Partie commune : `docs/contexte.md`.

## Objectif (Pascal, 9.12.2026)
Formation d'une bulle dans de l'eau qui bout, à l'échelle macroscopique et surtout microscopique.

## Messages visés
- La bulle contient de la vapeur d'eau (molécules H₂O entières), pas de l'air, ni H₂ / O₂ (conception fréquente).
- Les premières petites bulles (≈ 40–80 °C) sont de l'air dissous qui se dégage, pas l'ébullition.
- Une bulle ne peut grossir que si la pression de la vapeur dépasse la pression qui l'écrase : θ éb dépend de la pression extérieure.
- Les bulles naissent dans des rayures qui gardent un peu de gaz ; à 94–99 °C elles se recondensent en montant (bruit avant l'ébullition).
- Palier de température pendant l'ébullition : l'énergie sert à vaporiser.
- La buée visible est de l'eau liquide ; la vapeur d'eau est invisible.

## Choix
| Choix | Raison |
|---|---|
| Gros plan schématique, ralenti, pas à l'échelle (densité de la vapeur ≈ 10 fois exagérée, tailles non réalistes) | Une vraie bulle naissante contient des milliards de molécules ; il faut voir quelques molécules de gaz. Indiqué dans la scène. |
| Le site 0 du bécher suit la bulle du gros plan | La loupe montre la même bulle que le gros plan. |
| Temps thermique accéléré, bulles et molécules en temps réel | Chauffer 400 mL prend ≈ 4 min 30 s à 600 W ; les bulles doivent rester lisibles. |

## Données (* hors tables de l'école)
- θ éb à 1013 hPa = 100 °C, ΔvapH = 40,7 kJ/mol (tables), c = 4,18 J/(g·K).
- *Pression de vapeur : équation d'Antoine, constantes NIST (eau, 1–100 °C : A = 8,07131, B = 1730,63, C = 233,426 ; 99–374 °C : A = 8,14019, B = 1810,94, C = 244,485 ; p en mmHg), raccordées à 100 °C.
- *Tension superficielle de l'eau : σ = 75,6 − 0,1675·θ mN/m (72,3 à 20 °C, 58,9 à 100 °C ; valeurs CRC Handbook 72,8 et 58,9).
- *Solubilité de l'air : modèle exp(−0,012·(θ − 20))·(P − psat)/(1013 − psat(20)), calé sur la solubilité de O₂ (≈ 9,1 mg/L à 20 °C, 4,7 à 60 °C, 2,9 à 80 °C).
- *Pressions des altitudes : atmosphère standard (ISA) ; autocuiseur ≈ 0,8 bar de surpression.
