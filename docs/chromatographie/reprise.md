# Chromatographie sur papier — reprise

Fichier : `chromatographie/index.html` (un seul fichier). Version 1.0.2, sur `dev` (pas en production). Carte sur l'accueil de `dev` : à retirer de l'index si on publie l'accueil avant elle.

## Organisation du code
- Données : `ELU` (Rf par % d'éthanol, `tr` = traînée), `xEt` (fraction de molécules d'éthanol).
- Onglets `TAB` : a (macro + micro), m, u ; monde 440 et 600 × 712 côte à côte.
- Macro : `S` = {ph : prep / run / fin, t, f : front en cm depuis le départ} ; `frontAt` (√t), `paperImg` (absorption des deux colorants point par point : le vert vient de la superposition), `ruler` (distances et Rf), témoins `oTe`.
- Micro `M` : `d` = 6 colorants (états A fixé, R départ, D dissous, T fixation), `w` = éluant (eau / éthanol, Langevin + contacts, écoulement `U`), `E` = trajet de l'éluant. `stepMic` : un colorant se fixe quand son trajet dépasse Rf·E de `dl` (tiré au hasard) et repart quand il est en retard de `dl` : la moyenne converge vers le Rf. Aucune molécule créée ni supprimée : passage d'un bord à l'autre hors de la fenêtre ; au départ l'éluant attend sous la fenêtre et entre quand le front atteint la ligne de départ.
- `links` : H des –OH du papier ou de l'éluant proches d'un groupe chargé.
- La vue micro continue après la fin de la partie macro (front à 8 cm).
- Vue élève : état complet à 25 images/s, pointeur. Écriture : bloc commun (`INKZ.sc().k = TAB`).

## Contrôles de référence (Playwright, 1280×720 et 1366×768)
- Pas d'erreur JS ; après `__run(75)`, `__mob('j')` / `__mob('b')` à moins de 0,1 des Rf ; 100 % : 0 et 0.
- Tests : `__run(s)`, `__S()`, `__M()`, `__links()`, `__el()` / `__elA()`.

## Historique
- 1.0.2 (23.12.2026, demande de Pascal) : barre du bas marche / pause, Temps, Vitesse (bloc commun `DRL` / `tlTick` / `tlGo`, `docs/contexte.md`), synchronisée avec la carte Commandes ; reculer met en pause, relancer recalcule la suite ; temps = `S.c`, continue après l'arrivée du front.
- 1.0.1 (23.12.2026, demande de Pascal) : bouton marche / pause commun (`.ri`, `docs/contexte.md`) : vert, triangle clignotant, « En marche » ; orange, deux traits, « Pause » au lieu de « ▶ Démarrer / ⏸ Pause ».
- 1.0.0 (23.12.2026) : première version.
