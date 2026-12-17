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

## Règles en bref

- Aligne 3 cases d'un même élément pour attaquer. Le cristal équipé renforce un élément (×1,5).
- Capture un monstre affaibli en lui lançant une étoile.
- Chaque palier compte 3 salles, et la 3ᵉ salle a un gardien.
- Le feu de camp coûte une torche. Il soigne, attire un marchand et fait couver les œufs (en temps réel).
- Un allié qui meurt est perdu pour toujours, sauf si tu as un élixir.
- Si Slim meurt, il retourne au bas de la tour.
