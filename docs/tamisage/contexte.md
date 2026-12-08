# Le tamisage — contexte et choix

Choix communs à toutes les simulations : `docs/contexte.md`.

## Usage
Montrer la séparation d'un mélange hétérogène de solides par la **taille des grains** : colonne de tamis (du plus grand au plus petit maillage, fond en dessous), agitation, refus et tamisat, pesée des fractions (conservation de la masse). Montrer aussi les limites : grains de même taille non séparés (sel + sable, fer + soufre) → autre méthode.

## Choix et raisons
| Choix | Raison |
|---|---|
| Lecture de la demande « simulation tamisage » (8.12.2026) : technique de séparation par taille, pas d'autre méthode simulée | Demande d'un mot ; à confirmer par Pascal. |
| 4 mélanges : gravier + sable (séparé), sel + sable (pas séparé), fer + soufre (presque, aimant), terre (granulométrie) | Un cas qui marche, un qui échoue, un partiel, un usage « mesure ». |
| Colonne : grains dessinés avec un rayon non linéaire (`rp(d)`, trous de la toile avec la même fonction) | Sinon les grains fins seraient invisibles à côté du gravier. |
| Vue de dessus à l'échelle réelle (toile, trous carrés, fils = 0,4 × ouverture) | Faire voir pourquoi un grain passe ou non. |
| Masse d'un grain ∝ d³ dans son constituant | Répartition massique réaliste. |
| Tailles typiques, pas de données des tables | Aucune valeur des tables utilisée. Classes du sol : gravier > 2 mm, sable 0,063–2 mm, limon 0,002–0,063 mm (classification usuelle). |
