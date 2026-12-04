# Reprise du projet

## Où on en est (4 décembre 2026)

`titrage-acide-base/index.html` est utilisable en classe. Il est publié :
- sur GitHub Pages : https://simulations.truan.ch/titrage-acide-base/ (l'ancienne adresse …/titrage/ redirige)
- comme artefact claude.ai privé de Pascal : https://claude.ai/artifact/Nhp2GKSdpDtYPsHskThgCM (slug `afc2a410-165e-458a-8c0a-ac0b1dcb314e`), à republier avec le même fichier après chaque changement tant qu'il sert.

### Fonctions du titrage
- Acide titré par une base ou l'inverse ; titré dans le bécher, titrant dans la burette.
- ~90 substances groupées (acides forts, monoacides, polyacides, ions acides ; bases fortes, monobases, polybases, ions basiques), plus « Autre » : formule + charge + pKa saisis (premier composant seulement).
- Mélanges : « + Ajouter un composant » ; les réactions sont ordonnées par force (pKa), les volumes d'équivalence s'additionnent.
- 13 indicateurs du tableau de Pascal ; couleur de la solution = couleur relevée au pH courant.
- Burette de 10, 25, 50 ou 100 mL (réglage, défaut 50 mL) : graduations, curseur, limites et avertissements suivent.
- Versement : − / + (1 goutte = 0,05 mL, 0,1, 0,5, 1, 5 mL), robinet cliquable (sur le dessin ou bouton, 3 débits en boutons), curseur 0–V burette (quand on avance avec le curseur, le robinet du dessin s'ouvre et des gouttes tombent ; il se referme 0,4 s après le dernier mouvement ou quand on recule), Annuler, Recommencer. Reculer efface les mesures au-delà.
- Affichage : Montage / Courbe / Les deux ; plein écran ; réglages dans un tiroir ; options du graphique en boutons toujours visibles (courbe théorique, équivalences, zone de virage, dérivée |dpH/dV|, espèces, équations).
- La courbe théorique, la dérivée et les espèces ne sont tracées que jusqu'au volume versé (toujours).
- Espèces : traits pleins épais, décalés de 3,2 px chacun pour rester visibles quand ils se superposent ; transparence réglable (défaut 50 %). La marge droite (axe %) est toujours réservée pour que le graphique ne bouge pas.
- Équations moléculaires par étape, espèces colorées comme leurs courbes ; étape en cours mise en évidence.
- Les mêmes équations s'affichent aussi sur le graphique (bouton « Équations », `eqOnGraph`) : la première dès 0 mL, les suivantes dès que leur zone commence ; toujours sur une ligne, polices fixes (16 px, étiquettes 12 px) ; position fixe pendant le titrage : centrée sur sa zone (peut déborder sur les zones voisines), du côté de la courbe théorique où il y a le plus de place, à 6 px de la courbe ; positions calculées une fois pour toutes les étapes (dans l'ordre), en évitant de chevaucher une autre équation et de couper la courbe (candidats : au-dessus / au-dessous de la courbe, au-dessus / au-dessous des équations déjà placées) ; si la place manque, seuls les blocs raccourcissent (70 → 55 → 40 → 25 px) ; étapes terminées atténuées ; fond blanc à 78 %.
- Blocs de pourcentage (bouton « % ») : au-dessus de chaque espèce du couple titré, bloc de sa couleur, hauteur max 70 px proportionnelle à son pourcentage **analytique** dans son couple, et non à l'équilibre réel (les courbes « Espèces » restent, elles, à l'équilibre). Calcul (`anaState`) : le titrant versé réagit totalement (pas d'autoprotolyse de l'eau ni de dissociation propre des acides), mais se répartit entre les couples selon leurs Ka, via un « pH virtuel » p tel que Σ n·(avancement à p) = n(titrant) ; OH⁻/H₂O compté avec pKa 15,74. Conséquences : HCℓ à 0 mL = 100 % ; un acide seul progresse linéairement entre ses PE ; deux acides de pKa proches réagissent en même temps (ex. HCOOH + CH₃COOH). L'équation d'une étape apparaît dès que son avancement dépasse 0,3 % ; toutes les étapes en cours (entre 0,3 et 99,7 %) sont en plein, les autres atténuées (graphique et bande), pourcentage arrondi écrit. Au-dessus du titrant : seulement après le dernier PE, bloc gris « excès » avec la concentration du titrant en excès (mol/L) = (V − V_PE) · c_titrant · nH⁺ / V_total, hauteur = excès / concentration totale du couple titré (max 100 %). Même transparence que les courbes d'espèces.
- Tableau des points remarquables (départ, demi-équivalences, équivalences, indicateurs adaptés) ; les indicateurs proposés sont des boutons : un clic choisit cet indicateur (sans recommencer le titrage), le choisi est mis en évidence.
- Axes : cadre noir 2,5 px, graduations noires sortantes, chiffres noirs 17 px, titres d'axes en gras 17 px. Axe x : « V <titrant> <c> M (mL) ».
- Échelle du pH : automatique par défaut (`autoY` : entiers englobant la courbe théorique sur tout l'axe des volumes, donc stable pendant le titrage, recalculée à chaque changement de réglage) ; réglable à la main (de / à), boutons « Automatique » et « 0 à 14 » ; courbes, zone de virage, espèces et points découpés au cadre ; graduations tous les 1 (0,5 si l'écart ≤ 4).
- Étiquette des espèces titrées sur le graphique (`titLabel`) : une ligne par composant, en gras 20 px, couleur de l'espèce, petits titres « Titré » (ou « Titrés ») et « Titrant » ; « CH₃COOH 0,1 M, 20 mL  pKa 4,75 » ; pour un mélange, une accolade englobe les titrés avec le volume en regard ; pour une base « CO₃²⁻ 0,1 M  pKa 10,25 ; 6,35 (pKb 3,75 ; 7,65) », base forte « OH⁻ … base forte » ; puis le titrant (« NaOH 0,1 M  base forte », « HCℓ … acide fort », ou pKa pour un titrant faible) ; toujours en haut, à gauche, au milieu ou à droite selon l'endroit où la courbe théorique gêne le moins ; les équations l'évitent. Zones cliquables (`HITS`, actions `act`) : la concentration ouvre les réglages sur le champ de concentration correspondant (titré, composant ou titrant), le volume (ou celui de l'accolade) sur le volume du titré, le reste d'une ligne ouvre le panneau de choix de l'espèce ; « + ajouter un titré » (très pâle) ajoute un composant et ouvre son choix (`openField`, `addRow`).
- Export : bouton « ⬇ Excel » = classeur .xlsx sur le modèle de Pascal (`outils/donnees/modele_excel.xlsx` : feuille V / pH + graphique en nuage de points, titre « Titrage de … mL d'une solution de … par … M », axe « Volume de … M [mL] », bornes adaptées) avec les **mesures** (points versés). Généré dans le navigateur sans bibliothèque : parties XML du modèle dans la constante `XLT` (régénérer avec `outils/extraire_modele_excel.py`), zip non compressé (`zip`, `CRC`). Le téléchargement ne marche pas dans l'aperçu claude.ai (bloqué) mais marche sur le site et en local. Bouton « Copier les points » : V et pH séparés par tabulation, à coller dans un tableur.
- Barre d'options (par défaut : courbe théorique, zone de virage, équivalences, dérivée et espèces décochées ; équations sous l'animation et sur le graphique avec % cochées) : Courbe théorique, Équivalences, Zone de virage, Dérivée, Espèces | « Équations : » sous l'animation / sur le graphique / avec les % (ce dernier grisé si « sur le graphique » est décoché). La case `oE` reste dans le DOM, cachée et toujours cochée.

## Choix des substances et de l'indicateur
Chaque case montre l'espèce active (ion ou molécule : CO₃²⁻, OH⁻, NH₄⁺, CH₃COOH…, via `ionOf`), puis le nom et le composé utilisé entre parenthèses (Na₂CO₃…). Listes classées par force décroissante : acides forts puis acides faibles par premier pKa croissant ; bases fortes puis bases faibles par premier pKb croissant (pKb = 14 − pKa du couple conjugué ; OH⁻ compté fort). Chaque case affiche les pKa (ou pKb) de tous les protons échangés, « fort(e) » pour les acides/bases forts (`pK()`).
Pas de liste déroulante native (très lente dans OpenBoard) : les `<select>` restent dans le DOM comme réserve de valeurs mais sont masqués ; un bouton ouvre un panneau (`picker`, `openPk`) avec toutes les options en grille, groupées, avec recherche. `syncAll()` met à jour les libellés (appelé dans `readParams`). Idem pour le débit du robinet (boutons radio).

## Organisation du code (`titrage-acide-base/index.html`)
Un seul fichier, dans l'ordre : CSS commun → sections HTML (chacune avec son `<style>`) → un `<script>` final entre `{ }` :
1. `IND` : indicateurs (141 couleurs hex de pH 0 à 14 + zones), généré par `outils/extraire_indicateurs.py`.
2. `FAM` : couples (z = charge de la forme la plus protonée, p = pKa, −20 = fort, s = formes, w = eau hors calcul).
3. `SUB` : substances `[groupe, nom, formule, a/b, nb H⁺ échangés, composants]` ; un composant est `[stœchiométrie, clé FAM ou ion spectateur « Na⁺ »]`.
4. Modèle (`/*MODEL*/`) : `frac` (fractions molaires), `charge` (électroneutralité), `solve` (dichotomie sur le pH), `sysAt`, `pHat`.
5. `readParams` : composants, étapes triées par pKa, volumes d'équivalence `EQ`, équations `EQS`, courbe théorique `TH`, couleurs `S.col`.
6. Équations : `compounds` (assemble ions → formules de sels), `eqns(substance)`, `showEq`.
7. `custom()` : substance saisie par l'utilisateur.
8. Dessin : `draw` (canvas), `update` (montage SVG + lectures), burette `buretteTicks`.

## Procédures
- **Tester** : Playwright headless (`python3` + `playwright`) : ouvrir `file://…/titrage-acide-base/index.html`, vérifier `pageerror`, faire des captures. Contrôles de référence (20 mL, tout à 0,1 M) : CH₃COOH/NaOH → pH 2,88 / 4,75 / 8,72 ; H₂SO₄/NaOH → un seul saut à 40 mL (pH 7,29) ; Na₂CO₃/HCℓ → 11,62 / 8,30 (20 mL) ; HCℓ + CH₃COOH / NaOH → équivalences 20 et 40 mL.
- **Régénérer les indicateurs** : `python3 outils/extraire_indicateurs.py` puis recopier `outils/donnees/indicateurs.json` dans la constante `IND`.
- **Publier** : commit sur `main` → GitHub Pages se met à jour. Domaine personnalisé `simulations.truan.ch` (fichier `CNAME` à la racine, ne pas le supprimer ; DNS : CNAME `simulations` → `protobock.github.io`). L'ancienne adresse protobock.github.io/simulations-chimie/ redirige.

## Idées en attente
- Signaler dans le tableau les équivalences sans saut visible (pKa trop proches).
- Saisie personnalisée aussi pour la burette et les composants ajoutés.
- Autres simulations possibles : pH et dilution, tampons, dosage redox, piles.
