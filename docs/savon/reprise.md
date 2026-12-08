# Action lavante du savon — reprise

Partie commune (branches, versions, tests, publication) : `docs/reprise.md`.

## Où on en est (8 décembre 2026, version 1.0.0)

Version 1.0.0 de `savon/index.html` sur `dev` (pas encore en production).

### Fonctions
- Vue schématique à l'échelle des molécules (canvas, monde logique 1000 × 640 : air, eau, tissu ; `SURF`, `FAB`). Tache d'huile en demi-disque sur le tissu (`STAIN_R`).
- Molécule de savon = tête rouge (–COO⁻, « − » si « Charges des têtes ») + queue en zigzag (`drawMol`) ; ions Na⁺ optionnels (violet).
- « Ajouter du savon » : +15 molécules (`ADD`, max `MAXM` = 240) et autant de Na⁺. Chaque molécule libre rejoint la place libre la plus proche (`assign`, toutes les 4 images) : surface de l'eau (tête dans l'eau, queue dans l'air, `S.surf`, écart `SURF_STEP`) ou bord de l'huile (queue dans l'huile). Quand il n'y a plus de place libre, les molécules libres forment des micelles de `NMIC` = 12 (`makeMic`, `findSpot`) ; moins de 12 restent isolées.
- « Frotter / agiter » (`shake`, `endShake`) : sans savon → message ; tache couverte à moins de 90 % ou pas assez de molécules pour entourer les gouttelettes → message ; sinon la tache se soulève (`S.lift`) puis se divise en `NDROP` = 3 gouttelettes de même aire (`split`, `dropR`), entourées de savon. Si une gouttelette manque de molécules et qu'aucune n'est libre, une micelle se défait.
- Micelles et gouttelettes : mouvement brownien lent, se repoussent (têtes chargées).
- « Rincer à l'eau » (`rinse`, 200 images) : courant vers la droite qui emporte tout (molécules, micelles, gouttelettes, Na⁺) ; la tache reste si elle ne s'est pas détachée.
- Panneau : Observation (texte selon l'état, `obsText`, compteurs surface / huile / micelles / isolées) et carte de la molécule (stéarate de sodium, queue hydrophobe / tête hydrophile).
- Options : Ions Na⁺, Charges des têtes, Légendes, Pause.
- Test : `window.__S()` renvoie l'état.

## Idées / à faire
- Retours de Pascal sur la 1.0.0.
