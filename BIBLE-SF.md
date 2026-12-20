# BIBLE SF — « The Rise of the Fallen Pod »

Refonte SF de *The Rise of the Fallen Slim* (repo `game/`, build : `sh src/build.sh`).
Auteur : session Game Designer. Destinataires : Developpeur (intégration) et Graphiste (pixel art).

**Règle d'or :** on garde le cœur du jeu (match-3, capture, ascension par paliers, borne de soin, mort définitive des alliés). On change l'univers, les noms, la DA, et on ajoute **une seule** mécanique propre au robot : la **Surcharge**. Pas d'autre ajout de système dans cette refonte.

---

## 1. Pitch et lore

> Le **Pod P-0D** est un petit robot de maintenance oublié au fond de la **station orbitale Ascension**. L'IA centrale a été corrompue : la station est envahie de drones détraqués et de xéno-créatures. Pour la redémarrer, Pod doit remonter les ponts un par un jusqu'au **Pont de commandement**. Mais **Cerbère**, un méca-chien de garde, bloque le sas d'entrée.

Texte d'intro (remplace celui de `intro()`) :
> L'IA de la station a déraillé et Pod a été mis au rebut.<br>Pour la redémarrer, il doit remonter la **station Ascension**…<br>mais un méca-chien garde le sas.

Titre affiché : **THE RISE OF THE FALLEN POD**. Balise `<title>` idem.
Héros : **Pod** (remplace « Slim » dans tous les textes). Pronom : « il ».

---

## 2. Table de correspondance (texte)

### Concepts
| Fantasy (actuel) | SF (nouveau) | Notes |
|---|---|---|
| Slim | **Pod** | |
| Tour lunaire | **Station Ascension** | « Plan de la station » |
| Palier | **Pont** | « Pont 2 · salle 1/3 », « Gardien du pont 3 » |
| Le parvis (tuto) | **Le sas d'arrimage** | |
| Runes | **Cellules** (du plateau) | « aligne 3 cellules » |
| Étoile (capture) | **Puce de piratage** | court : « puces ». Bouton « Capturer » → **« Pirater »** |
| Capturé ! / Raté ! | **Piraté !** / **Rejeté !** | |
| Monstre capturé → allié | **Unité piratée** | « Rejoint l'escouade » |
| Équipe | **Escouade** | « Pod garde 3 unités au plus » |
| Bestiaire | **Base de données** | titre « Base de données · 3 / 14 » |
| Feu de camp | **Borne de recharge** | soigne, attire un marchand, alimente l'incubateur |
| Torche | **Cellule d'énergie** | « Active une borne de recharge » |
| Potion (+40 PV) | **Kit de réparation** | « +40 PV pour Pod, en combat » |
| Élixir de vie | **Nano-gel** | « Répare tous les PV d'une unité » |
| Œuf commun / rare | **Œuf xéno** / **Œuf xéno rare** | |
| Couveuse | **Incubateur** | éclot « dans l'incubateur » (plus « au-dessus du feu ») |
| Or | **Crédits** | « 30 crédits » |
| Cristal (rouge/bleu/doré/vert) | **Noyau** (Plasma/Cryo/Ion/Bio) | équiper un noyau = **couleur du robot** (rouge/bleu/jaune/vert) |
| Sac (rôle « bag ») | **Soute** | « Soute : butin ×2… mais si elle est détruite, tu perds tout ! » |
| Soigneur | **Réparateur** | |
| Mort | **Détruit** | « X est détruit », « Pod est hors service… » |
| K.O. | **Hors service** (abrév. H.S.) | |
| Super efficace ! | **Critique !** | |
| Mélange ! | **Réinitialisation !** | |
| Combo ×N | **Combo ×N** | inchangé |
| Malédiction / Sortilège / Toile / Poison | voir § 4 | |

### Éléments (`ELEM`, index inchangés)
| idx | Avant | Après | Couleur robot | Icône de cellule |
|---|---|---|---|---|
| 0 | Feu | **Plasma** | rouge | boule de plasma / flamme stylisée orange-rouge |
| 1 | Glace | **Cryo** | bleu | flocon hexagonal cyan (garder la lisibilité actuelle) |
| 2 | Foudre | **Ion** | jaune | éclair jaune (déjà très SF, retouche légère) |
| 3 | Plante | **Bio** | vert | brin d'ADN / hexagone organique vert |

`COLORS` devient `[Plasma→rouge, Cryo→bleu, Ion→jaune, Bio→vert]`, ce qui correspond déjà à `ROBOT_COL` du patch19.

### Monstres (`M`, `SHEET`, `TIERS`, `ROOMS`)
Mêmes stats et capacités. Seuls le nom, le sprite et le texte de capacité changent.

| Actuel | **Nouveau nom** | Concept visuel (brief Graphiste) | Capacité (code) → texte SF |
|---|---|---|---|
| Noctile | **Siphon** | drone volant à ventouses, ailes-pales | drain → *Siphon : récupère la moitié des dégâts qu'il inflige.* |
| Spectrelune | **Holospectre** | hologramme fantôme qui grésille, translucide cyan | fade → *Camouflage : plus dur à pirater (−25 %).* · rôle Réparateur |
| Tisseuse | **Arachnodrone** | araignée mécanique, lance des câbles | web → *Filet magnétique : chaque attaque bloque 2 cellules jusqu'à leur destruction.* |
| Champiflo | **Sporoïde** | champignon mutant bioluminescent dans un bocal brisé | regen → *Spores : regagne 2 PV après chacun de tes coups.* |
| Coffre vorace | **Conteneur vorace** | caisse de fret mimic avec dents de presse | greedy → *Pirate : chaque attaque te vole une puce.* · rôle Soute |
| Golem de cristal | **Colosse blindé** | robot de chantier massif, visière rouge | heavy → *Colosse : attaque rarement, mais très fort.* |
| Rat des égouts | **Rat cyborg** | rat avec implants et queue-câble | quick → *Rapide : attaque tous les 2 coups, moins fort.* |
| Gelée toxique | **Nanovase** | flaque de nanomachines vert acide | poison → *Corrosion : Pod perd 3 PV à chacun de tes 3 coups suivants.* |
| Gélipince | **Crabe cryo** | crabe à carapace de réacteur gelée | shield → *Bouclier : seule sa faiblesse le touche à pleine puissance.* |
| Liche d'opale | **IA corrompue** | tête holographique flottante, câbles, couronne de données | curse → *Virus : chaque attaque convertit jusqu'à 3 cellules de ton élément.* |
| Feu follet | **Plasmoïde** | boule de plasma vivante instable | blink → *Phase : esquive parfois tes attaques (1 sur 5).* |
| Grimoire | **Datacube** | cube de données qui glitche, écrans | scramble → *Glitch : chaque attaque réinitialise le plateau.* |
| Garou | **Cerbère** | méca-chien de garde, gros, mâchoire hydraulique | resist → *Blindage : seul le cryo le blesse vraiment, le reste fait 4× moins.* |
| Drake écarlate | **Drake-X** | dragon mécanique écarlate, boss | rage → *Surchauffe : son attaque augmente de 3 à chaque coup.* |

Faiblesses inchangées (Cerbère reste faible au **Cryo**, donc la leçon du tuto « vise la glace » devient « vise le **cryo** »).
Compagnon : « Garou te rejoint ! » → **« Cerbère rejoint l'escouade ! »**, « dégâts ×3 » inchangé.

### Salles (`ROOMS`) et ponts (`FLOORS`)
| Actuel | **Nouveau** | Décor (brief Graphiste, 800×272) |
|---|---|---|
| La herse (rdc) | **Sas d'arrimage** | porte blindée en losange, hublot sur l'espace |
| Cachots | **Cellules de confinement** | cuves vitrées fissurées, lumière verte |
| Armurerie | **Arsenal** | râteliers d'armes, caisses, néons rouges |
| Les égouts (sous-sol) | **Conduits** | tuyaux, vapeur, grilles au sol |
| Pompes | **Recyclage** | broyeurs, tapis roulant, cuves |
| Citerne | **Réservoir cryo** | cuve géante givrée, brouillard bleu |
| Galerie lunaire (etage-01) | **Galerie d'observation** | grande baie vitrée sur une planète |
| Bibliothèque | **Archives** | baies de serveurs, voyants qui clignotent |
| Observatoire | **Pont de commandement** | fauteuil du capitaine, écran géant, boss |

`FLOORS` : RDC → **Pont inférieur**, Sous-sol → **Soute**, Étage 01 → **Pont supérieur**.

### Marchands
| Actuel | **Nouveau** | Réplique |
|---|---|---|
| Marchand ambulant | **Ferrailleur** | « Pièces neuves, presque. » |
| Alchimiste | **Mécano** | « Un kit ? » |
| Éleveuse | **Xénobiologiste** | « Un œuf xéno ? » |

---

## 3. Mécanique nouvelle : la Surcharge (seul ajout de gameplay)

**Intention.** Le slime était passif. Le robot a un canon : on doit le *sentir* charger. La Surcharge donne une raison de plus de jouer son élément de noyau. Elle utilise l'animation `tir-charge`, qui sinon ne sert qu'aux gros coups.

**Règles.**
- Jauge `S.charge` de 0 à **12**, affichée sous la barre de PV de Pod (fine barre cyan, libellé « Surcharge »).
- Chaque cellule **de l'élément du noyau équipé** détruite ajoute +1. Les autres éléments ne chargent rien.
- Quand la jauge est pleine, au **début de la résolution** du coup suivant, Pod tire automatiquement (anim `tir-charge`, rayon de la couleur du noyau) :
  `dégâts = round((10 + 3 × pont) × (faiblesse ? 2 : 1))`. Ce tir ignore `blink` et `shield`, mais `resist` divise toujours par 4 (Cerbère ne se laisse pas « tricher » au tuto). La jauge retombe à 0.
- Le tir ne peut **pas** achever un monstre au tuto : on garde le plancher de 15 % PV déjà dans `hitFoe`.
- La jauge est conservée d'une salle à l'autre et remise à 0 à la borne de recharge et à la mort.
- Astuce de coach, une seule fois, à la 1ʳᵉ jauge pleine : *« Surcharge pleine ! Ton prochain coup déclenche un **tir chargé**. Les cellules de ton noyau remplissent la jauge. »*

**Équilibrage.** Sur un plateau 7×7 à 4 éléments, on détruit en moyenne ~4 cellules de son élément par coup. Le tir part donc environ tous les 3 coups, soit à peu près au rythme des attaques ennemies (`every` 2-4). Au pont 1, le tir fait 13, ou 26 sur la faiblesse : à peu près l'équivalent d'un bon combo, sans casser la capture (un monstre à 45 PV ne meurt pas d'un seul tir). **À tester** : si la capture devient trop dure (monstres tués avant 40 %), descendre la base à 8. Le joueur doit pouvoir anticiper le tir et *retenir* une capture : la jauge pleine reste visible et clignote.

---

## 4. Animations du robot → actions (validé, patch19 du dev)

| Ligne de la feuille | Anim | Déclencheur |
|---|---|---|
| 0 | `pose` | repos (boucle) |
| 1 | `attaque` (pince) | alignement de 3 ; lancer de puce |
| 3 | `rafales` | alignement de 4, ou plusieurs alignements d'un coup |
| 4 | `tir-charge` | alignement de 5+, cellule spéciale déclenchée, **tir de Surcharge** |
| 2 | `degats` | Pod touché (remplace le clignotement du slime) |

Ajouts demandés : un **flash de bouche du canon** (2-3 px blancs) côté droit sur `rafales` et `tir-charge`, et un rayon de la couleur du noyau jusqu'au monstre sur `tir-charge` (réutiliser `beams`/`flyer`). Les **propulseurs cyan** sont déjà dans le sprite. Ne plus dessiner l'ombre au sol sous Pod (il flotte), ou alors une ombre plus petite et plus pâle.

Pour la mort, on garde la logique « réveil en bas de la station ». Texte : *« Pod est hors service… Il redémarre au sas d'arrimage. »*

---

## 5. Direction artistique

**Mood :** station orbitale abandonnée, pixel art lisible, sombre et froid, éclairée par des néons. Le robot ivoire doit *ressortir* sur tous les décors.

**Palette (tirée de `planche-couleurs.png`)**
| Rôle | Hex |
|---|---|
| Fond appli | `#1a1d26` → `#2b303c` (dégradé), remplace le violet `#0c0b1b` |
| Panneaux | `#2f3542`, bord `#4a5466` |
| Fond plateau (cases) | `#1f2430` / `#262c3a` en damier |
| Accent principal (néon) | cyan `#5ff3ff` (comme les propulseurs) |
| Accent secondaire | ambre `#ffb43a` (alertes, crédits) |
| Danger | `#ff3b5c` (inchangé) |
| Robot ivoire (référence, ne pas réutiliser dans les décors) | `#efe6d2` |
| Texte | `#e8f1ff`, discret `#8fa0b8` |

**Typo.** Retirer `SlimSerif` (gothique). Mettre une police **monospace** pour les titres et boutons (`ui-monospace, Menlo, Consolas, monospace`, majuscules, `letter-spacing:1px`), et `system-ui` pour le corps. Aucun fichier de police à embarquer. Option : une police pixel libre (OFL) si le Graphiste en fournit une.

**Interface.**
- Parchemins (`parchment_*`), bulles et boutons cire ou jade → **panneaux métal** gris-bleu, coins chanfreinés, liseré cyan, vis aux angles. Mêmes dimensions et mêmes slices 9-slice que les fichiers actuels.
- Cadre du plateau (`frameArt`, gothique : pinacles, gemmes violettes) → **châssis de console** : rails en acier, rivets, gemmes remplacées par des **LED cyan**. La police pixel `alphabet` des libellés reste, en cyan.
- Orbes du bas (`orb`) : même forme, teintes ajustées. Libellés : ESCOUADE · PIRATER · FAIBLESSE · DONNÉES. Toutes leurs lettres existent déjà dans `alphabet` (vérifié : ESCOUADE, PIRATER, DONNEES, FAIBLESSE, INCUBATEUR, MARCHAND, REPARTIR). Il manque J, K, W, X, Y, Z, à ajouter seulement si un libellé en a besoin.
- Effets : ajouter de légères **scanlines** sur l'arène (overlay CSS 2 px, opacité 6 %) et remplacer les étoiles de fond violettes par des étoiles blanc-cyan.

**Sons.** Garder le synthé `tone()`. Pour le tir chargé, une rampe montante en `sawtooth` (200 → 900 Hz sur 0,5 s) puis un `square` grave.

---

## 6. Liste des assets pour le Graphiste (ordre de priorité)

Dimensions **identiques** aux fichiers existants de `src/spr2/` et `src/rooms/`, pour que le code ne change pas.

**P1 — sans ça, le jeu n'est pas SF**
1. `rooms/*.webp` ×9 (800×272) : voir le tableau des salles.
2. `logo.png` (677×484) : « THE RISE OF THE FALLEN POD », métal et néon cyan.
3. `capture_star.png` (64×16, 4 frames) + `capture_star_32.png` (128×32) → **puce de piratage**.
4. `campfire.png` (288×48, 6 frames) + `campfire_glow.png` (128×128) → **borne de recharge** animée, halo cyan.
5. `camp_bg.png` (320×320) → baie de maintenance.
6. 9-slices d'interface : `parchment_9slice` (96×96), `parchment_tall` (360×640), `frame_9slice` (48×48), `coach_bubble` (96×48), `bubble` (48×32), `button_wax` et `button_jade` (+ `_pressed`, 96×32).
7. Icônes de cellules : les 4 motifs `RUNES` (dans le code, ~13×13), ou des PNG si plus simple.

**P2 — monstres** (feuilles 6 frames × 2 lignes, mêmes tailles que les actuelles + `_hit`)
`noctile`, `spectrelune`, `tisseuse`, `champiflo`, `coffre_vorace`, `golem_de_cristal`, `rat_des_egouts`, `gelee_toxique`, `gelipince`, `liche_d_opale`, `feu_follet`, `grimoire`, `drake_ecarlate`, `garou` (+ `garou_flee`, `garou_sleep`, et `wolf/wolf.webp` 3528×512 pour Cerbère dans l'arène).
On garde les **noms de fichiers** : seul le contenu change.

**P3 — objets et PNJ**
`torch*` → cellule d'énergie · `potion` → kit de réparation · `life_elixir` → nano-gel · `egg_*`, `egg_hatch` → œufs xéno · `crystal_*` → noyaux · `merchant_*` (+ portraits) → Ferrailleur, Mécano, Xénobiologiste · `orb_icons`, `level_up_banner` (« PONT N »), `super_effective` (« CRITIQUE ! »), `hit_*` (impacts plasma, cryo, ion, bio).

---

## 7. Tâches dev (ordre conseillé, un patch par étape)

1. **patch19** (fait par le dev) : sprite robot et choix d'animation.
2. **patch20 — textes** : toutes les chaînes du § 2. Clés de sauvegarde `slimland-*` → `podland-*`, pour éviter que les anciens noms de monstres cassent le bestiaire. `<title>`, `meta claude:search` et README à jour.
3. **patch21 — DA d'interface** : palette CSS, typo, `frameArt` en console, scanlines, `bg` de secours (étoiles et station), couleurs du plateau.
4. **patch22 — Surcharge** (§ 3) : state `S.charge`, HUD, tir, astuce de coach.
5. Intégrer les assets du Graphiste au fur et à mesure (simple remplacement de fichiers, puis `sh src/build.sh`).

**Critères d'acceptation**
- Aucun mot fantasy restant visible en jeu : vérifier avec `grep -n "Slim\|étoile\|torche\|potion\|feu de camp\|tour\|palier\|rune\|or\b" index.html` sur les chaînes affichées.
- Le tuto se joue jusqu'au bout : Cerbère, leçon cryo, choix pirater ou achever.
- La Surcharge tire environ tous les 3 coups en jouant son élément, et ne tue pas un monstre plein de vie au pont 1.
- Le build est reproductible (`sh src/build.sh` sans erreur) et `index.html` est commité avec `src/`.
