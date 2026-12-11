# Dissolution d'un sel — contexte et choix

## Demande de Pascal (10.12.2026)
Dissolution d'un sel dans l'eau : choix des deux ions, vue 2D et vue 3D, options pour montrer les ponts H et les liaisons ion-dipôle, loupe.
Fonctions proposées puis acceptées : grilles de cations / anions, formule et nom automatiques, tailles des ions réelles, sels peu solubles, vue 2D (coupe) et 3D orientable faite main (3D abandonnée en 1.0.1), options (ponts H, ion-dipôle, δ+ / δ−, couche d'hydratation, eau libre), loupe déplaçable, température, ajout de cristaux, agitation, pause / pas à pas / vitesse, équation de dissolution, compteurs, effet thermique, vue élève, ✎ Écrire.
Précision de Pascal : ponts H et liaisons ion-dipôle en **traits pleins noirs avec transparence** (pas de pointillés).

## Choix
| Choix | Raison |
|---|---|
| Modèle moléculaire simplifié (dynamique de Langevin : répulsion au contact, orientation des H vers les O voisins, orientation de l'eau autour des ions, ressort radial pour l'eau liée) | Montre l'essentiel (orientation, hydratation, départ des coins) en restant fluide dans un navigateur ; pas de vraie énergie. |
| Départ d'un ion : probabilité selon le nombre de voisins dans le cristal (le fond compte comme un voisin), plus rapide à chaud et en agitant, il faut de l'eau autour | Coins puis arêtes, puis faces. |
| Électroneutralité moyenne de la solution (l'ion de charge opposée part plus volontiers) | Évite une solution chargée. |
| Sel peu soluble : au plus une « unité formule » d'ions en solution | Saturation vite atteinte, le cristal reste. |
| Cristal : réseau carré / cubique ; pour un sel p:q, l'ion minoritaire occupe les sites (i+j+k) mod (p+q) répartis ; pas = contact entre voisins | « Empilement simplifié qui garde les proportions » (vraie structure type NaCl pour 1:1). Pour des ions de tailles très différentes (ex. Aℓ₂(SO₄)₃) le petit ion paraît flotter entre les gros. |
| Dans la coupe 2D, nombre de molécules d'eau liées = min(nombre réel, place autour de l'ion) ; la loupe 3D montre le nombre réel | Un petit ion ne peut pas avoir 6 voisins dans un plan. |
| L'eau libre passe « derrière » les ions hydratés (1.0.3) | En 2D, elle peut contourner l'ion par la 3e dimension pour rejoindre le cristal (Pascal). |
| H dessinés plus petits (≈ 71 pm) mais plus loin de l'O (1.0.10) : petites boules complètes, même encombrement global de la molécule | Pascal : mieux voir les H sans grossir la molécule. Dessin stylisé : O–H affiché ≈ 135 pm au lieu de 96 pm. |
| Plus d'onglet 3D (Pascal, 1.0.1) : la scène est une coupe 2D, la loupe ouvre une vue 3D de la zone visée | Demande de Pascal. |
| Tailles à l'échelle (1.0.1) : rayons des ions (Marcus), O de l'eau 140 pm, H 110 pm (*van der Waals), O–H 96 pm, angle 104,5° ; barre d'échelle 500 pm (scène) et 200 pm (loupe) | Question de Pascal. Seules les distances entre particules sont agrandies : ion–eau liée + ≈ 75 pm, O–O d'un pont H ≈ 420 pm au lieu de 280 pm, pour voir les liaisons. |
| Couche d'hydratation rigide (1.0.1) : places réparties autour de l'ion, orientation imposée (cation : O vers l'ion ; anion : un H vers l'ion), petite vibration ; une place qui tombe dans le cristal reste vide jusqu'au départ de l'ion | Pascal : les molécules d'hydratation doivent beaucoup moins bouger par rapport à l'ion et être clairement orientées. |
| Liaisons ion-dipôle seulement entre voisins (1.0.1) : eau liée ↔ son ion, eau libre ↔ l'ion du cristal qu'elle touche | Demande de Pascal. |
| Ion hydraté poussé loin du cristal (à moins de 110 unités du cristal, vitesse jusqu'à 60 + 40 au départ) | Pascal : les ions hydratés doivent s'éloigner plus vite. |
| Loupe 3D : ion hydraté (eau sur un tétraèdre, un octaèdre ou un antiprisme carré selon le nombre d'hydratation), ion du cristal (morceau de réseau, eau sur ses faces libres et celles de ses voisins) ou eau seule (4 voisines par ponts H) ; rotation lente avec le temps de la simulation ; modèle compact (Pascal, 1.0.3), liaisons ion-dipôle dans le bon plan (tri en profondeur) | Montrer la vraie géométrie 3D qu'une coupe 2D ne peut pas montrer. |
| Température et effet thermique supprimés (Pascal, 1.0.4) : eau à 20 °C | Demande de Pascal. |

## Données
- Solubilité (> ou < 1 g/L) : tables de l'école p. 4 ; case vide = sel non proposé (NH₄OH, CuI₂, Aℓ₂(CO₃)₃).
- *Ligne Li⁺ (hors tables) : CRC Handbook of Chemistry and Physics (LiF 1,3 g/L ; Li₂CO₃ 13 g/L ; Li₃PO₄ 0,3 g/L ; les autres très solubles).
- *Rayons des ions en solution : Y. Marcus, Chem. Rev. 88 (1988) 1475 (pm) : Li⁺ 69, Na⁺ 102, K⁺ 138, NH₄⁺ 148, Ag⁺ 115, Mg²⁺ 72, Ca²⁺ 100, Ba²⁺ 136, Cu²⁺ 73, Aℓ³⁺ 53 ; F⁻ 133, Cℓ⁻ 181, Br⁻ 196, I⁻ 220, OH⁻ 133, NO₃⁻ 179, SO₄²⁻ 230, CO₃²⁻ 178, PO₄³⁻ 238. Échelle : O de l'eau = 140 pm.
- *Nombres d'hydratation (1re couche, valeurs typiques arrondies) : H. Ohtaki, T. Radnai, Chem. Rev. 93 (1993) 1157 ; 4 pour Li⁺, NH₄⁺, Ag⁺, OH⁻ ; 8 pour Ba²⁺, SO₄²⁻, PO₄³⁻ ; 6 pour les autres.
