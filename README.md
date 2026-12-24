# The Rise of the Fallen Pod

Jeu mobile en pixel art SF : match-3 (on fait glisser les cellules), piratage d'ennemis avec une puce, et une station orbitale à remonter pont par pont. Le héros, Pod, est un petit robot de maintenance à jetpack.

La direction du jeu est décrite dans `BIBLE-SF.md` (univers, textes, DA, combat V2 en § 0).

## Jouer

Le jeu tient dans un seul fichier : `index.html`. Il n'y a rien à installer.

- **Sur ordinateur** : ouvre `index.html` dans un navigateur.
- **Sur téléphone** : ouvre le lien GitHub Pages du dépôt, s'il est activé (voir ci-dessous). Sinon, télécharge `index.html` et ouvre-le dans le navigateur du téléphone.

La progression (crédits, objets, plans 3D, équipe, skins, base de données, ascension en cours) est sauvegardée dans le navigateur.

## Contenu

- `index.html` : le jeu complet. Les sprites, la police et les décors y sont intégrés.
- `assets/sprites/` : les sprites du jeu en PNG (monstres, camp, interface, effets, objets).
- `assets/logo.webp` : le logo du titre.
- `src/` : les sources qui servent à construire `index.html` (voir « Modifier le jeu »).

## Règles en bref

- Aligne 3 cellules d'un même élément (Plasma, Cryo, Ion, Bio) sur la grille 6×4 : elles chargent la jauge **Puissance** (7 crans). Le skin porté peut accélérer la charge.
- **TIR** : appui court = 1 cran ; appui maintenu 0,6 s, à partir de 2 crans = toute la jauge, bien plus fort. Le tir prend l'élément le plus présent dans la jauge (×2,5 sur la faiblesse) et ne coûte pas de coup.
- **Scan** : révèle la faiblesse, l'attaque et les PV d'un ennemi. Gratuit, une fois par ennemi.
- **Attaque ennemie** : glisse dans la moitié basse de l'écran ou touche ESQUIVE, autant que tu veux (0 dégât). Une esquive lancée quand le cadre touche le bouton est parfaite : Pod contre-attaque par un tir simple gratuit. BLOQUER : un appui te protège jusqu'au coup suivant (dégâts ÷ 2). La roue ouvre les réglages : son, orbes daltonien, main gauche ou droite, temps d'esquive, aide.
- **Dynamo** : amélioration permanente vendue par le marchand (3 niveaux). La Puissance remonte seule, d'au plus 1 cran entre deux échanges.
- Pirate un ennemi affaibli en lui lançant une puce.
- Chaque pont compte 3 salles, et la 3ᵉ salle a un gardien.
- **Boss 01**, au bout du pont 3 : il dort dans sa cuve pendant 12 échanges et n'attaque pas. Vaincu avant son réveil, il donne un plan 3D rare. Sinon il se réveille : il frappe fort et change de faiblesse.
- **Robot de départ** : Orange, Bleu ou Vert, avec la même capacité. Les deux autres se débloquent aux niveaux 5 et 10.
- Le mode veille coûte une cellule d'énergie. Il répare l'équipe, permet d'appeler un marchand par radio et d'imprimer des unités à partir de plans 3D (1 h ou 3 h, même jeu fermé).
- Pod garde 3 unités au plus. Une unité détruite est perdue, Cerbère aussi (jusqu'à la prochaine ascension).
- En combat, la soute contient les kits de réparation (+40 PV pour Pod) et les nano-gels (tous les PV d'une unité).
- Si Pod est hors service, il redémarre au sas d'arrimage.

## Modifier le jeu

Ne modifie pas `index.html` à la main : il est **généré** à partir du dossier `src/`, et ta modification serait écrasée à la prochaine construction.

Il faut Python 3 (aucune bibliothèque à installer). Pour reconstruire le jeu :

```bash
sh src/build.sh
```

Le script régénère `index.html` à la racine du dépôt. Ouvre-le ensuite dans un navigateur pour tester.

### Où se trouve quoi

- `src/template_v7.html` : la page de base (HTML, CSS, structure).
- `src/p7/` : le code du jeu en JavaScript.
  - `a.js` : plateau de runes, combat, interface du haut.
  - `b.js` : monstres, capture, paliers, fenêtres, tutoriel.
  - `camp.js` : mode veille, marchand, imprimante 3D.
  - `spr.js` : chargement des sprites, icônes, descriptions des objets.
  - `c.js` : écran titre et démarrage.
- `src/patch7.py` à `src/patch43.py` : ils assemblent les fichiers ci-dessus puis appliquent, dans l'ordre, les modifications faites ensuite (équilibrage, tutoriel, Cerbère, soute…). Chaque patch remplace un morceau de texte exact et s'arrête avec une erreur si ce morceau a changé.
- `src/patch19.py` : le robot remplace Slim (animations pose, attaque, dégâts, rafales, tir chargé).
- `src/patch20.py` : textes SF. `src/patch21.py` : interface SF (palette, police monospace, châssis, décors animés). `src/patch22.py` : Surcharge (retirée par le patch 24), icônes de cellules, icône de station.
- `src/patch24.py` : combat V2, tour du joueur (grille, Puissance, TIR, Scan, équilibrage). `src/patch25.py` : tour ennemi (rythmes, esquive, défense). `src/patch26.py` : esquive des deux côtés et Dynamo. `src/patch27.py` : écran de combat des maquettes (216 × 384 px natifs, agrandis par un facteur entier), bouton Bloquer, mode gaucher. `src/patch28.py` : cube de test, tutoriels cathodiques, fenêtres claires. `src/patch29.py` : lisibilité de la scène et des fenêtres. `src/patch30.py` : skins, niveaux et migration des anciennes sauvegardes (table `SKINS` : niveau et effet de chaque skin ; `xpNeed` : courbe d'XP). `src/patch31.py` : écran titre, mode veille (équipe, marchand par radio, imprimante 3D, réveil) et liste défilante `Roll`, commune aux skins, au menu, à l'équipe et aux achats. `src/patch32.py` : logo animé (`drawLogo`), décors des ponts et portes, Boss 01, alliés en cubes, scène de veille (`sleepScene`). `src/patch33.py` : choix du robot de départ, sur l'écran Skin. `src/patch34.py` : tutoriel ORBES animé. `src/patch35.py` : esquive libre et garde tenue (réglages : `DK`). `src/patch36.py` : Pod avance de gauche à droite (`leaveDeck`, `comeIn`, positions `ROOM_X`). `src/patch37.py` : le skin choisi s'applique tout de suite (`curSkin`, `aff`). `src/patch38.py` : écrans « LES 4 ORBES » (`FOUR`) et « ORBES SPÉCIAUX » (`SPECIAL`, scène `drawSpecial`), nom de la faiblesse. `src/patch39.py` : modules des ennemis (`MODS`, `pickMods`) et orbe instable (réglages : `UN`). `src/patch40.py` : missions (`MIS`, `BOSS_MIS`) et onglet Missions. `src/patch41.py` : bouton « Changer » (`changeMission`) et mission « Bloque 5 coups ». `src/patch42.py` : effets des tirs et de la contre-attaque (`TIR`). `src/patch43.py` : ponts en trois plans, lumières, poussières et étincelles, réglés par `src/ui_pont/N.json`. Pour l'instant, les ennemis et les alliés sont des cubes de test : pour revoir leurs dessins, mets `FOE_TEST` à 0 dans `patch28.py` et reconstruis.
- `src/ui_assets.py` : recopie les images d'interface depuis `../ASSETS` (à relancer seulement si elles changent). `src/robot_d.json` : durées des images du robot, affichées par `robot_sheets.py`.
- Réglages du Boss 01, en tête de sa partie dans `patch32.py` : `BOSS.life` (PV), `BOSS_MOVES` (échanges avant le réveil), `BOSS_MIN` (PV minimum au réveil), `BOSS_ATK` (force de la phase 2).
- `src/scene_assets.py` : prépare les images de la porte du sas, du boss et de la veille dans `src/ui_dec/`, depuis `../ASSETS`. Il demande Pillow et ne sert que si ces images changent.
- `src/robot_sheets.py` : convertit les GIF des robots (`../Robot <couleur>/`) en planches `spr2/robot_<couleur>.webp`. Il demande Pillow (`pip install pillow`) et ne sert que si les GIF changent.
- `src/build.py` : intègre les images (`spr2/`, `rooms/`, `wolf/`, `ui*/`, `slim.webp`) et la police dans `index.html`.
- `src/live_edits.json` : petits réglages de position des monstres.

Pour un petit changement, le plus simple est de modifier le fichier de `src/p7/` concerné, puis de relancer `sh src/build.sh`. Si le build s'arrête sur un `AssertionError` dans un patch, c'est que le texte que ce patch cherche a été modifié : adapte le patch (ou applique ta modification dans un nouveau patch, comme `patch43.py`, ajouté à la fin de `build.sh`).

Pense à pousser à la fois `src/` et le nouvel `index.html`.

## Crédits

Effets des tirs Plasma, Cryo, Ion et de la contre-attaque : [pixelfx](https://github.com/patch-gg/pixelfx), © 2026 Patch et Hugo Duprez, licence MIT, images modifiées. Textes complets : `LICENSE-pixelfx.txt` et `NOTICE-pixelfx.md`.
