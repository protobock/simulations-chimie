# La centrifugation du sang — contexte et choix

Choix communs à toutes les simulations : `docs/contexte.md`.

## Usage
Montrer la séparation des constituants du sang par la **masse volumique** grâce à la centrifugeuse : plasma en haut, fine couche de globules blancs et plaquettes, globules rouges au fond ; lecture de l'**hématocrite** ; effet de la vitesse et de la durée ; comparaison avec un tube laissé au repos (1 g) ; équilibrage du rotor ; sérum et caillot (tube sans anticoagulant).

## Choix et raisons
| Choix | Raison |
|---|---|
| Lecture de la demande « centrifugation du sang » (8.12.2026) : centrifugeuse de laboratoire à godets oscillants, hématocrite | Demande de quelques mots ; à confirmer par Pascal. |
| 4 échantillons : normal (Ht 45 %), anémie (30 %), polyglobulie (60 %), tube sec (caillot, sérum) | Comparer des hématocrites ; plasma ≠ sérum. |
| Modèle de sédimentation 1D (Kynch), flux de Godunov, 160 tranches | La vitesse dépend de la concentration : le front plasma/sang descend, le culot monte ; anémie plus rapide, polyglobulie plus lente. |
| Vitesse d'un globule seul : loi de Stokes v = 2r²Δρg/(9η) ; flux f(φ) = v·φ·(1−φ/φm)·e^(−2,7φ), φm = 0,96 | Ordres de grandeur réels sans paramètre arbitraire hors du facteur de gêne. Le culot se tasse franchement (lecture de l'Ht = valeur de l'échantillon à 3000 tr/min, 10 min). |
| Accélération relative RCF = 1,118·10⁻⁵ · r(cm) · n² (tr/min), rotor r = 10 cm | Formule usuelle (ω²r/g). 3000 tr/min → 1006 g. |
| Temps accéléré : une centrifugation dure toujours 8 s à l'écran | Comparer 1 min et 24 h sans attendre. |
| Plaquettes : front de clarification du plasma à la vitesse de Stokes d'une plaquette | Plasma « riche en plaquettes » (voile) après une centrifugation douce. |
| Tube sec : même modèle, couleurs « caillot » et « sérum » | Simplification : le caillot ne sédimente pas comme des cellules libres. |

## Valeurs (aucune des tables de l'école)
- Masses volumiques* : plasma 1,025 g/mL, globule rouge 1,10 g/mL, plaquette 1,04 g/mL ; viscosité du plasma* 1,2 mPa·s (valeurs usuelles des manuels de physiologie).
- Volumes* : globule rouge 90 fL (rayon équivalent 2,78 µm), plaquette 8 fL (1,24 µm).
- Hématocrite usuel* : hommes ≈ 40–54 %, femmes ≈ 37–47 % (hémogramme normal, p. ex. https://www.larevuedupraticien.fr/outil/hemogramme-normal).
