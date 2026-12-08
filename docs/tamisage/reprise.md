# Le tamisage — reprise

Partie commune (branches, versions, tests, publication) : `docs/reprise.md`.

## Où on en est (8 décembre 2026, version 1.0.1)
Créée le 8.12.2026 sur `dev`, pas encore en production. Aperçu : lien raw.githack figé du commit (pas d'artefact claude.ai).

### Fonctions (1.0.0)
- Mélanges (`MIXES`, panneau de boutons) : constituants avec diamètres `d0`–`d1` (mm, tirage log-uniforme) et masse (g). Grains tirés jusqu'à couvrir `AREA` px² ; masse de chaque grain ∝ d³.
- Tamis 4 / 2 / 1 / 0,5 / 0,25 mm (cases `s<m>`, `SEL`), empilés en colonne posée en bas (`S.trays`, dernier = fond). Cases bloquées une fois le mélange versé (« Vider »).
- Tas de grains : carte des hauteurs par tamis (`layout`), positions cibles `tx`,`ty` ; chute libre puis glissement (`step`).
- « Verser » : grains lâchés en 70 images au-dessus du tamis du haut. « Agiter » : `SHAKE` = 300 images ; la colonne oscille ; ségrégation (petits grains échangés vers le bas) ; un grain passe s'il est plus petit que l'ouverture et proche de la toile, probabilité 0,08·√(1−(d/m)²) par image ; le tas s'étale.
- Vue de dessus (option, clic sur un tamis de la colonne, `S.sel`) : toile à l'échelle, **échelle fixe** `TVK` = 25 px/mm pour tous les tamis (1.0.1, demande de Pascal ; fenêtre de 12 mm), jusqu'à 160 grains à l'échelle, poussière (rayon < 1,2 px) en points de sa couleur, barre d'échelle.
- Pesée (canevas, `drawPe`) : masse et % par fraction, barres empilées par constituant (échelle = plus grande fraction), total.
- Observation (`obsText`) : % de chaque constituant par fraction ; verdict séparés (≥ 99,5 %), presque séparés (≥ 95 %), pas séparés / incomplet + autre méthode (`hint`) ; « agitez encore » si > 1 % de la masse peut encore passer.
- Test : `window.__S()` renvoie l'état.

### Contrôles de référence
Gravier + sable, tamis 4 mm, une agitation : 120 g / 80 g, « séparés ». Fer + soufre, tamis 0,25, deux agitations : « presque séparés ». Sel + sable : « pas séparés ».

## Idées / à faire
- Retours de Pascal sur la 1.0.0.
- Vue élève (si demandée) : 25 images/s et pointeur (règle commune).
