# Dissolution d'un sel — contexte et choix

## Demande de Pascal (10.12.2026)
Dissolution d'un sel dans l'eau : choix des deux ions, vue 2D et vue 3D, options pour montrer les ponts H et les liaisons ion-dipôle, loupe.
Fonctions proposées puis acceptées : grilles de cations / anions, formule et nom automatiques, tailles des ions réelles, sels peu solubles, vue 2D (coupe) et 3D orientable faite main, options (ponts H, ion-dipôle, δ+ / δ−, couche d'hydratation, eau libre), loupe déplaçable, température, ajout de cristaux, agitation, pause / pas à pas / vitesse, équation de dissolution, compteurs, effet thermique, vue élève, ✎ Écrire.
Précision de Pascal : ponts H et liaisons ion-dipôle en **traits pleins noirs avec transparence** (pas de pointillés).

## Choix
| Choix | Raison |
|---|---|
| Modèle moléculaire simplifié (dynamique de Langevin : répulsion au contact, orientation des H vers les O voisins, orientation de l'eau autour des ions, ressort radial pour l'eau liée) | Montre l'essentiel (orientation, hydratation, départ des coins) en restant fluide dans un navigateur ; pas de vraie énergie. |
| Départ d'un ion : probabilité selon le nombre de voisins dans le cristal (le fond compte comme un voisin), plus rapide à chaud et en agitant, il faut de l'eau autour | Coins puis arêtes, puis faces. |
| Électroneutralité moyenne de la solution (l'ion de charge opposée part plus volontiers) | Évite une solution chargée. |
| Sel peu soluble : au plus une « unité formule » d'ions en solution | Saturation vite atteinte, le cristal reste. |
| Cristal : réseau carré / cubique ; pour un sel p:q, l'ion minoritaire occupe les sites (i+j+k) mod (p+q) répartis ; pas = contact entre voisins | « Empilement simplifié qui garde les proportions » (vraie structure type NaCl pour 1:1). Pour des ions de tailles très différentes (ex. Aℓ₂(SO₄)₃) le petit ion paraît flotter entre les gros. |
| En 2D, nombre de molécules d'eau liées = min(nombre réel, place autour de l'ion) ; la loupe donne le nombre réel | Un petit ion ne peut pas avoir 6 voisins dans un plan. |
| 3D : eau libre pâle et dessinée derrière tout | Sinon le cristal est invisible. |
| Effet thermique : ΔT = −ΔH°diss · n / (m · c) pour 0,05 mol de sel dans 100 g d'eau, proportionnel à la part dissoute | Ordre de grandeur réaliste (NH₄NO₃ ≈ −3 °C, CaCℓ₂ ≈ +9 °C). |

## Données
- Solubilité (> ou < 1 g/L) : tables de l'école p. 4 ; case vide = sel non proposé (NH₄OH, CuI₂, Aℓ₂(CO₃)₃).
- ΔH°diss : tables de l'école p. 3 (sels anhydres).
- c de l'eau 4,18 J/(g·°C) : tables.
- *Ligne Li⁺ (hors tables) : CRC Handbook of Chemistry and Physics (LiF 1,3 g/L ; Li₂CO₃ 13 g/L ; Li₃PO₄ 0,3 g/L ; les autres très solubles).
- *Rayons des ions en solution : Y. Marcus, Chem. Rev. 88 (1988) 1475 (pm) : Li⁺ 69, Na⁺ 102, K⁺ 138, NH₄⁺ 148, Ag⁺ 115, Mg²⁺ 72, Ca²⁺ 100, Ba²⁺ 136, Cu²⁺ 73, Aℓ³⁺ 53 ; F⁻ 133, Cℓ⁻ 181, Br⁻ 196, I⁻ 220, OH⁻ 133, NO₃⁻ 179, SO₄²⁻ 230, CO₃²⁻ 178, PO₄³⁻ 238. Échelle : O de l'eau = 140 pm.
- *Nombres d'hydratation (1re couche, valeurs typiques arrondies) : H. Ohtaki, T. Radnai, Chem. Rev. 93 (1993) 1157 ; 4 pour Li⁺, NH₄⁺, Ag⁺, OH⁻ ; 8 pour Ba²⁺, SO₄²⁻, PO₄³⁻ ; 6 pour les autres.
