# Reprise du projet — partie commune

## Simulations

| Dossier | État | Version | Docs |
|---|---|---|---|
| `titrage-acide-base/` | utilisable en classe, en production | 2.0.5 | `docs/titrage-acide-base/` |
| `dilution/` | utilisable, en production | 1.0.22 | `docs/dilution/` |
| `savon/` | utilisable, en production (1.0.16) ; 1.0.18 sur dev | 1.0.18 | `docs/savon/` |
| `chateau-eau/` | utilisable, en production (1.0.14) ; 1.0.16 sur dev | 1.0.16 | `docs/chateau-eau/` |
| `tamisage/` | utilisable, en production | 1.0.16 | `docs/tamisage/` |
| `centrifugation/` | utilisable, en production | 1.0.14 | `docs/centrifugation/` |
| `ebullition/` | utilisable, en production (1.0.16) ; 1.0.19 sur dev | 1.0.20 | `docs/ebullition/` |
| `distillation/` | en production (3.0.11) ; 3.0.14 sur dev | 3.0.14 | `docs/distillation/` |
| `dissolution/` | utilisable, en production (1.0.14) ; 1.0.16 sur dev | 1.0.16 | `docs/dissolution/` |
| `extraction/` | en développement (dev) | 1.0.3 | `docs/extraction/` |
| `soxhlet/` | utilisable, en production (1.0.15) ; 1.0.16 sur dev | 1.0.16 | `docs/soxhlet/` |
| `chromatographie/` | en développement (dev) | 1.0.2 | `docs/chromatographie/` |

Page d'accueil `index.html` : une carte par simulation (`<div class="card">` : icône SVG en ligne `.ico`, lien `a.open` (nouvel onglet) qui couvre toute la carte, puis `<details class="more">` fermé par défaut : « Détails » montre la description et le bouton `a.dl` « Télécharger » avec `download="<dossier>.html"`). Sous les cartes : section « Mode d'emploi » repliée (`<details class="aide">`, liste `dl`) : ouvrir, hors ligne, vue élève, écrire (limites), stylet et deux écrans, plein écran, données ; à tenir à jour si ces fonctions changent. Pas de mention d'OpenBoard sur l'accueil (Pascal, 9.12.2026). Site : https://simulations.truan.ch/

## Organisation
```
index.html                    page d'accueil (liste des simulations)
<dossier>/index.html          une simulation = un seul fichier (HTML + CSS + JS + données)
docs/reprise.md, contexte.md  partie commune
docs/<dossier>/               reprise.md et contexte.md propres à la simulation
outils/<dossier>/             scripts et données de préparation propres à la simulation
titrage/index.html            redirection de l'ancienne adresse du titrage
CNAME, .nojekyll              GitHub Pages (ne pas supprimer)
```

## Procédures
- **Branches** : travailler sur `dev` (`git pull --rebase` avant de commencer et avant de pousser) ; `main` = site des collègues, mis à jour seulement sur demande de Pascal : `git checkout main && git merge --ff-only dev && git push`, puis revenir sur `dev`.
- **Version** : chaque modification d'une simulation incrémente sa constante `VERSION` (affichée dans la simulation) ; donner à Pascal le lien figé `https://raw.githack.com/protobock/simulations-chimie/<sha complet>/<dossier>/index.html`.
- **Aperçu claude.ai** : chaque simulation peut avoir un artefact claude.ai privé de Pascal (slug noté dans `docs/<dossier>/reprise.md`), republié avec le même fichier après chaque changement. Un artefact appartient au compte qui l'a créé : une autre conversation peut le republier tant qu'elle a les outils d'artefact ; sinon en créer un nouveau et noter son slug.
- **Tester** : Playwright headless (`python3` + `playwright`) : ouvrir `file://…/<dossier>/index.html`, vérifier `pageerror`, faire des captures (1366×768 au moins : écran de classe). Contrôles de référence propres à chaque simulation dans ses docs.
- **Publier** : GitHub Pages publie `main` à la racine. Domaine `simulations.truan.ch` (fichier `CNAME` ; DNS : CNAME `simulations` → `protobock.github.io`). L'ancienne adresse protobock.github.io/simulations-chimie/ redirige.

## Nouvelle simulation
1. Choisir un dossier court en minuscules avec tirets (ex. `dilution-ph`) : il devient l'adresse `simulations.truan.ch/<dossier>/`.
2. Créer `<dossier>/index.html` autonome : `<html lang="fr">`, `color-scheme:light`, police IBM Plex Sans (Google Fonts, comme le titrage), constante `VERSION='1.0.0'` affichée, cadre d'erreur JS visible (`#jserr`, voir le titrage).
3. Créer `docs/<dossier>/reprise.md` et `docs/<dossier>/contexte.md` ; scripts éventuels dans `outils/<dossier>/`.
4. Ajouter une carte dans `index.html` (copier une carte existante : icône SVG, lien, bouton Télécharger), une ligne dans `README.md` et dans le tableau ci-dessus.
5. Ajouter l'écriture à la main (voir plus bas) : copier le bloc d'une simulation à canevas et adapter `INKZ`.
6. Réutiliser le style et les conventions du titrage (couleurs de groupes, panneaux de choix) et la disposition commune (carte « Commandes » en tête du volet de gauche, options en interrupteurs : voir `docs/contexte.md`, modèle : dissolution) pour que les élèves retrouvent leurs repères ; copier le code utile plutôt que créer un fichier partagé (règle du fichier unique).

## Vue élève (règle de Pascal, 8.12.2026)
Chaque fois qu'une simulation a une vue élève (2e fenêtre pour le projecteur) : synchronisation à **25 images/s** et **pointeur** de l'enseignant visible chez les élèves (voir le château d'eau).

## Écriture à la main (toutes les simulations, 9.12.2026)
Bouton « ✎ Écrire » (`#bink`, barre du haut) dans toutes les simulations : même calque, même barre et mêmes gestes que le titrage 2.0.0 (voir `docs/titrage-acide-base/reprise.md`) : 4 couleurs, fin / épais, gomme (traits touchés, ou bouton gomme du stylet), ↶, ✕ Tout, ⇅, ✓ Terminer / Échap ; paume ignorée dès qu'un stylet a servi ; traits gardés hors mode écriture (« ✕ Effacer l'écriture »), pas mémorisés au rechargement.
Hors titrage, un seul bloc de code identique (copié, règle du fichier unique), placé à la fin du script, configuré par `INKZ` juste avant : `sc()` = scène {el, k (onglet `TAB` ou ''), tf() → {ox,oy,sx,sy}} (canevas : coordonnées du monde via `K`, `OX`, `OY` ; dilution : SVG via `getScreenCTM`), `r` = graphiques (`#gr` : fractions, petit trait `R` à forme gardée), `h` = `.side` (chemin de l'élément + taille de police), sinon `v` (fenêtre). Trait sur un onglet ou une carte non affichés : masqué. Redessin à chaque `resize`/`scroll`/`fullscreenchange` et toutes les 250 ms s'il y a des traits.
Vue élève : message `{inkEl}` (tous les traits à chaque changement, à une nouvelle fenêtre, au dévoilement et toutes les 5 s ; le trait en cours toutes les 40 ms), reçu par un écouteur propre au bloc ; rien n'est envoyé quand la vue est figée.

## Compatibilité (OpenBoard / QtWebEngine)
Le navigateur intégré d'OpenBoard (TBI des classes) est un Chromium plus ancien. Donc, dans toutes les simulations :
- pas de `light-dark()` ni de `:has()` pour des états importants (poser des classes en JS) ;
- compléter `ctx.roundRect` s'il manque ;
- pas de liste déroulante native (`<select>` visible) : très lente dans OpenBoard ; utiliser un panneau de boutons ;
- afficher les erreurs JavaScript dans un cadre visible pour que Pascal puisse les signaler ;
- ne pas réécrire le HTML du panneau à chaque image d'animation (seulement s'il change, quelques fois par seconde) : utile mais n'a pas suffi pour les cases à cocher (château d'eau 1.0.9) ;
- cases à cocher : OpenBoard met longtemps à afficher le changement de coche (l'effet est immédiat). Essai abandonné (château d'eau 1.0.10, classe posée en JS) : Pascal garde les cases habituelles.
Détails et problèmes connus par simulation dans ses docs.

## Idées de simulations
pH et dilution, tampons, dosage redox, piles.
