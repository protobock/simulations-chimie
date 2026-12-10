# Dissolution d'un sel — reprise

Fichier : `dissolution/index.html` (un seul fichier). Version 1.0.0 (sur `dev`, pas en production).

## Organisation du code
- Données : `CAT`, `ANI` (formule, charge, rayon *, nom, nombre d'hydratation *, couleur), `SOLT` (solubilité, tables p. 4), `DH` (ΔH°diss, tables p. 3) ; `salt()` construit formule, nom, étiquettes et stœchiométrie.
- Monde : `W`×`H` = 800×570 ; boîte 2D `B2` ; demi-boîte 3D `B3` (y vers le bas) projetée par `proj` (caméra `YAW`, `PIT`, `C3`). Échelle `PM` (O = 140 pm = rayon 11).
- Modèle par onglet (`MOD['2d']`, `MOD['3d']`, `cur()`), même code en 2D et 3D (`m.D`) : `newModel`, `fillWater`, `addCrystal` (réseau `DIMS`, motif (i+j+k) mod n), `step` (Langevin ; eau : u = axe O → milieu des H, v = axe des H ; ions libres ; recrutement de la couche d'hydratation `sh2` / `dSh` ; départ des ions : taux `R2` / `R3` selon le nombre de voisins `nbCount`, `wNear`, électroneutralité, cap des sels peu solubles).
- Dessin : `scene` (positions écran, eau proche des ions), `bonds` (ponts H : H···O < 33 et alignement > 0,82 ; ion-dipôle), `drawModel` (sprites ombrés en cache `spr`, tri en profondeur en 3D, eau libre pâle derrière en 3D, traits noirs transparents), `drawLoupe` (même dessin agrandi ×`LZ`, découpé, δ affichés, légende `loupeInfo`), `header` (formule, nom, équation, θ).
- Vue élève : copie du château d'eau / ébullition, envoi toutes les 40 ms (`lastE`), état compact (positions arrondies) ; pointeur `PTR` (scène seulement).
- Écriture à la main : bloc commun en fin de script, `INKZ.sc().k = TAB` (traits propres à chaque vue).

## Contrôles de référence (Playwright, 1280×800)
- Pas d'erreur JS ; NaCℓ 2D dissous aux trois quarts en ~2 min à ×1, 3D en ~1 min ; AgCℓ : 1 Ag⁺ + 1 Cℓ⁻ en solution, le cristal reste.
- Loupe sur un Cℓ⁻ hydraté : un H de chaque molécule tourné vers l'ion ; sur un Na⁺ : O tourné vers l'ion.
- Tests : `__M()` modèle courant, `__step(n)` pas de 1/120 s.

## Historique
- 1.0.0 (10.12.2026) : première version.
