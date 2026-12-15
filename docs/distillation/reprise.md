# La distillation — reprise

Partie commune (branches, versions, tests, publication) : `docs/reprise.md`.

## Où on en est (15 décembre 2026, version 1.0.9)
- 1.0.9 : correction (vue élève sans instantanés).
Créée le 8.12.2026 (demande de Pascal : « distillation simple et distillation sur colonne Vigreux, deux onglets »). Pas encore en production. Aperçu : lien raw.githack figé du commit (pas d'artefact claude.ai).

### Fonctions
- 1.0.8 (Pascal, 15.12.2026) : sonde au-dessus du front de vapeur → T = 20 °C (ambiante). Démarrage progressif du distillat : quand la vapeur atteint la tête, elle chauffe d'abord la sortie latérale et le haut du réfrigérant (`S.g` 0 → 1, capacité 200 J/K) ; débit = débit plein × g² ; vapeur et gouttes du réfrigérant suivent g. Curseur de temps en bas de la scène (`#sT`, `.tbar`, masqué en vue élève) : instantanés de S toutes les 5 s simulées (`SNAPDT`, `S.snap`, `snapStr`) ; le déplacer met en pause et restaure l'instant (`goTime`) ; l'enregistrement complet est gardé (`S.hAll`) tant qu'on ne relance pas, relancer efface la suite.
- 1.0.7 (Pascal, 15.12.2026, règle pour toutes les simulations) : température notée T partout (plus de T).
- 1.0.6 (Pascal, 15.12.2026) : défauts : vin rouge, réglage automatique désactivé, 150 W, graphique masqué (les interrupteurs du graphique, `.gro`, sont masqués avec lui). Vitesses 5 s, 10 s, 30 s, 1 min (défaut), 2 min. Témoin « En marche / Pause » (`#runb`) en haut à droite, aussi dans la vue élève, et bouton pause / reprendre sur le chauffe-ballon (`PB.pl`). Afficheurs : compositions en 15 px gras ; « tête de colonne » ; afficheur « bout de l'allonge » = composition de ce qui coule (`S.xd`), sans volume. Front de vapeur = front de condensation (gouttelettes sur la paroi juste sous le front) ; le thermomètre de tête monte dès que le front atteint le bulbe (`fb`, constante de temps 1,5 s). Géométrie (`geo`) : sortie latérale, réfrigérant et début de l'allonge sur une même droite (pente 15° simple, 25° Vigreux), éprouvette sous l'allonge (`G.AX`) ; col / colonne ouverts en bas (tube sans bord, rodages ouverts `joint(…, iw)`). Monde 890 px de large.
- 1.0.5 (Pascal) : couleurs de température (1.0.4, `oT`, `tcol`, `tRange`) supprimées à sa demande.
- 1.0.4 (Pascal, 15.12.2026) : afficheur du distillat à côté de l'éprouvette en cours (volume, composition) ; interrupteur « Couleurs T » (`oT`, par défaut) : liquide du ballon et intérieur du col / de la colonne colorés selon T (`tcol`, bleu → rouge, échelle `tRange` = Teb(A) − 4 … Teb(B) + 4 °C, CuSO₄ 90–105 °C ; T le long de la colonne = `probeAt`), barre de légende en haut à droite ; afficheur en tête relié au bulbe (bas du thermomètre), à sa hauteur quand la place le permet.
- 1.0.3 (Pascal, 15.12.2026) : colonne de Vigreux plus longue (≈ 260 px, `Np` = 4 plateaux, `kL` = 0,7 W/K, `Cp` = 130 J/K) ; monde de hauteur variable selon l'onglet (`H`, `YO` dans `resize` : Vigreux −80…560, simple 110…560). Interrupteur « Graphique » (`oGr`, classe `.nogr` sur `#stw`). Commandes sur le chauffe-ballon (`PB`, `PY`, `hitC`, `setPw`) : interrupteur, − / + (10 W), bouton tournant (glisser, molette) ; y toucher coupe le réglage automatique. Puissance en W (curseur 30–300 W). « Changer d'éprouvette » dans la carte Commandes (`.acts`). Ballon à deux cols : sonde de température du mélange dans le col latéral ; afficheurs numériques sombres (`disp`, style de l'ébullition) : T en tête + composition de la vapeur, T du mélange + composition du liquide (compositions si « Compositions », activé par défaut). Sonde mobile (`oS`, `S.py`, glisser verticalement) : T et compositions de la vapeur (et du liquide qui redescend, Vigreux) à toute hauteur du col / de la colonne, d'après le profil des plateaux (`profile`, `S.pr`, `S.xdp`, `probeAt`) ; au-dessus du front de vapeur : « pas de vapeur ». Verre retouché (reflets, rodages `joint`, tuyaux d'eau).
- Deux onglets (`TAB` = `sim` / `vig`), un état par onglet (`ST`) ; même mélange dans les deux (changer d'onglet garde l'état si mélange et composition sont les mêmes, sinon recommence).
- Mélanges (`MIX`, panneau de boutons) : sulfate de cuivre (aq) 0,3 mol/L (soluté non volatil, couleur qui fonce), vin rouge 12 % vol, eau + éthanol (curseur 10–80 % vol), cyclohexane + toluène (curseur). 150 mL dans un ballon de 250 mL. Curseur bloqué une fois le chauffage commencé.
- Équilibre liquide-vapeur (`buildEq`, tabulé 801 points) : Raoult modifiée, pressions d'Antoine, γ de Van Laar pour éthanol-eau (azéotrope ≈ 78,2 °C, x ≈ 0,89), idéal pour cyclohexane-toluène. Solution de CuSO₄ : eau seule volatile, ébullioscopie (i ≈ 2).
- Chauffage (`step`, pas de 0,25 s) : chauffe-ballon jusqu'à `PMAX` = 300 W ; pertes du ballon 0,4 W/K ; montée en température puis ébullition (vapeur `Vb`). La vapeur chauffe d'abord le verre du col / de la colonne (front `f`, capacité `Cp`), pertes `kL`·(T−20) condensées en reflux. Distillat `D` = vapeur − reflux ; taux de reflux R = reflux / D.
- Composition du distillat (`solveXD`) : `Np` plateaux théoriques au-dessus du ballon (simple : 0 ; Vigreux : 4 depuis 1.0.3) avec la droite opératoire de rectification (reflux R). Thermomètre en tête : point de rosée de la vapeur (constante de temps 3 s), bulbe au niveau de la sortie latérale.
- « Réglage automatique (≈ 1 goutte/s) » (`aOn`, par défaut) : la puissance s'ajuste pour 1 goutte (0,05 mL) par seconde → comparaison équitable simple / Vigreux. Sans réglage automatique : curseur de puissance ; débit trop fort dans la Vigreux → message « peu de reflux ».
- Éprouvettes de 25 mL (8 au plus), « Changer d'éprouvette » ; changement automatique quand elle est pleine. Tableau des fractions (V, plage de T de la vapeur, composition si « Compositions »). Arrêt automatique du chauffage à moins de 8 mL dans le ballon (« on ne distille jamais à sec ») ou quand tout est plein.
- Eau de refroidissement (case) : sans eau, la vapeur s'échappe (comptée « vapeur perdue »).
- Graphique : T en tête = f(volume distillé), bandes des fractions, Teb des corps purs, T du ballon (option), courbe de l'autre onglet en gris (même mélange) pour comparer.
- Vue élève (copie du château d'eau) : `#eleve`, synchro 25 fois par seconde (`elState` / `elApply`, historique envoyé seulement s'il change), pointeur rouge, plein écran, figer.
- Test : `window.__S()` (état), `window.__step(n,dt)` (avance sans affichage).

### Contrôles de référence (réglage automatique)
- Eau + éthanol 40 % vol : simple → T en tête 84 °C montant progressivement à 100 °C, premier distillat ≈ 77 % vol ; Vigreux (1.0.3) → palier ≈ 79 °C jusqu'à ≈ 45 mL (≈ 90 % vol), puis saut vers 100 °C.
- CuSO₄ : T en tête 100,0 °C, distillat sans cuivre, ballon jusqu'à ≈ 104 °C en fin (concentration).
- Cyclohexane + toluène 40 % vol : simple 96 → 109 °C ; Vigreux (1.0.3) ≈ 83,5 °C au début (≈ 94 % vol).

Depuis 1.0.1 (9.12.2026, sur dev) : écriture à la main « ✎ Écrire » comme le titrage (bloc commun et `INKZ` : voir `docs/reprise.md`, Écriture à la main), aussi dans la vue élève.

## Idées / à faire
- Retours de Pascal sur la 1.0.0 (lecture de la demande, choix des mélanges, vitesse).
- Possibles : diagramme isobare (courbes d'ébullition et de rosée) avec les étapes de la colonne ; densité / test à l'allumette des fractions.

- 1.0.2 (Pascal, 12.12.2026, disposition commune, voir docs/contexte.md) : carte « Commandes » (`section.card.cmd`) en tête du volet de gauche : Pause, Recommencer, vitesse (1 s = …) ; options du haut en interrupteurs (`label.tg`) ; cases du volet en interrupteurs (`label.tg.tgr`). Ids inchangés.
