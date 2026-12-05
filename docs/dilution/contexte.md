# Préparation d'une solution diluée — contexte et choix

Choix communs à toutes les simulations : `docs/contexte.md`.

## Usage
Montrer et faire faire le mode opératoire d'une dilution (pipette jaugée → ballon jaugé → trait de jauge → homogénéisation), avec le calcul c₁·V₁ = c₂·V₂, et faire voir l'effet des erreurs (mauvais volume, ménisque mal placé, solution non homogénéisée).

## Choix et raisons
| Choix | Raison |
|---|---|
| Manipulations dans la scène (1.0.15, demande de Pascal) : glisser la pipette et le bouchon, cliquer sur les boutons de la propipette posée sur la pipette, presser la pissette ; plus de boutons qui décrivent le geste | Faire le geste « en vrai ». Événements pointeur (souris, doigt, stylet) : marche au TBI (OpenBoard) et sur tablette (`touch-action:none` sur la scène). |
| Pipette jaugée = elle délivre tout son contenu (volume « au trait » si le ménisque est bien placé) | Usage réel d'une pipette jaugée à un trait ; l'erreur de lecture se répercute sur V₁. |
| Propipette à trois valves (A, S, E) à manipuler, objectif affiché mais pas la valve à utiliser | Demande de Pascal (1.0.6) : l'élève doit savoir sur quelle valve appuyer. Dessin SVG plutôt que la photo fournie (dépôt public, photo d'un produit de marque ; lettres cliquables). |
| Goutte laissée dans la pointe, mise en évidence | Demande de Pascal (1.0.6) : pipette jaugée étalonnée « pour écouler ». |
| Prélèvement directement dans le flacon de solution mère, sans bécher | Demande de Pascal (1.0.1). |
| Matériel choisi une fois pour toutes, après le calcul de V₁ | Demande de Pascal (1.0.1) : l'élève choisit la verrerie d'après son calcul. |
| Loupe à l'échelle réelle (×8) et tolérance de lecture : pipette ±0,5 mm, ballon ±1 mm | Le ménisque se lit vraiment ; l'écart en volume dépend du diamètre de la tige / du col comme en vrai. |
| Couches non mélangées avant homogénéisation | Faire voir pourquoi on homogénéise. |
| Couleurs par spectres d'absorption (même méthode que les indicateurs du titrage), épaisseur 2,5 cm pour le flacon et le ballon, 1,2 cm pour la pipette | Teintes cohérentes de la solution mère à la solution diluée (loi de Beer-Lambert). |

## Données (hors tables, marquées *)
Bandes d'absorption [λmax (nm), ε (L·mol⁻¹·cm⁻¹)], largeurs choisies pour des teintes réalistes * :
| Solution | Bandes | Sources |
|---|---|---|
| CuSO₄ (Cu²⁺ aq) | 810 nm, ε ≈ 12 | [LibreTexts, Spectral analysis of Cu²⁺](https://chem.libretexts.org/Courses/Los_Medanos_College/General_College_Chemistry_Lab_Manual_(Semester_1)/01%3A_Part_1_Experiments/1.10%3A_2509_Spectral_Analysis_of_Cu2) |
| KMnO₄ | 525 nm, ε ≈ 2400 (+ épaulements 545, 565) | [Standard Methods 4500-KMnO₄](https://www.nemi.gov/methods/method_summary/5711/) |
| K₂Cr₂O₇ | 350 nm, ε ≈ 3150 ; 445 nm, ε ≈ 370 | [NIST, J. Res. 76A (1972)](https://nvlpubs.nist.gov/nistpubs/jres/76A/jresv76An5p469_A1b.pdf) |
| NiSO₄ (Ni²⁺ aq) | 395 nm, ε ≈ 5,2 ; 656 nm, ε ≈ 1,8 ; 720 nm, ε ≈ 2,1 | [Atomistry, absorption spectra of nickel](https://nickel.atomistry.com/the_absorption_spectra_of_nickel.html) |
Valeurs reprises de mémoire puis comparées aux sources ci-dessus : à vérifier avant usage en évaluation. Concentrations des solutions mères : choix pédagogiques.
