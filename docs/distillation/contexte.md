# La distillation — contexte et choix

Choix communs à toutes les simulations : `docs/contexte.md`.

## Usage
Comparer la distillation simple et la distillation fractionnée (colonne de Vigreux) : montage, rôle du thermomètre (bulbe au niveau de la sortie latérale), du réfrigérant (eau entrant par le bas), courbe θ en tête = f(volume distillé), fractions. Cas d'un soluté non volatil (sulfate de cuivre : distillat incolore) et de deux liquides miscibles (éthanol-eau avec azéotrope, cyclohexane-toluène idéal).

## Choix et raisons
| Choix | Raison |
|---|---|
| Deux onglets, même mélange, courbe de l'autre onglet superposée | Demande de Pascal (deux onglets) ; la comparaison des courbes montre l'effet de la colonne. |
| Réglage automatique à ≈ 1 goutte/s par défaut | L'énergie de vaporisation par mL varie beaucoup (eau 2,25 kJ/mL, cyclohexane 0,28 kJ/mL) : à puissance fixe, la colonne ne sépare pas pareil selon le mélange. Le réglage manuel reste pour montrer l'effet d'un chauffage trop fort. |
| Modèle à plateaux théoriques (5 pour la Vigreux depuis 3.0.12, colonne encore allongée à la demande de Pascal ; 4 de 1.0.3 à 3.0.11) avec reflux venant des pertes thermiques | Ordre de grandeur usuel d'une colonne de Vigreux de laboratoire (2 à 4 plateaux) ; donne paliers et sauts réalistes sans simuler la colonne en détail. |
| Volumes additifs | Simplification (la contraction éthanol-eau, ≈ 3 %, est négligée). |

## Données (aucune dans les tables de l'école, sauf les éléments : toutes marquées * dans la simulation)
- Teb, volumes molaires, cp, enthalpies de vaporisation : valeurs usuelles (CRC Handbook of Chemistry and Physics) : éthanol 78,3 °C, cyclohexane 80,7 °C, toluène 110,6 °C.
- Constantes d'Antoine (mmHg, °C) : eau 8,07131 / 1730,63 / 233,426 ; éthanol 8,20417 / 1642,89 / 230,3 ; cyclohexane 6,84130 / 1201,53 / 222,65 ; toluène 6,95464 / 1344,8 / 219,48 (valeurs usuelles, NIST / Dortmund Data Bank).
- Éthanol-eau : Van Laar ln γ, A₁₂ = 1,6798, A₂₁ = 0,9227 ; vérifié : azéotrope 78,2 °C à x(éthanol) ≈ 0,89 (≈ 96 % vol), y = 0,44 pour x = 0,10 (données expérimentales usuelles : 0,44).
- Ébullioscopie de la solution de CuSO₄ : Kéb(eau) = 0,512 K·kg/mol, i ≈ 2.

- Onglet « Diagramme de distillation » (v2, 15.12.2026) : demandé par Pascal à partir du diagramme de son cours (mélange A / B générique, A en rouge Teb 100 °C, B en bleu Teb 60 °C) ; valeurs relevées sur ce diagramme (liquide 90 °C : 10 % B ; vapeur 90 °C : 40 % B ; liquide 75 °C : 40 % B ; vapeur 75 °C : ≈ 75 % B ; liquide 65 °C : ≈ 75 % B ; vapeur 65 °C : 94 % B). Le fichier du cours n'est pas dans le dépôt : le diagramme est redessiné dans le canevas.
- Onglet « Eau / éthanol » (v3, 15.12.2026, demande de Pascal) : même principe que l'onglet Diagramme avec les valeurs réelles* de l'équilibre liquide-vapeur eau / éthanol à 101,3 kPa, en fractions molaires (Carey et Lewis, 1932, table reprise dans le Perry's Chemical Engineers' Handbook ; hors tables de l'école) ; Teb éthanol 78,3 °C (tables). Azéotrope : 89,4 % en moles (95,6 % en masse), 78,15 °C. Au-delà de l'azéotrope, courbes approchées (points de l'azéotrope et de l'éthanol pur seulement). Escalier calculé (`EWD.yOf`) depuis 5 % d'éthanol : 3 plateaux → distillat 69 % ; plateaux suivants (`EWD.more`) en pointillés dans l'encart agrandi.
