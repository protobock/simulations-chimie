# La centrifugation du sang — reprise

Partie commune (branches, versions, tests, publication) : `docs/reprise.md`.

## Où on en est (9 décembre 2026, version 1.0.13)
Production du 9 décembre 2026 : toutes les simulations sauf la distillation (copie des fichiers sur main, puis main fusionné dans dev).
Créée le 8.12.2026. Version 1.0.13 en production le 9 décembre 2026 (https://simulations.truan.ch/centrifugation/), sans la distillation (copie des fichiers sur main, puis main fusionné dans dev).

### Fonctions
- 1.0.14 (Pascal, 12.12.2026, disposition commune, voir docs/contexte.md) : carte « Commandes » (`section.card.cmd`) en tête du volet de gauche : ancienne carte Actions (Lancer, Arrêter, Tubes neufs) ; options du haut en interrupteurs (`label.tg`) ; cases du volet en interrupteurs (`label.tg.tgr`). Ids inchangés.
- 1.0.13 (Pascal) : portoir et tube vu de côté intervertis : portoir au milieu (`RKX` dès 517), tube vu de côté à droite (`TX` = 835).
- 1.0.12 (Pascal) : 3D, bras bien reliés : bras du bord du moyeu (rayon 15) à une traverse, deux branches jusqu'aux axes de bascule de part et d'autre du godet (`beam`, `P3`).
- 1.0.11 (Pascal) : **vue 3D orientable** (case « Vue 3D », cochée par défaut ; décochée = vue de dessus + coupe d'avant), comme le tamisage 1.0.6 : `prj` (perspective, `V3.a` lacet, `V3.b` inclinaison, `V3.z` zoom), carrosserie cylindrique (`RO3`, cuve `RI3`, fond `YF3`) ouverte devant (`wall`, `band`, tranches), axe du moteur, rotor (`drawRotor3` : bras, godets `cyl3` qui basculent selon `swing`, tubes avec profil en 24 tranches, bouchons, axes de bascule ; tri par profondeur autour du moyeu), traînée floue. Glisser hors d'un tube = tourner la vue, molette ou pincement = zoom. Les tubes se déposent aussi dans la vue 3D (`tubeMid3`, `bp` en 3D). Vue élève : angle et zoom (`v3`) et case 3D transmis.
- 1.0.10 : numéro de version distinct après la fusion de deux 1.0.9 (✎ Écrire, autre fil ; portoir, ce fil). Écriture vérifiée : un trait sur le portoir ne déplace pas les tubes.
- 1.0.9 (Pascal) : on place soi-même les tubes. Portoir à droite (`drawRack`, `RKX`, `RS` = 1,25) : 4 tubes de sang (un par échantillon, n° 1 à 4) et 4 tubes d'eau (5 à 8). Glisser un tube (`DRAG`) dans la vue de dessus → godet libre le plus proche, ou cliquer le tube (`PICK`) puis le godet ; retour au portoir de la même façon. Petite animation (`FLY`, `flyTo` : arc, changement d'échelle, le tube « descend » dans le godet). Chaque tube de sang a son profil (`TUBES[i].phi`, `pf`, `t`) ; seuls les tubes dans les godets sont centrifugés (au repos : tous). Le tube de sang choisi (`SEL`, clic) est montré de côté. Équilibre : `balanced()` (godets opposés tous deux occupés ou vides) ; sinon vibration. Boutons d'échantillon et case « Tube d'équilibrage » supprimés ; « Nouveau tube » → « Tubes neufs ». Scène élargie (W = 1100). Vue élève : tubes, glisser et animations transmis.
- 1.0.8 (Pascal) : la séparation se fait aussi pendant le démarrage et l'arrêt (`rampSed`), avec l'accélération du moment √(1+a²) g : elle commence doucement et ralentit jusqu'à l'arrêt. Montée et descente de la vitesse (1,5 s chacune) comptées dans la durée choisie (`runEnd()` raccourcit le plateau) ; bascule lente : ≈ 15 s simulées, non comptées.
- 1.0.7 (Pascal) : vue élève synchronisée **à chaque image** (`elSend()` dans `loop`, demande de Pascal : pleine vitesse, au lieu de 25 images/s). Vue de dessus plus réaliste, aux mêmes dimensions que la coupe (`QV` = 0,62) : carrosserie, cuve en inox (dégradé), bras avec fourche et axes de bascule, godets dont l'ouverture (ellipse) et le corps couché suivent l'angle θ, tubes avec reflet, bouchon vu de dessus, moyeu et écrou, traînée floue (6 copies) quand le rotor tourne vite.
- 1.0.6 (Pascal) : coupe animée : 4 bras à l'azimut `S.ang` + k·90° (même angle que la vue de dessus), projection de face avec obliquité E = 0,12, raccourci des godets selon l'angle, dessin de l'arrière vers l'avant ; flèche Forces sur le tube de sang quand il est de profil.
- 1.0.5 (Pascal) : option « Échelle en % » décochée par défaut.
- 1.0.4 (Pascal) : bascule régulière : au démarrage, l'angle des godets croît linéairement jusqu'à 88° (`TH1`) en 4 s (vitesse `nOf(θ)`), puis la vitesse monte à la consigne en 1,5 s ; arrêt inverse (remplace les rampes de 1.0.2).
- 1.0.3 (Pascal) : tableau « Mesure des couches » et bouton « Mesurer » supprimés (l'hématocrite reste dans l'Observation et sur l'échelle en %).
- 1.0.2 (Pascal) : afficheur (tr/min, g, chrono) supprimé ; démarrage lent (`acc` : 0 → 150 tr/min en 3,5 s puis consigne en 1,5 s ; `dec` symétrique, 150 → 0 en 3 s) ; bascule des godets réaliste `swing(n)` : tan θ = ω²r/g ; coupe : tubes aux proportions du tube vu de côté (`TWC`, `TLC`, `AIRC`), pivots rapprochés de l'axe.
- 1.0.1 (Pascal) : coupe de côté (`drawCut`, sous la vue de dessus réduite `SC` = 0,64) : carrosserie, couvercle, cuve, moteur, axe, bras ; godets qui basculent de la verticale à l'horizontale avec la vitesse (`sw` = rpm/300), tube de sang coloré selon le profil, tube d'eau en face ; flèche de rotation ; option Forces : flèche vers l'extérieur.
- Échantillons (`SMPS`, boutons) : normal, anémie, polyglobulie, tube sec (caillot). Couleur du bouchon : EDTA violet, tube sec rouge.
- Centrifugeuse : vitesses `SPDS` (repos = 1 g, 500 à 4000 tr/min), durées `DURS` (1 min à 24 h), rotor `RROT` = 10 cm, `rcf(n)`. Case « Tube d'équilibrage en face » : sans elle, le rotor vibre et s'arrête (`ph` = `wob` puis `dec2`, `S.msg='unbal'`).
- Phases `S.ph` : `idle`, `acc` (1,2 s), `run` (durée simulée parcourue en `RUN` = 8 s), `dec` (1,5 s). Les centrifugations s'ajoutent (`S.tsim`) jusqu'à « Nouveau tube ».
- Sédimentation : `S.phi` (160 tranches, fraction volumique des globules), `sedStep` (Godunov, flux unimodal, maximum `PST`), `advance(min, G)` avec sous-pas CFL. Plaquettes : profondeur clarifiée `S.pf`.
- Couches (`layers`) : plasma φ < 0,02, zone trouble, culot φ > 0,8 φm ; séparation terminée si < 2 % des globules en suspension.
- Dessin : afficheur (tr/min, g, chrono), rotor vu de dessus (godets qui se couchent, tube coloré selon le profil, tube d'eau en face), tube vu de côté (échelle 0–100 %, couche leucocytaire, voile de plaquettes, légendes), tableau « Mesure des couches » (bouton Mesurer : mL, %, hématocrite et valeurs usuelles ; sérum expliqué pour le tube sec). Option Forces : flèche vers l'extérieur / vers le fond du tube.
- Vue élève (`#eleve`, synchro à chaque image depuis 1.0.7, pointeur `PTR`) copiée du tamisage.
- Tests : `window.__S()` (état), `window.__T(n, g)` (n minutes à g, tubes dans les godets).

### Contrôles de référence (`__T`)
3000 tr/min (1006 g), 10 min : séparé, Ht 45 / 30 / 60 %. 2000 tr/min 10 min : normal presque, anémie séparée, polyglobulie non. 1000 tr/min 10 min : incomplet. Repos 24 h : ≈ 16 mm de plasma, incomplet.

Depuis 1.0.9 (9.12.2026, en production le 9.12) : écriture à la main « ✎ Écrire » comme le titrage (bloc commun et `INKZ` : voir `docs/reprise.md`, Écriture à la main), aussi dans la vue élève.

## Idées / à faire
- Retours de Pascal sur la 1.0.0.
- Loupe sur les cellules ; centrifugation douce → plasma riche en plaquettes puis forte → plasma pauvre.
