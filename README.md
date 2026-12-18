# The Rise of the Fallen Slim

Jeu mobile en pixel art : match-3 (on fait glisser les cases), capture de monstres avec une étoile, et une tour à gravir palier par palier.

## Jouer

Le jeu tient dans un seul fichier : `index.html`. Il n'y a rien à installer.

- **Sur ordinateur** : ouvre `index.html` dans un navigateur.
- **Sur téléphone** : ouvre le lien GitHub Pages du dépôt, s'il est activé (voir ci-dessous). Sinon, télécharge `index.html` et ouvre-le dans le navigateur du téléphone.

La progression (or, objets, œufs, équipe, bestiaire) est sauvegardée dans le navigateur.

## Contenu

- `index.html` : le jeu complet. Les sprites, la police et les décors y sont intégrés.
- `assets/sprites/` : les sprites du jeu en PNG (monstres, camp, interface, effets, objets).
- `assets/logo.webp` : le logo du titre.
- `src/` : les sources qui servent à construire `index.html` (voir « Modifier le jeu »).

## Règles en bref

- Aligne 3 cases d'un même élément pour attaquer. Le cristal équipé renforce un élément (×1,5).
- Capture un monstre affaibli en lui lançant une étoile.
- Chaque palier compte 3 salles, et la 3ᵉ salle a un gardien.
- Le feu de camp coûte une torche. Il soigne, attire un marchand et fait couver les œufs (en temps réel).
- Slim garde 3 monstres au plus. Un monstre qui meurt est perdu, Garou aussi (jusqu'à la prochaine ascension).
- En combat, le sac contient les potions (+40 PV pour Slim) et les élixirs (tous les PV d'un monstre).
- Si Slim meurt, il retourne au bas de la tour.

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
  - `camp.js` : feu de camp, marchand, couveuse.
  - `spr.js` : chargement des sprites, icônes, descriptions des objets.
  - `c.js` : écran titre et démarrage.
- `src/patch7.py` à `src/patch17.py` : ils assemblent les fichiers ci-dessus puis appliquent, dans l'ordre, les modifications faites ensuite (équilibrage, tutoriel, Garou, sac…). Chaque patch remplace un morceau de texte exact et s'arrête avec une erreur si ce morceau a changé.
- `src/build.py` : intègre les images (`spr2/`, `rooms/`, `wolf/`, `slim.webp`) et la police (`font/`) dans `index.html`.
- `src/live_edits.json` : petits réglages de position des monstres.

Pour un petit changement, le plus simple est de modifier le fichier de `src/p7/` concerné, puis de relancer `sh src/build.sh`. Si le build s'arrête sur un `AssertionError` dans un patch, c'est que le texte que ce patch cherche a été modifié : adapte le patch (ou applique ta modification dans un nouveau patch, comme `patch18.py`, ajouté à la fin de `build.sh`).

Pense à pousser à la fois `src/` et le nouvel `index.html`.
