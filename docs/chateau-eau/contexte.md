# Château d'eau — contexte et choix

Choix communs à toutes les simulations : `docs/contexte.md`.

## Usage
Demande de Pascal (8.12.2026) : château d'eau, pression, remplissage par une pompe peu puissante mais constante, demande en eau réglable, variation du niveau du réservoir. Faire voir que le réservoir sert de tampon (la pompe fournit la moyenne, le réservoir couvre les pointes) et que la pression ne dépend que de la hauteur d'eau au-dessus du point (p = ρ·g·h).

## Choix et raisons
| Choix | Raison |
|---|---|
| Pression hydrostatique seulement, sans pertes de charge | Niveau gymnase ; relation directe p = ρ·g·h. |
| ρ = 1000 kg/m³, g = 9,81 N/kg | Valeurs arrondies usuelles (pas de valeur des tables nécessaire). |
| Pompe 25 m³/h, demande moyenne 20 m³/h, cuve ≈ 300 m³ | Ordres de grandeur d'un petit village ; le niveau varie de façon visible sur une journée. |
| Trois robinets à 1, 13 et 25 m | Comparer la pression selon l'altitude ; la maison sur la colline montre une pression faible. |
| Flotteur avec hystérésis (5,7 / 4,5 m) | Comme une commande de pompe réelle ; sans flotteur, trop-plein. |
| Pas de liste déroulante ; curseurs et boutons | Règle commune (OpenBoard). |
| Onglet Nyon : Asse → réservoir des Crues → ville | Demande de Pascal (1.0.1) : réservoir réel au pied du Jura. Sources : SAPAN (sapan.ch, réservoir de l'Asse 10 000 m³, pompage 37 000 L/min) ; Ville de Nyon (eau du lac pompée à Promenthoux, filtrée à l'Asse ; préavis : réservoir des Crues alimenté par le réseau supérieur) ; altitudes des lieux-dits « L'Asse » (Nyon, 464 m), « Les Crues » (Gingins, 521 m), place du Château (401 m) par l'API swisstopo. Volume et altitude exacte de la cuve des Crues non publiés : fond fixé à 516 m (réservoir enterré). |
| Pressions de 7 à 14 bar dans l'onglet Nyon | Conséquence directe de p = ρ·g·h avec un seul réservoir ; la carte précise qu'en réalité le réseau est découpé en étages de pression. |
