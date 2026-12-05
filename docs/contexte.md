# Contexte et choix

## Public et usage
Élèves de gymnase (Gymnase de Nyon), projeté en classe ou utilisé sur ordinateur/tablette. L'enseignant veut pouvoir montrer l'expérience (montage) et/ou la courbe, faire avancer et reculer le titrage, et cacher ce qui n'a pas encore été « mesuré ».

## Choix et raisons
| Choix | Raison |
|---|---|
| pH calculé par électroneutralité exacte, avec dilution, activités = concentrations, 25 °C, Kw = 1,0·10⁻¹⁴ | Juste pour mono/poly-acides, mélanges, acides et bases faibles ou forts, sans cas particuliers. |
| Acides forts = couple de pKa −20 | Un seul modèle pour tous ; donne aussi les formes (HCℓ / Cℓ⁻) pour les équations. |
| pKa de la table de l'école ; autres valeurs marquées * (Harris) | Cohérence avec ce que les élèves ont à l'examen. Les valeurs * ont été reprises de mémoire : à vérifier. |
| Zones de virage relevées sur le tableau des indicateurs fourni (pas la littérature) | Cohérence avec le document des élèves (ex. phénolphtaléine 8,2–9,8 ; rouge de méthyle 4,7–6,0). |
| Exception de couleur : BBT basique bleu #1f5fd6 au lieu du lavande #6666ff du tableau (transition vert → bleu recalculée entre pH 6,9 et 7,9) ; `outils/donnees/indicateurs.json` reste l'extraction brute | Demande de Pascal (1.0.16) : le BBT est plus bleu et moins violet en milieu basique. |
| Courbe théorique seulement jusqu'au volume versé | Ne pas dévoiler la suite (demande de Pascal). |
| Équivalences décochées par défaut | Même raison. |
| Volume et pH affichés à largeur fixe | Sinon le curseur se décalait et « clignotait » près des équivalences. |
| Mode clair forcé | Demande explicite. |
| Pas de liste déroulante native, panneau de choix en grille | Les listes déroulantes sont très lentes dans OpenBoard (TBI). |
| Blocs % analytiques, répartis selon les Ka | Montrer ce que dit l'équation (HCℓ = 100 % au départ) tout en respectant la compétition entre acides de pKa proches, qui réagissent simultanément. |
| Export Excel généré sans bibliothèque, d'après le modèle de Pascal | Respecter la règle « un seul fichier, pas de dépendance » ; le classeur a la même présentation que ceux du cours. |
| Un seul fichier HTML | Utilisable tel quel dans Moodle ou hors ligne. |
| Mélanges : réactions ordonnées par pKa croissant (acides) ou décroissant (bases) | Ordre chimique attendu ; les volumes d'équivalence s'additionnent. |
| Pas de précipitation ni de dégazage de CO₂ | Simplification assumée. |
| Bases fortes : les six hydroxydes restent dans les listes (retirés en 1.0.20, rétablis en 1.0.23) ; l'étiquette du graphique donne la forme moléculaire | Demande de Pascal. |
| Flèches des concentrations : pas de 0,01 mol/L (`min=0`, sinon le pas partirait de 0,001) ; une valeur à 0,001 près reste saisissable au clavier | Demande de Pascal (1.0.20). |
| Cases à cocher dessinées en CSS (`appearance:none`) : blanches à bord gris si non cochées, bleues avec coche blanche si cochées | Les cases natives paraissaient noires non cochées (1.0.20). |

## Sources fournies par Pascal
- *Tables pour examen de chimie – version 2022* (PDF, non versionné ici) : pKa p. 5.
- Tableau des indicateurs (`outils/donnees/indicateurs.gif`).
| Couleur d'un mélange d'indicateurs = produit des transmittances RVB linéaires des couleurs du tableau | Loi de Beer-Lambert (absorbances additives) ; qualitativement juste (jaune + bleu = vert), pas une prédiction spectrale exacte d'un indicateur mixte réel. |
