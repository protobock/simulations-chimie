# La distillation — reprise

Partie commune (branches, versions, tests, publication) : `docs/reprise.md`.

## Où on en est (8 décembre 2026, version 1.0.0)
Créée le 8.12.2026 (demande de Pascal : « distillation simple et distillation sur colonne Vigreux, deux onglets »). Pas encore en production. Aperçu : lien raw.githack figé du commit (pas d'artefact claude.ai).

### Fonctions
- Deux onglets (`TAB` = `sim` / `vig`), un état par onglet (`ST`) ; même mélange dans les deux (changer d'onglet garde l'état si mélange et composition sont les mêmes, sinon recommence).
- Mélanges (`MIX`, panneau de boutons) : sulfate de cuivre (aq) 0,3 mol/L (soluté non volatil, couleur qui fonce), vin rouge 12 % vol, eau + éthanol (curseur 10–80 % vol), cyclohexane + toluène (curseur). 150 mL dans un ballon de 250 mL. Curseur bloqué une fois le chauffage commencé.
- Équilibre liquide-vapeur (`buildEq`, tabulé 801 points) : Raoult modifiée, pressions d'Antoine, γ de Van Laar pour éthanol-eau (azéotrope ≈ 78,2 °C, x ≈ 0,89), idéal pour cyclohexane-toluène. Solution de CuSO₄ : eau seule volatile, ébullioscopie (i ≈ 2).
- Chauffage (`step`, pas de 0,25 s) : chauffe-ballon jusqu'à `PMAX` = 300 W ; pertes du ballon 0,4 W/K ; montée en température puis ébullition (vapeur `Vb`). La vapeur chauffe d'abord le verre du col / de la colonne (front `f`, capacité `Cp`), pertes `kL`·(θ−20) condensées en reflux. Distillat `D` = vapeur − reflux ; taux de reflux R = reflux / D.
- Composition du distillat (`solveXD`) : `Np` plateaux théoriques au-dessus du ballon (simple : 0 ; Vigreux : 3) avec la droite opératoire de rectification (reflux R). Thermomètre en tête : point de rosée de la vapeur (constante de temps 3 s), bulbe au niveau de la sortie latérale.
- « Réglage automatique (≈ 1 goutte/s) » (`aOn`, par défaut) : la puissance s'ajuste pour 1 goutte (0,05 mL) par seconde → comparaison équitable simple / Vigreux. Sans réglage automatique : curseur de puissance ; débit trop fort dans la Vigreux → message « peu de reflux ».
- Éprouvettes de 25 mL (8 au plus), « Changer d'éprouvette » ; changement automatique quand elle est pleine. Tableau des fractions (V, plage de θ de la vapeur, composition si « Compositions »). Arrêt automatique du chauffage à moins de 8 mL dans le ballon (« on ne distille jamais à sec ») ou quand tout est plein.
- Eau de refroidissement (case) : sans eau, la vapeur s'échappe (comptée « vapeur perdue »).
- Graphique : θ en tête = f(volume distillé), bandes des fractions, Teb des corps purs, θ du ballon (option), courbe de l'autre onglet en gris (même mélange) pour comparer.
- Vue élève (copie du château d'eau) : `#eleve`, synchro 25 fois par seconde (`elState` / `elApply`, historique envoyé seulement s'il change), pointeur rouge, plein écran, figer.
- Test : `window.__S()` (état), `window.__step(n,dt)` (avance sans affichage).

### Contrôles de référence (réglage automatique)
- Eau + éthanol 40 % vol : simple → θ en tête 84 °C montant progressivement à 100 °C, premier distillat ≈ 77 % vol ; Vigreux → palier ≈ 79,5 °C jusqu'à ≈ 45 mL (≈ 88 % vol), puis saut vers 100 °C.
- CuSO₄ : θ en tête 100,0 °C, distillat sans cuivre, ballon jusqu'à ≈ 104 °C en fin (concentration).
- Cyclohexane + toluène 40 % vol : simple 96 → 109 °C ; Vigreux ≈ 86 °C au début (≈ 90 % vol).

Depuis 1.0.1 (9.12.2026, sur dev) : écriture à la main « ✎ Écrire » comme le titrage (bloc commun et `INKZ` : voir `docs/reprise.md`, Écriture à la main), aussi dans la vue élève.

## Idées / à faire
- Retours de Pascal sur la 1.0.0 (lecture de la demande, choix des mélanges, vitesse).
- Possibles : diagramme isobare (courbes d'ébullition et de rosée) avec les étapes de la colonne ; densité / test à l'allumette des fractions.

- 1.0.2 (Pascal, 12.12.2026, disposition commune, voir docs/contexte.md) : carte « Commandes » (`section.card.cmd`) en tête du volet de gauche : Pause, Recommencer, vitesse (1 s = …) ; options du haut en interrupteurs (`label.tg`) ; cases du volet en interrupteurs (`label.tg.tgr`). Ids inchangés.
