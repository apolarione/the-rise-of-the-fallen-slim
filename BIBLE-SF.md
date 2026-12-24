# BIBLE SF — « The Rise of the Fallen Pod »

Refonte SF de *The Rise of the Fallen Slim* (repo `game/`, build : `sh src/build.sh`).
Auteur : session Game Designer. Destinataires : Developpeur (intégration) et Graphiste (pixel art).

**Règle d'or :** le match-3, le piratage, l'ascension par ponts, les bornes et la perte définitive des alliés restent. Le combat suit la **§ 0 (V2)**, qui prime sur le reste.

---

## 0. V2 : combat et interface (23/12/2026, PRIORITAIRE)

Cette section vient des maquettes de l'utilisateur (`Interface/`) et de ses décisions. **Elle remplace la § 3 (Surcharge), la § 4 (animations) et la § 5 (DA sombre)** partout où elles se contredisent. Les noms, l'univers, les ponts, le piratage et les bornes ne changent pas.

Légende : **[U]** = décidé par l'utilisateur · **[GD]** = choix du Game Designer, modifiable après test.

### 0.1 Boucle de combat (tour par tour) [U]
**Tour du joueur** (sans chrono)
1. Il échange deux orbes voisins, comme aujourd'hui (match-3). Un échange valide = 1 coup.
2. Les orbes détruits **ne blessent plus directement** : ils chargent la jauge **Puissance** [GD].
3. Entre deux échanges, il peut tirer. Un tir ne consomme pas de coup [GD].
4. Chaque coup fait avancer la préparation de l'ennemi, visible sur son sprite et sur le compteur (`every`, inchangé).

**Tour de l'ennemi** (compteur à 0)
L'attaque se joue **en temps réel** et le joueur réagit au bon moment. Puis le tour revient au joueur.

### 0.2 Grille
- Échange et cascades conservés [U]. Format **6 colonnes × 4 lignes, 4 couleurs** [GD], qui tient dans la maquette.
- Simulation de 4000 coups au hasard : 5,9 orbes détruits par coup, 6,5 coups possibles en moyenne, 0,2 % de blocage. Avec 3 couleurs : 11,5 orbes par coup, trop chaotique.
- Les maquettes ne montrent que l'aspect. Leur disposition contient déjà des alignements : ne pas la copier.
- **Orbes** : aspect par défaut = halo lumineux des maquettes, avec un petit symbole au centre [U]. Un réglage **« Daltonien »** affiche à la place le jeu à grands symboles [GD], car ceux du halo ne se distinguent pas en niveaux de gris. Même taille et mêmes noms de fichiers dans les deux jeux. Symboles originaux. Test en gris à 40 px : exigé pour le jeu Daltonien seulement.
- **Orbe aligné** : sombre au repos, couleurs vives une fois aligné [U]. Fichiers `-aligne`. L'état vif s'affiche environ 180 ms avant la destruction, à chaque cascade, pour que le joueur voie ce qu'il a réussi [GD].

### 0.3 Jauge Puissance et TIR
- 7 crans. 1 cran = 3 points. Un orbe = 1 point, ou plus selon le skin (0.5) [GD].
- **Élément du tir = couleur la plus présente dans la jauge** depuis le dernier tir [U]. Égalité : la dernière couleur jouée. La jauge prend la teinte de cet élément.
- **Appui court** : tir simple, coûte 1 cran, anim `attaque`.
- **Appui maintenu** (0,6 s, le bouton se remplit) : tir chargé, vide la jauge, anim `tir-charge`. Dégâts = crans × base × (1 + 0,1 × (crans − 1)). Relâcher trop tôt annule sans rien coûter.
- Faiblesse : ×2. Base de départ : 6 + 2 × pont, à régler avec le bot.
- Jauge vide : bouton TIR grisé. La Surcharge automatique du patch22 est supprimée.

### 0.4 SCAN et ESQUIVE
- **Scan** : anim `scan`, révèle la faiblesse, l'attaque préparée et les PV exacts [U pour la faiblesse]. Une fois par ennemi, gratuit [GD]. Avant le scan, la faiblesse affiche « ? ». Un ennemi déjà dans la base de données est connu d'office.
- **Tour ennemi** : le bouton TIR devient ESQUIVE et Scan disparaît, comme sur la maquette. Le joueur regarde le bas de l'écran : **le bouton doit donc signaler l'attaque lui-même** (contour qui se resserre, son, vibration).
- **Esquive** [U] : glisser vers la gauche au bon moment, fenêtre de 300 ms. 0 dégât et +1 cran. Anim `esquive`.
- **Défense** [GD, l'anim `defense` existe] : appui simple, fenêtre plus large de 500 ms. Dégâts ÷ 2. Choix clair : risque ou sécurité.
- Raté : dégâts pleins, anim `degats`. Une seule tentative par coup, pour empêcher de marteler.
- Chaque ennemi a son propre rythme, fixe et mémorisable. Les gardiens enchaînent 2 ou 3 coups, le boss ajoute une feinte.
- Réglage d'accessibilité : fenêtres ×1,5.
- Une attaque esquivée n'applique pas son effet (vol, corrosion, filet…).

### 0.5 Skins = couleur du robot [U]
Le noyau disparaît, le skin prend sa place. Chaque skin a **un seul** avantage.

| Skin | Effet [GD] |
|---|---|
| Orange (départ) | tous les orbes chargent +12,5 % |
| Rouge / Bleu / Jaune / Vert | les orbes Plasma / Cryo / Ion / Bio chargent +50 % |
| Violet | piratage : +10 points de chance |
| Rose | une esquive réussie rend 3 PV |
| Noir | fenêtre d'esquive +25 % |
| Or (à dessiner) | un tir chargé à 7 crans rend 1 cran |

Orange et les 4 couleurs se valent en moyenne (+50 % sur un orbe sur quatre = +12,5 %). Les skins spéciaux échangent la vitesse de charge contre une capacité : différents, pas plus forts.
Déblocage par niveau (Bleu au niveau 10 sur la maquette). Il faut donc ajouter l'XP et le niveau du joueur.
Texte de l'écran Skin à remplacer, car il dit que les skins sont esthétiques : afficher l'effet du skin choisi. Sur l'écran bloqué : « Débloqué au niveau 10 ».

### 0.6 Interface et DA
- Les 6 maquettes de `Interface/` sont la **référence** : métal clair, ivoire, brun-noir `#2d2523`, cyan `#08ceea`, orange `#d88a40`. La console sombre du patch21 est abandonnée.
- **En-tête** : « N° » devient **« VIE »**, les 3 chiffres sont le pourcentage de vie de Pod. Rouge de 0 à 10, orange de 11 à 30, bleu au-dessus [U, consigne transmise par Gaphiste]. Pas de barre de PV en plus. Pod vivant affiche au moins 001 : arrondir au supérieur.
- **Assets de référence** : `ASSETS/Interface pixel art/`, positions dans son `LISEZMOI.md`. Écran natif 216×384. Plaque de l'ennemi (faiblesse, nom, compteur, PV) et onglet Pirater inclus. Les noms affichés sont ceux de la § 2 : « SIPHON », pas « NOCTILE » comme sur les écrans exemples.
- **Polices** : `PodTitre.ttf` et `PodTexte.ttf` seulement. Celles des maquettes ne sont pas embarquables (licence).
- Décors : `Decors/` (étages 01 à 03, portes animées pour passer d'une salle à l'autre). Boss : `Boss/Boss 01/`, phases 1 et 2 avec transition ; il devient le boss du pont 3 [GD]. Drake-X (128 px, trop haut pour la scène de 111 px) est mis en réserve pour un pont plus élevé.
- Nouvelles anims : `defense`, `esquive`, `mort`, `resurrection`, `scan`, `soin`, `victoire`.

- **Tutoriels** [U] : fond sobre d'écran de vieux PC, effet cathodique avec des bandes qui descendent, texte bleu LED, et une animation du robot quand elle aide à comprendre (esquive, défense, tir, scan). Référence : `Maquette tuto cathodique.html`. Plein écran, le jeu n'apparaît plus derrière. Une seule idée par écran, phrases courtes, zone tactile du bouton d'au moins 44 px. Bandes et animation d'allumage coupées si le téléphone demande moins d'animations.

### 0.6 bis Réglages après la revue des étapes 1 et 2 (23/12) — priment sur les nombres plus haut
- **Le choix du joueur doit décider de l'élément du tir.** Constat : avec 1 point par orbe, un joueur qui vise la faiblesse à chaque coup ne l'obtient comme couleur dominante que dans 35 % des jauges pleines, car les cascades décident à sa place. Nouvelle règle : orbe détruit par l'échange du joueur = **4 points**, orbe détruit par une cascade = **1 point**, cran = **8 points**. Le bonus de couleur du robot s'ajoute.
- **Viser doit rapporter plus que remplir.** Bonus du tir chargé : 0,05 par cran au-delà du premier (au lieu de 0,1). Faiblesse : **×2,5** (au lieu de ×2).
- Critères à mesurer : un joueur qui vise finit ses combats au moins 20 % plus vite qu'un joueur au hasard ; un combat normal reste entre 4 et 8 coups en moyenne. Les PV ennemis sont la variable d'ajustement.
- **Jauge entre les salles** : plafonnée à 3 crans en entrant dans une salle.
- Validés : base 3 + pont, Cerbère +50 %, allié +15 %, fenêtres d'esquive et de défense, seuils d'appui 250 et 600 ms, rythmes et coups multiples des gardiens, Phase, proportions gardées après un tir simple.

### 0.6 ter Ajouts du 23/12 (priment sur ce qui précède)
- **Esquive des deux côtés** [U] : glisser à gauche **ou** à droite, au choix du joueur. Même fenêtre, même effet [GD]. À gauche, Pod recule ; à droite, il passe sous l'attaque vers l'avant.
- **Recharge automatique** [U] : la Puissance remonte très lentement toute seule, une fois l'amélioration achetée. Sans elle, rien ne change. Détails [GD] :
  - Amélioration **« Dynamo »**, achetée chez le marchand de la borne, permanente, 3 niveaux : 1 cran en 40 s, 30 s, puis 20 s. Prix : 40, 90, 160 crédits. Toujours en stock jusqu'au niveau 3.
  - **Au plus 1 cran entre deux échanges d'orbes.** Sans cette limite, il suffirait d'attendre pour tuer un ennemi sans jamais jouer. La limite repart à chaque échange.
  - En pause pendant les menus, les tutoriels, les animations et le tour ennemi, à la borne, et quand l'application est en arrière-plan.
  - Ces points ne changent pas l'élément : ils suivent les proportions déjà dans la jauge. Jauge vide : couleur du dernier tir.
  - Visuel : le cran en cours se remplit doucement, avec une légère pulsation. Aucun son.

### 0.6 quater Ennemi de test (23/12)
- [U] Un simple cube remplace tous les ennemis classiques avant le boss, le temps des tests. Nom affiché : « CUBE - TEST ». Les anciens ennemis ne plaisent pas à l'utilisateur, mais leurs fichiers sont gardés.
- [GD] Gardiens de pont : cube aussi, avec leurs coups multiples. Le Boss 01 ne change pas.
- [U] **Les alliés sont aussi des cubes pour l'instant**, Cerbère compris : scène de combat, tutoriel, fiches, équipe, imprimante, archives. Nom affiché : « CUBE - TEST ».
- [GD] Seule l'apparence change : rôles, PV, bonus et sauvegardes restent les mêmes. L'icône de rôle permet de distinguer les cubes. Même interrupteur `FOE_TEST` : à 0, Cerbère et les unités retrouvent leur image et leur nom. En combat, le cube allié est plus petit que Pod et reste derrière lui.
- [GD] Capacités spéciales des ennemis désactivées : avec un cube identique partout, elles seraient incompréhensibles, et on teste le combat de base. PV, attaque, compteur, faiblesse et rythme restent variés.
- [GD] Le Scan est à refaire à chaque combat : la base de données ne peut pas reconnaître un cube d'un autre.
- Un seul interrupteur dans le code, pour revenir en arrière.

### 0.6 quinquies Commandes et écran final de l'étape 3 (23/12, prime sur ce qui précède)
- **Bouton BLOQUER séparé** [U, confirmé : il sert à bloquer les attaques] : un appui = défense, dégâts ÷ 2, même fenêtre qu'avant. Grisé et sans effet pendant le tour du joueur, orange pendant l'attaque.
- **ESQUIVE** : glisser à gauche ou à droite seulement. Un simple appui ne fait rien et ne consomme pas l'essai. Toujours un seul essai par coup, esquive ou blocage.
- **Mode Gaucher** : réglage sauvegardé dans le menu de la roue. Moitié basse en miroir ; l'en-tête, la scène et la grille ne changent pas.
- **En-tête** : Pod à gauche, ennemi à droite en miroir (portrait, vie en %, **icône** de faiblesse sans aucun mot [U] : `ASSETS/Interface pixel art - faiblesse icone/`, qui prime sur les autres en-têtes ennemis). La roue des réglages est dans la barre du bas.
- **Nom de l'ennemi collé sous son en-tête** [U] : `ASSETS/Interface pixel art - nom ennemi/`. Largeur maximale du texte : 58 px.
- **Coups avant l'attaque : au-dessus de l'ennemi** [U], dans une étiquette fixe, rouge quand il reste 1 ou 0 coup [GD]. Fichiers et positions : `ASSETS/Interface pixel art - coups ennemi/`, qui prime sur `Interface pixel art/`.
- Pod garde la couleur de son noyau jusqu'à l'étape 4 ; ensuite, Orange au départ.

### 0.6 sexies Revue de l'étape 3 (23/12)
- Validée. La chance de piratage et le nombre de puces restent sous PIRATER [GD] : sans eux, le joueur dépense une puce à l'aveugle.
- **Pod reste toujours lisible** : Cerbère et les alliés se placent derrière lui, sans le couvrir ni sortir de l'écran.
- **Un seul texte à la fois dans la scène** : le titre de salle, le résultat du Scan et le compteur de coups ne se chevauchent jamais.
- La borne et l'écran titre passent à la nouvelle DA avec l'étape 5.

### 0.6 septies MODE VEILLE (23/12) — remplace la borne de recharge, le marchand sur place et l'incubateur
**Idée [U]** : en mode veille, la conscience de Pod se connecte au **cloud**.
- **Scène du haut** [U] : Pod est **simplement posé au sol, droit, éteint et inactif**, au milieu de la scène. Il ne doit pas avoir l'air détruit. Lumière du sas baissée. Ni serveur, ni câble, ni nuage, ni chiffres, ni « Z ». Le lien avec le cloud se dit seulement dans les textes [GD]. Le marchand n'est plus dans la pièce.
- **Écran du bas** [U] : effet cathodique des tutoriels (fond sombre, bandes qui descendent, texte bleu LED). C'est l'intérieur du cloud. Les boutons reprennent ceux du menu Skin, avec une icône à droite de chaque choix :
  1. **ÉQUIPE** : liste des créatures de Pod [U]. Chaque ligne : portrait, nom, PV, élément. Reprend toutes les actions de l'ancienne Escouade.
  2. **MARCHAND** : appel radio façon Codec de Metal Gear Solid [U]. Deux portraits face à face, Pod à gauche, le marchand à droite, onde de fréquence au milieu, texte qui s'écrit lettre par lettre. Un appui affiche tout le texte [GD]. Ensuite, la liste d'achats. Dessin original : on reprend le principe, ni l'interface ni les sons de Konami.
  3. **IMPRIMANTE 3D** : remplace l'incubateur [U]. Les œufs deviennent des **plans 3D** : « Plan 3D » (œuf xéno) et « Plan 3D rare » (œuf rare). Mêmes prix, mêmes chances d'en trouver, mêmes durées (1 h et 3 h, même jeu fermé), 2 emplacements [GD]. La créature apparaît couche par couche selon l'avancement.
  4. **RÉVEIL** : quitte la veille et monte au pont suivant [GD].
- **Crédits** [U] : ils deviennent des sortes de cartes (cartes de données). Le mot « crédits » reste [GD]. Remplace la pièce partout : en-tête, butin, prix, animation de gain.
- Vocabulaire [GD] : « Borne de recharge » devient « Mode veille », « Activer la borne » devient « Se mettre en veille ». La cellule d'énergie reste le coût d'entrée, et la veille répare toujours toute l'équipe.
- Rien à perdre : les œufs et les incubations des anciennes sauvegardes deviennent des plans et des impressions, sans changer l'heure de fin.
- Mode Gaucher : icônes à gauche, comme dans l'écran Skin gaucher.
- Mouvement réduit : bandes et texte lettre par lettre coupés.

### 0.6 octies Listes à faire défiler, XP et skins (23/12)
- **Les listes de boutons défilent au doigt** [U] : skins, menu de veille, équipe, achats du marchand. La liste suit le doigt, avec un léger élan, puis le bouton le plus proche du centre se cale et devient le choix actif [GD]. Les flèches et l'appui direct marchent toujours. Un glissé ne doit jamais valider un bouton par erreur : le choix se lance par un appui sur le bouton déjà actif.
- **XP** [GD] : ennemi vaincu ou piraté = 10 × pont, gardien = 25 × pont, tutoriel = 10. Passer du niveau N au suivant = 20 + 10 × N.
- **Déblocages** [GD, sauf Bleu] : Orange 1, Rouge 3, Vert 5, Jaune 7, Bleu 10 (maquette), Violet 13, Rose 16, Noir 20, Or 25. La liste suit cet ordre, numéros compris, pour que le prochain skin à gagner soit toujours juste après.

### 0.6 nonies Choix du robot de départ (23/12) — prime sur § 0.5 et § 0.6 octies
- **Au début du jeu, le joueur choisit entre 3 robots : Orange, Bleu ou Vert** [U]. Les trois ont **la même capacité** [U] : tous les orbes chargent +12,5 % [GD, l'effet actuel d'Orange]. Bleu et Vert perdent donc leur bonus Cryo et Bio.
- **Les 2 couleurs non choisies se débloquent plus tard** [U] : la première au niveau 5, la seconde au niveau 10 [GD]. Orange choisi : Vert 5, Bleu 10. Bleu choisi : Orange 5, Vert 10. Vert choisi : Orange 5, Bleu 10.
- Les autres niveaux ne changent pas : Rouge 3, Jaune 7, Violet 13, Rose 16, Noir 20, Or 25. La liste Skin et ses numéros suivent l'ordre de déblocage du joueur, donc son robot de départ est toujours le 001 [GD].
- **Écran de choix = l'écran Skin existant** [U], pas un nouvel écran. Il s'ouvre juste après COMMENCER ou « Passer le tutoriel », avec seulement 3 lignes : Orange, Bleu, Vert, numérotées 001 à 003, aucune bloquée. Même robot animé en haut, même liste qui défile, mêmes boutons [GD].
- Seules différences [GD] : texte du bas sur 3 lignes, qui **écrit la capacité** du robot choisi [U] : « Tous les orbes chargent / la Puissance 12,5 % plus vite. / Appuie encore pour choisir. » ; onglets du bas masqués, sauf réglages. Un appui ou un glissé change de robot, un appui sur la ligne active valide. `ASSETS/Choix depart/` est abandonné.
- Le choix se fait une seule fois par progression [GD] : il est redemandé seulement si les niveaux et les skins repartent de zéro. Fermer le jeu avant de valider ramène à cet écran.
- Sauvegardes existantes : pas d'écran de choix, robot de départ = Orange. Aucun skin déjà gagné n'est retiré, seul l'effet de Bleu et de Vert change.

### 0.6 decies Boss 01 : course avant le réveil (23/12) — prime sur toute règle de boss plus haut
- **Phase 1 = sac à PV** [U] : la créature dort dans sa cuve. Beaucoup de PV, et elle n'attaque pas [GD]. Le joueur doit la vaincre **avant** la phase 2, sinon elle devient plus dure à vaincre [U].
- **Limite en coups, pas en temps** [GD, l'utilisateur laissait le choix] : 12 échanges d'orbes. Cela garde le tour par tour et ne pénalise pas un joueur lent. Seul un échange valide compte ; tir, Scan et cascades ne coûtent rien. La phase 2 ne dépend plus d'un seuil de PV.
- **Lisible** [GD] : le compteur de coups de l'ennemi affiche les coups restants avant le réveil. La cuve s'agite à 6 coups, puis davantage à 3 (animation d'agitation, son, compteur rouge). Une seule phrase au début : « Détruis-le avant son réveil ! »
- **PV à 0 en phase 1** : victoire immédiate, sans phase 2. Récompense en plus : 1 plan 3D rare [GD]. Le joueur peut encore tirer après son 12e échange : le réveil se déclenche quand il n'a plus de cran à tirer ou quand il tente un 13e échange.
- **Compteur à 0** : transition, puis phase 2. La créature garde ses PV restants, avec un minimum de 40 % [GD]. Elle attaque plus fort, enchaîne les coups, ajoute une feinte et change de faiblesse, donc il faut refaire un Scan [GD].
- Critères à mesurer : un joueur qui vise gagne en phase 1 dans 45 à 55 % des cas, un joueur au hasard dans 10 % au plus. Un joueur qui vise et réussit 70 % de ses esquives bat la phase 2 dans au moins 80 % des cas. Variables : PV de la cuve, puis attaque de la phase 2.
- **Le réveil vide la jauge de Puissance** [GD], par une onde de choc visible : sans cela, une jauge gardée pleine tue la phase 2 avant sa première attaque.
- Phase et compteur sont sauvegardés : fermer le jeu ne remet pas la limite à 12.
- Réglages retenus après mesure : 551 PV, 12 échanges, minimum 40 %. L'attaque de la phase 2 se règle après le changement de jauge.

### 0.6 undecies Tutoriel ORBES animé (23/12)
- Le tutoriel ORBES montre en boucle **3 orbes qui s'alignent** et **la barre Puissance qui monte** [U].
- Déroulé, environ 3 s [GD] : une petite rangée d'orbes sombres ; un doigt fait glisser un orbe ; les 3 orbes alignés deviennent vifs, éclatent, et leurs particules volent vers la barre ; la barre se remplit de la couleur des orbes ; courte pause, puis reprise.
- Animation dessinée par le jeu avec les vraies images (orbes, jauge), dans l'écran cathodique bleu. Elle suit le réglage « Daltonien ». La barre monte de la vraie valeur d'un alignement de 3. Animations réduites : une image fixe avec les 3 orbes alignés et la barre remplie.

### 0.6 duodecies Esquive libre et blocage tenu (23/12, après essai sur téléphone) — prime sur § 0.4, § 0.6 ter et § 0.6 quinquies
- Constat de l'utilisateur : aucune esquive réussie. Cause : le geste était jugé à l'instant où le doigt se pose, avec un seul essai par coup et une fenêtre de 300 ms.
- **BLOQUER n'a plus de timing** [U] : un appui met Pod en garde, et il y reste **jusqu'au coup suivant**. Dégâts ÷ 2. Possible dès le début du tour ennemi. La garde s'arrête après le coup, donc un enchaînement demande un appui par coup [GD]. Une feinte ne la casse pas [GD].
- **ESQUIVE quand on veut, autant qu'on veut** [U], comme dans Expedition 33 : plus d'essai unique, plus de « Trop tôt ». Chaque geste lance une vraie esquive, visible tout de suite, pendant tout le tour ennemi.
- Réglages [GD] : Pod est intouchable 450 ms à partir du moment où **le glissé est reconnu** (14 px), puis 120 ms de récupération. Un geste fait trop tôt est gardé et part dès la fin de la récupération. Une esquive qui part jusqu'à 80 ms après l'impact compte encore, **geste gardé compris**.
- **Marteler protège presque toujours** [U] : il reste environ 40 ms de trou par cycle, et aucun ennemi ne doit battre à coup sûr un joueur qui martèle, quel que soit le moment où il commence. En échange, **marteler ne donne pas de contre-attaque** [GD] : elle demande un geste fait quand Pod est prêt, pas un geste gardé.
- Commandes [GD] : glisser **n'importe où dans la moitié basse** de l'écran, ou toucher le bouton ESQUIVE. Le doigt peut rester posé et repartir dans l'autre sens.
- **Esquive parfaite = contre-attaque** [U] : geste lancé dans les 200 dernières ms avant l'impact [GD]. Pod évite le coup et riposte aussitôt par un tir gratuit, de la force d'un tir simple (1 cran), avec la couleur dominante de la jauge et la faiblesse prise en compte [GD]. La contre-attaque remplace le bonus de +1 cran et ne coûte rien.
- Une contre-attaque par esquive parfaite, donc plusieurs possibles dans un enchaînement [GD]. L'attaque suivante ne s'annonce qu'une fois la riposte finie (environ 400 ms). Elle peut achever l'ennemi, ce qui arrête son tour. Texte « Contre-attaque ! », court ralenti, son et vibration propres.
- Une esquive normale évite tous les dégâts, sans riposte. Rose rend 3 PV pour toute esquive réussie.
- Esquiver annule la garde : c'est le choix entre sécurité et bonus [GD]. Une feinte ne punit plus ; elle fait seulement partir l'esquive trop tôt.
- « Temps d'esquive : long » et le skin Noir allongent les 450 ms (×1,5 et +25 %).
- Tutoriel ATTAQUE : « ESQUIVE : glisse ou touche, autant que tu veux. 0 dégât. » et « BLOQUER : un appui te protège jusqu'au coup. Dégâts divisés par 2. » La phrase « Un seul essai par coup » disparaît.

### 0.6 terdecies Tir chargé : 2 crans au moins (23/12) — complète § 0.3
- **Pas de tir chargé avec un seul cran** [U]. Il en faut au moins 2 [GD].
- Avec 1 cran, maintenir TIR ne lance pas la charge : le bouton ne se remplit pas et le texte « 2 crans pour charger » s'affiche [GD]. Relâcher ne tire pas et ne coûte rien. L'appui court fait toujours un tir simple.
- Tutoriel du tir et aide : préciser « à partir de 2 crans ».

### 0.6 quaterdecies Avancer de gauche à droite (23/12) — prime sur toute règle de décor et de porte plus haut
- **Pod avance toujours de gauche à droite dans le décor en longueur** [U] : il bat un ennemi, puis avance vers le suivant. Il ne revient jamais en arrière.
- **Entre deux salles d'un même pont** [GD] : pas de porte ni de fondu. Le décor défile vers la gauche pendant que Pod et ses alliés avancent, environ 1 s, et l'ennemi suivant entre par la droite avec le décor. Un appui raccourcit.
- **Fin du pont** [U] : s'il y a une porte à droite, Pod y va et l'animation de porte se joue. Sinon, on passe autrement : Pod sort par le bord droit, fondu court, pont suivant [GD].
- Positions du centre de la vue, sur l'image de 1102 px [GD] :

| Décor | Salle 1 | Salle 2 | Salle 3 | Sortie |
|---|---|---|---|---|
| Pont 1 | 120 | 270 | 420 | porte à 551 |
| Pont 2 | 260 | 570 | 880 | pas de porte à droite : bord droit |
| Pont 3 | 180 | 480 | 780 | porte à 1016 |

- La porte du pont 2, à gauche (90), est l'**entrée** : Pod en sort à l'arrivée, ce qui suit la porte prise à la fin du pont 1 [GD]. Au pont 3, Pod entre par le bord gauche.
- Les ponts suivants reprennent ces 3 décors dans le même ordre. Après un Réveil, Pod entre au début du pont suivant.
- Animations réduites : changement direct, sans défilement.

- **L'onglet « VAISSEAU » s'appelle « POD »** [U], fenêtre comprise, avec une petite tête de Pod à la place de l'icône de vaisseau [GD]. Images : `ASSETS/Onglet pod/`.

### 0.6 quindecies Retours d'un testeur (23/12) — prime sur les règles contraires plus haut
Origine : 4 retours d'un testeur transmis par l'utilisateur. Les solutions sont [GD], sauf mention [U].

**A. Le skin s'applique tout de suite**
- Constat vérifié : un skin choisi dans Apparence ne changeait rien pendant l'ascension en cours. L'ancienne règle « fixe pour toute l'ascension » est supprimée.
- Dès qu'un skin débloqué est choisi, couleur **et** capacité changent partout, partie en cours comprise. PV, jauge et alliés ne bougent pas.
- Un skin verrouillé affiche « Verrouillé : niveau N » et Pod garde le sien. Les textes « Équipé au prochain départ » et « au départ de la prochaine ascension » disparaissent.

**B. Expliquer les orbes**
- Écran cathodique « LES 4 ORBES » : image, nom et couleur de chacun. **Plasma** rouge, **Cryo** bleu, **Ion** jaune, **Bio** vert. Phrase : « Vise la couleur que le Scan affiche : dégâts ×2,5. »
- Écran « ORBES SPÉCIAUX », animé : **4 alignés à l'horizontale** = orbe Ligne, détruit la rangée ; **4 à la verticale** = orbe Colonne, détruit la colonne ; **5, ou un angle en L ou en T** = orbe Bombe, détruit les 8 cases autour. Phrase : « Aligne-le avec sa couleur pour le déclencher. »
- Quand : « LES 4 ORBES » une fois, juste avant le premier Scan. « ORBES SPÉCIAUX » une fois, à la création du premier. Les deux restent lisibles dans POD > « Orbes ». Les anciennes sauvegardes les voient aussi une fois.
- Partout où une faiblesse s'affiche, montrer le nom et l'orbe, pas seulement une couleur.

**C. Combats plus variés**
- Constat : ennemis identiques et capacités désactivées (§ 0.6 quater). Les cubes restent [U], mais **chacun reçoit un module**, annoncé à son arrivée par son nom, une icône et une phrase courte, puis visible près de lui pendant tout le combat.
- Modules : **Filet** (chaque coup bloque 2 orbes), **Bouclier** (dégâts divisés par 2 hors faiblesse), **Surchauffe** (attaque +3 après chaque coup), **Spores** (+2 PV après chaque échange), **Siphon** (récupère la moitié des dégâts infligés), **Orbe instable** (nouveau).
- **Orbe instable** : un orbe de la grille porte un compteur de 4 échanges. Détruit à temps, il explose sur l'ennemi (dégâts d'un tir simple). À zéro, il explose sur Pod (8 PV, ne tue jamais) et un autre apparaît 2 échanges plus tard.
- Un orbe spécial (Ligne, Colonne, Bombe) ne devient jamais instable, et un orbe instable ne se transforme jamais en orbe spécial : l'alignement le détruit, et l'orbe spécial naît sur une autre case.
- Répartition : pont 1 salle 1 sans module, salle 2 Filet, gardien Orbe instable. Ensuite au hasard, jamais deux fois de suite le même. À partir du pont 4, les gardiens en ont deux. Le Boss 01 n'en a pas.
- Mesures attendues : un combat normal reste entre 4 et 8 échanges, et le pont 1 reste gagnable par un joueur qui bloque toujours dans au moins 95 % des cas.

**D. Missions** [U pour le principe et la mission du boss]
- 3 missions actives : une principale et deux tirées au hasard, jamais en double. Une mission finie paie aussitôt, avec un message, puis une autre la remplace.
- **Principale : « Détruis le Boss 01 avant son réveil »**, 60 crédits, une fois par ascension.
- Tirage : finir un combat sans perdre de PV (20) ; 3 contre-attaques (20) ; un tir chargé à 7 crans sur la faiblesse (15) ; déclencher 3 orbes spéciaux (15) ; pirater 2 unités (25) ; finir un pont sans se mettre en veille (30) ; détruire 2 orbes instables à temps (20).
- Tirage, ajout : bloquer 5 coups (15).
- **Changer de mission** : chaque mission tirée a un bouton « Changer », gratuit, une fois par pont pour l'ensemble des deux. La nouvelle est différente des deux affichées. La progression de l'ancienne est perdue. La principale ne se change pas. Raison : sans cela, un joueur qui n'esquive pas ou ne pirate pas garde une mission impossible pour toujours.
- Lieu : l'onglet verrouillé « ?? » de la barre du bas devient l'onglet **Missions**, avec un point lumineux quand une mission vient d'être finie. La liste montre objectif, progression et récompense. Progression sauvegardée.
- Mesurer les crédits gagnés par pont avec et sans missions. But : +50 à +80 %.

### 0.6 sexdecies Effets de tir (24/12)
- [U] Effets tirés de pixelfx (licence MIT), retouchés par Gaphiste, gardés pour le jeu : **Tir Plasma, Tir Cryo** (lance puis impact)**, Tir Ion et contre-attaque**. Images : `ASSETS/Effets pixelfx/Planches 1x/`.
- [U] **Tir Bio** : dessin original de Gaphiste, jet d'acide puis impact sur le corps de l'ennemi. Images : `ASSETS/Tir Bio/1x/`. Les 4 éléments ont donc chacun leur effet.
- Non retenus : bouclier, réveil du boss, Orbe Bombe et Tir Bio de pixelfx. Le jeu garde ses effets actuels pour les trois premiers.
- [GD] L'effet dépend de l'élément du tir. Il se joue sur le tir simple et sur le tir chargé, qui ajoute une secousse plus forte. La contre-attaque joue son éclat à la place de l'impact d'élément ; sa couleur de dégâts ne change pas.
- [GD] Les chiffres de dégâts s'affichent au moment de l'impact, par-dessus l'effet. Un tir ne doit pas durer plus de 0,2 s de plus qu'avant.
- [GD] Mouvement réduit : une seule image d'impact, sans secousse.
- LICENSE et NOTICE de pixelfx accompagnent les sources et le jeu publié.

### 0.6 septdecies Salles éclairées (24/12)
- [U] Les décors prennent la lumière et le mouvement de l'essai de Gaphiste (`ASSETS/Salles eclairees/`). **Le vaisseau s'éteint pont après pont** : pont 1 clair et propre, pont 2 en pénombre avec un néon qui clignote, pont 3 sombre avec des étincelles.
- [U] **Les 3 ponts sont découpés en plans** qui défilent à des vitesses différentes : espace au loin (0,15), mur et sol (1), premier plan (1,5). Modèle : `ASSETS/Salles eclairees/Pont 3 en plans/`. Hublots et brèches ouvrent sur l'espace.
- [GD] Même histoire pour les trois : pont 1 intact, hublots propres et aucune brèche ; pont 2 en pénombre, premières fissures ; pont 3 percé et sombre. Le premier plan suit : discret au pont 1, câbles pendants au pont 3.
- [GD] À l'arrêt, rien du premier plan ne cache Pod, l'ennemi ou un texte. Poids visé : 250 Ko par pont.
- [GD] La forme des murs, les portes et les positions des salles (§ 0.6 quaterdecies) ne changent pas. Les portes suivent la lumière de leur pont. Les ponts 4 et plus reprennent le cycle des trois.
- [GD] Pod, ennemis, effets et textes gardent leurs couleurs. Ils doivent rester lisibles partout : icônes de module, chiffres de dégâts, bulles et contours des tirs, surtout au pont 3.
- [GD] Clignotement : jamais plus de 3 changements forts par seconde, sur une petite surface seulement. Mouvement réduit : image fixe, lumière allumée.
- Le sas du tutoriel, l'écran titre et la scène de veille ne changent pas.

### 0.7 Ordre de travail
1. Combat : grille 6×4, Puissance, TIR court et maintenu, élément dominant, Scan.
2. Tour ennemi : ESQUIVE et défense.
3. Écran de combat selon la maquette, avec PV et ennemi.
4. Skins, XP, niveaux, écran Skin et migration des sauvegardes (noyau équipé → skin de même couleur).
5. Décors, portes et boss en 2 phases.

**Critères** : un combat normal dure 4 à 8 coups ; un joueur qui n'esquive jamais peut finir le pont 1 ; un ennemi reste piratable sans mourir d'un tir simple ; 0 erreur console.

---

## 1. Pitch et lore

> Le **Pod P-0D** est un petit robot de maintenance oublié au fond de la **station orbitale Ascension**. L'IA centrale a été corrompue : la station est envahie de drones détraqués et de xéno-créatures. Pour la redémarrer, Pod doit remonter les ponts un par un jusqu'au **Pont de commandement**. Mais **Cerbère**, un méca-chien de garde, bloque le sas d'entrée.

Texte d'intro (remplace celui de `intro()`) :
> L'IA de la station a déraillé et Pod a été mis au rebut.<br>Pour la redémarrer, il doit remonter la **station Ascension**…<br>mais un méca-chien garde le sas.

Logo de l'écran titre [U] : **RISE OF THE FALLEN POD**, version glitch animée (`ASSETS/Logo titre glitch/`), qui remplace tout logo décrit plus bas. Nom complet du jeu et balise `<title>` : « The Rise of the Fallen Pod », inchangés [GD].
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
