# L'ébullition — reprise

Partie commune (branches, versions, tests, publication) : `docs/reprise.md`.

## Où on en est (9 décembre 2026, version 1.0.5)
Créée le 9.12.2026 (demande de Pascal : « formation d'une bulle dans de l'eau qui bout. Échelle macro et surtout échelle micro »). En production depuis le 9.12.2026 (1.0.5, copie des fichiers sur main, sans la distillation). Aperçu : lien raw.githack figé du commit.

### Fonctions
- 1.0.9 (Pascal, 12.12.2026, disposition commune, voir docs/contexte.md) : carte « Commandes » (`section.card.cmd`) en tête du volet de gauche : Pause, Recommencer, vitesse (1 s = …) ; options du haut en interrupteurs (`label.tg`) ; cases du volet en interrupteurs (`label.tg.tgr`). Ids inchangés.
- 1.0.8 (Pascal, 12.12.2026, en production le 12.12) : deux gros plans au choix (onglets du haut, `VIEW` = `fond` / `surf`, `setView`) : « fond » (naissance d'une bulle, comme avant) et « surface » (`MS`, `GS`, `sstep`, `lposS`, `drawSurf`, surface `SURF`) : évaporation / condensation à la surface à toute température (vapeur au-dessus ∝ psat(θ), air au-dessus si « Rayure et air ») ; à l'ébullition, une bulle de vapeur monte, soulève une pellicule d'eau qui s'amincit (écartement qui conserve l'aire) puis éclate : la vapeur part vers le haut, la pellicule se retire et le trou se referme (0,8 s). Loupe du bécher à la surface. Synchronisé dans la vue élève ; traits « ✎ Écrire » propres à chaque gros plan.
- 1.0.7 (Pascal, 12.12.2026, en production le 12.12) : commandes directement sur la plaque (`PB`, `plateHit`, `setPw`) : interrupteur (synchronisé avec la case), − / + (pas de 50 W), bouton tournant à glisser ou à la molette ; la puissance est affichée sur la plaque. Le volet garde ses réglages.
- 1.0.6 (Pascal, 12.12.2026, en production le 12.12) : plus de fond jaune clair dans la bulle (même fond que l'eau).
- 1.0.5 (Pascal) : option « Évap. / condens. » (`oEv`, décochée par défaut) qui montre les anneaux d'évaporation et de condensation et leur légende.
- 1.0.4 (Pascal, « supprimer » le cadre des pressions) : option « Pressions » décochée par défaut ; barres raccourcies (ne touchent plus les valeurs).
- 1.0.3 (Pascal) : vue élève synchronisée à chaque image (`elSend` dans `loop`, demande de Pascal, exception à la règle des 25 images/s comme la centrifugation) ; la bulle qui sort par le haut cesse progressivement d'écarter le liquide ; au détachement, plus de molécules liquides qui apparaissent d'un coup sous la bulle : écartement interpolé en 0,8 s entre la bulle accrochée (`M.rise.c0`, `attMap`) et la bulle qui monte.
- 1.0.2 (Pascal) : option « Eau en bleu » (`oBg`, décochée : fond blanc dans le gros plan) ; « Molécules rapides » décochée par défaut ; sans « Rayure et air », pas non plus de bulles d'air dans le bécher ; agitation du liquide nettement croissante avec θ (`AGV` vitesse 0,4 → 1,2 entre 20 et 100 °C, `AGA` amplitude).
- 1.0.1 (retours de Pascal) : vue élève sans le volet de gauche (scène seule) ; option « Rayure et air » (`oRy`, `CRV()`, décochée par défaut : fond lisse, ni rayure ni air dans le gros plan, pression de l'air nulle) ; option « Contour des bulles » (`oCt`, décochée par défaut) ; vapeur plus rapide (260 px/s à 100 °C, air 200) ; molécules d'eau plus petites (O 7 px, H 4 px, grille `SP` = 27) ; plus de graphique θ = f(t) (`.cvg` masqué, historique gardé).
- Scène unique (monde 1200 × 640) : à gauche le bécher (400 mL d'eau, 600 mL, Ø 8,5 cm, `PXMM`) sur une plaque chauffante, thermomètre, loupe sur le site 0 ; à droite le gros plan moléculaire au fond (`MX0`…`MY1`, paroi `WALL`, rayure `CX`, `RC`, `CD`). Graphique θ = f(t) en bas (θ éb en pointillé, θ du fond en option).
- Bilan thermique (`step`, temps simulé accéléré par `SPEED` : 1 s = 1 s / 10 s / 30 s / 1 min) : m·c·dθ/dt = P − 1,2 W/K·(θ − 20) ; au-delà de θ éb, l'énergie en trop vaporise l'eau (LV = 2257 J/g) ; si θ > θ éb + 0,5 (pression baissée), retour à θ éb en ≈ 8 s (ébullition brusque). Arrêt à moins de 60 g d'eau. θ du fond `Tw` = θ + 14·(P/1000 W)^0,7, limité à θ éb + 3 + 6·P/1000 W pendant l'ébullition.
- Pression extérieure (panneau de boutons `PRES`) : pompe à vide 100 hPa, Everest 314, Jungfraujoch 662, Nyon 966, niveau de la mer 1013 (défaut), autocuiseur 1813 ; modifiable à tout moment. θ éb = inverse de `psat` (Antoine, bisection).
- Air dissous `S.c` (relatif à 20 °C, 1013 hPa) : se dégage quand il dépasse `sat(θ, P)` → petites bulles d'air sur le fond et les parois (`S.ab`), dès ≈ 40 °C.
- Bulles de vapeur du bécher (`bstep`, temps réel) : 11 sites (rayures de rayon `rc` 6–46 µm, site 0 = 10 µm sous la loupe) ; un site est actif si psat(θ fond) > P + ρgh + 2σ/rc. Bulles qui montent : recondensées (implosent) si l'eau est sous θ éb (« chant »), sinon grossissent et éclatent à la surface. Buée au-dessus de l'eau chaude (légende : gouttelettes liquides, la vapeur est invisible).
- Gros plan (`mstep`, temps réel « ralenti ») : poche de gaz de taille `M.s` dans la rayure → calotte → bulle (`capGeo`), détachement à `SMAX` puis bulle qui monte (`M.rise`, se recondense si l'eau est sous θ éb). ds/dt ∝ P dedans − P autour, avec P dedans = psat(θ fond) + air (`M.nA`·(RC/s)³) et P autour = P ext + eau + tension superficielle (2σ/r, r = rayon de courbure ramené à `rc`). Barres « Pressions » (`drawPress`).
- Molécules : eau liquide sur grille déterministe `G` (même dans la vue élève), agitation (`M.ph` ∝ √T), écartées autour des bulles par une transformation qui conserve l'aire (`mapOut`, anisotrope pour la bulle accrochée). Gaz : H₂O, N₂, O₂ (`M.g`) en nombre ∝ pression partielle × aire (densité ≈ 10 fois exagérée), évaporation (anneau orange, molécule rapide de préférence) / condensation (bleu), échanges permanents à l'équilibre. Air dissous dessiné (N₂, O₂) parmi l'eau (`M.air`). Option « Molécules rapides » (halo orange, fraction 0,05·exp(−ΔvapH/R·(1/T − 1/373))), « Liaisons H » (pointillés, moins nombreuses à chaud).
- Vue élève (copie de la distillation) : `#eleve`, synchro à chaque image depuis 1.0.3 (`elState` / `elApply`, S et M entiers, historique seulement s'il change), la fenêtre élève prolonge le mouvement des molécules entre deux messages ; pointeur rouge, plein écran, figer.
- Écriture à la main « ✎ Écrire » (bloc commun, `INKZ` : scène `cv`, graphique `#gr`, volet `.side`).
- Test : `window.__S()`, `__M()`, `__press()`, `__step(n,dt)` (bilan thermique), `__mstep(n,dt)` (bulles et gros plan).

### Contrôles de référence (600 W, 1013 hPa)
- Bulles d'air vers 40–60 °C ; bulles de vapeur au fond qui se recondensent dès θ ≈ 94 °C ; ébullition à 100,0 °C après ≈ 4 min 30 s ; palier, ≈ 0,22 g/s vaporisés.
- Pompe à vide (100 hPa) sur de l'eau à 80 °C, plaque éteinte : ébullition brusque, θ descend à 45,8 °C.

## Idées / à faire
- Retours de Pascal sur la 1.0.0.
- Possibles : récipient très lisse (retard à l'ébullition, ébullition explosive) et pierre ponce ; cocotte-minute ; courbe de pression de vapeur psat(θ) avec le point de fonctionnement.
