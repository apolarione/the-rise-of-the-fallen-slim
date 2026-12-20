# Patch 20: SF texts (BIBLE-SF.md § 2). Slim -> Pod, tower -> station, monsters,
# rooms, items and save keys renamed. Code keys (G.potion, ITEMS.torch, sprite
# file names...) stay the same: only displayed text and display names change.
t=open('template.html').read()
def g(a,b):
  global t;assert a in t,('missing',a[:100]);t=t.replace(a,b)

# --- title, meta, save keys
g('<title>The Rise of the Fallen Slim</title>','<title>The Rise of the Fallen Pod</title>')
import re
t=re.sub(r'<meta name="claude:search" content="[^"]*">','<meta name="claude:search" content="Jeu mobile de match-3 en pixel art SF : on fait glisser des cellules d’énergie pour aligner trois symboles ou plus. Chaque alignement fait tirer Pod, un petit robot de maintenance à jetpack, sur les drones et xéno-créatures de la station orbitale Ascension. Quand un ennemi est affaibli, on le pirate avec une puce pour l’ajouter à son escouade. Pod remonte la station pont après pont, recharge ses unités aux bornes de recharge, achète aux marchands, fait éclore des œufs xéno dans l’incubateur, équipe un noyau (plasma, cryo, ion, bio) qui change sa couleur, et déclenche un tir de Surcharge quand sa jauge est pleine.">',t,count=1)
g("'slimland-","'podland-")
g("The Rise of the Fallen Slim","The Rise of the Fallen Pod")

# --- monster names (data keys and prose; sprite files keep their names)
for a,b in [('Noctile','Siphon'),('Spectrelune','Holospectre'),('Tisseuse','Arachnodrone'),('Champiflo','Sporoïde'),
            ('Coffre vorace','Conteneur vorace'),('Golem de cristal','Colosse blindé'),('Rat des égouts','Rat cyborg'),
            ('Gelée toxique','Nanovase'),('Gélipince','Crabe cryo'),('Liche d’opale','IA corrompue'),('Feu follet','Plasmoïde'),
            ("'Grimoire'","'Datacube'"),('Drake écarlate','Drake-X'),('Garou','Cerbère')]:
  g(a,b)

# --- rooms and floors
for a,b in [("name:'La herse'","name:'Sas d’arrimage'"),("name:'Cachots'","name:'Cellules de confinement'"),("name:'Armurerie'","name:'Arsenal'"),
            ("name:'Les égouts'","name:'Conduits'"),("name:'Pompes'","name:'Recyclage'"),("name:'Citerne'","name:'Réservoir cryo'"),
            ("name:'Galerie lunaire'","name:'Galerie d’observation'"),("name:'Bibliothèque'","name:'Archives'"),("name:'Observatoire'","name:'Pont de commandement'"),
            ("name:'RDC'","name:'Pont inférieur'"),("name:'Sous-sol'","name:'Soute'"),("name:'Étage 01'","name:'Pont supérieur'")]:
  g(a,b)

# --- elements and cores
for a,b in [("{name:'Feu',","{name:'Plasma',"),("{name:'Glace',","{name:'Cryo',"),("{name:'Foudre',","{name:'Ion',"),("{name:'Plante',","{name:'Bio',")]:
  g(a,b)
g("const cryName=e=>'Cristal '+COLORS[e].name.toLowerCase()","const cryName=e=>'Noyau '+ELEM[e].name.toLowerCase()")

# --- items
g("ITEMS={torch:{name:'Torche',short:'torches',desc:'Allume un feu de camp'","ITEMS={torch:{name:'Cellule d’énergie',short:'cellules d’énergie',desc:'Active une borne de recharge'")
g("potion:{name:'Potion',short:'potions',desc:'+40 PV à Slim, en combat'","potion:{name:'Kit de réparation',short:'kits de réparation',desc:'+40 PV pour Pod, en combat'")
g("elixir:{name:'Élixir de vie',short:'élixirs',desc:'Soigne tous les PV d’un monstre'","elixir:{name:'Nano-gel',short:'nano-gels',desc:'Répare tous les PV d’une unité'")
g("stars:{name:'Étoile',short:'étoiles',desc:'Pour capturer'","stars:{name:'Puce de piratage',short:'puces',desc:'Pour pirater'")
g("egg:{name:'Œuf commun',short:'œufs',desc:'Éclot en 1 h au-dessus du feu'","egg:{name:'Œuf xéno',short:'œufs xéno',desc:'Éclot en 1 h dans l’incubateur'")
g("rare:{name:'Œuf rare',short:'œufs rares',desc:'Éclot en 3 h · monstre puissant'","rare:{name:'Œuf xéno rare',short:'œufs xéno rares',desc:'Éclot en 3 h · unité puissante'")
g("ITEMS.torch.desc='Allume un<br>'+F+' feu de camp';ITEMS.potion.desc='+40 '+H+' PV pour Slim<br>en combat';ITEMS.elixir.desc='Soigne un monstre<br>'+H+' tous ses PV';ITEMS.egg.desc='Éclot en 1 h<br>au-dessus du '+F+' feu';ITEMS.rare.desc='Éclot en 3 h<br>monstre puissant';ITEMS['stars'].desc='Pour capturer'",
  "ITEMS.torch.desc='Active une<br>'+F+' borne de recharge';ITEMS.potion.desc='+40 '+H+' PV pour Pod<br>en combat';ITEMS.elixir.desc='Répare une unité<br>'+H+' tous ses PV';ITEMS.egg.desc='Éclot en 1 h<br>dans l’incubateur';ITEMS.rare.desc='Éclot en 3 h<br>unité puissante';ITEMS['stars'].desc='Pour pirater'")

# --- abilities
g("resist:'Fourrure épaisse : seule la glace le blesse vraiment, le reste fait 4 fois moins de dégâts.'","resist:'Blindage : seul le cryo le blesse vraiment, le reste fait 4 fois moins de dégâts.'")
g("drain:'Vampirisme : récupère","drain:'Siphon : récupère")
g("fade:'Évanescent : plus dur à capturer (chance −25 %).'","fade:'Camouflage : plus dur à pirater (chance −25 %).'")
g("shield:'Carapace :","shield:'Bouclier :")
g("poison:'Poison : son attaque empoisonne Slim, qui perd 3 PV","poison:'Corrosion : son attaque ronge Pod, qui perd 3 PV")
g("web:'Toile : chaque attaque englue 2 runes, qui ne bougent plus tant qu’elles ne sont pas détruites.'","web:'Filet magnétique : chaque attaque bloque 2 cellules, qui ne bougent plus tant qu’elles ne sont pas détruites.'")
g("blink:'Insaisissable :","blink:'Phase :")
g("scramble:'Sortilège : chaque attaque mélange le plateau.'","scramble:'Glitch : chaque attaque réinitialise le plateau.'")
g("greedy:'Voleur : chaque attaque te vole une étoile.'","greedy:'Pirate : chaque attaque te vole une puce.'")
g("rage:'Rage : son attaque","rage:'Surchauffe : son attaque")
g("curse:'Malédiction : chaque attaque change jusqu’à 3 runes de ton élément en d’autres runes.'","curse:'Virus : chaque attaque convertit jusqu’à 3 cellules de ton élément en d’autres cellules.'")
g("float(foeX(),fy,'Rage !'","float(foeX(),fy,'Surchauffe !'")
g("'Poison','#a6ff7d'","'Corrosion','#a6ff7d'")
g("'Toile','#e8e0ff'","'Filet','#e8e0ff'")
g("'Sortilège','#c991ff'","'Glitch','#c991ff'")
g("'Malédiction','#c991ff'","'Virus','#c991ff'")
g("'Mélange !'","'Réinitialisation !'")
g("'Super efficace !'","'Critique !'")
g("'Vol d’étoile !'","'Vol de puce !'")
g("'Capturé !'","'Piraté !'")
g("'Raté !'","'Rejeté !'")
g("'Résiste…'","'Blindé…'")

# --- roles
g("ROLE={healer:'<b style=\"color:#7dffc6\">Soigneur</b> : soigne l’équipe à chaque coup.',bag:'<b style=\"color:#ffd970\">Sac</b> : butin ×2… mais s’il meurt, tu perds tout !'}",
  "ROLE={healer:'<b style=\"color:#7dffc6\">Réparateur</b> : répare l’escouade à chaque coup.',bag:'<b style=\"color:#ffd970\">Soute</b> : butin ×2… mais si elle est détruite, tu perds tout !'}")
g("img(HEART_URL,11)+' Soigneur'","img(HEART_URL,11)+' Réparateur'")
g("'')+'Sac':","'')+'Soute':")
g("r==='healer'?'soigneur':r==='bag'?'sac':","r==='healer'?'réparateur':r==='bag'?'soute':")

# --- HUD, map, banners
g('aria-label="Plan de la tour"','aria-label="Plan de la station"')
g('aria-label="Runes et actions"','aria-label="Cellules et actions"')
g('aria-label="Infos du monstre"','aria-label="Infos de l’ennemi"')
g('<span id="sname">Slim</span>','<span id="sname">Pod</span>')
g("'Tutoriel<small>Le parvis</small>':'Palier '+S.p","'Tutoriel<small>Sas d’arrimage</small>':'Pont '+S.p")
g("(S.camp?'Feu de camp':ROOMS[k].name)","(S.camp?'Borne de recharge':ROOMS[k].name)")
g("return 'Gardien · palier 3'","return 'Gardien · pont 3'")
g("return 'Palier '+(i+1)","return 'Pont '+(i+1)")
g("<strong>Palier '+p","<strong>Pont '+p")
g("Record : <b>palier '+G.best+'</b><br>Chaque palier : 3 salles, puis un gardien. Plus haut = monstres plus forts, butin plus gros.","Record : <b>pont '+G.best+'</b><br>Chaque pont : 3 salles, puis un gardien. Plus haut = ennemis plus forts, butin plus gros.")
g("panel('La tour lunaire',plans()","panel('Station Ascension',plans()")
g("q.title='Sac'","q.title='Soute'")
g("orb('team','Équipe',","orb('team','Escouade',")
g("orb('book','Bestiaire',","orb('book','Données',")
g("orb('capture','Capturer',","orb('capture','Pirater',")
g("orb('weak','Couveuse',","orb('weak','Incubateur',")
g("$('ename').textContent='Feu de camp'","$('ename').textContent='Borne de recharge'")
g("'Touche le <b>marchand</b> ou le <b>feu</b>'","'Touche le <b>marchand</b> ou la <b>borne</b>'")
g("$('team').title='Équipe · ","$('team').title='Escouade · ")
g("' allié(s)'","' unité(s)'")
g("'K.O.'","'H.S.'")
g("cap.title='Capturer · chance '","cap.title='Pirater · chance '")
g("banner(S.p?(guard?'Gardien du palier '+S.p:'Palier '+S.p+' · salle '+(S.r+1)):'Le parvis de la tour')","banner(S.p?(guard?'Gardien du pont '+S.p:'Pont '+S.p+' · salle '+(S.r+1)):'Sas d’arrimage')")
g("<b>♛ Gardien du palier</b>","<b>♛ Gardien du pont</b>")
g("<p>Capturé : '+(foe.role?ROLE[foe.role]:'+1 aux runes '","<p>Piraté : '+(foe.role?ROLE[foe.role]:'+1 aux cellules '")

# --- tips & coach
g("Il faiblit ! Touche <b>Capturer</b> pour lancer une <b>étoile</b>.","Il faiblit ! Touche <b>Pirater</b> pour lancer une <b>puce</b>.")
g("coach('Le loup <b>résiste</b> à presque tout…<br>Sa faiblesse : la <b>glace</b> ! Aligne des runes de glace.',1)","coach('Cerbère <b>résiste</b> à presque tout…<br>Sa faiblesse : le <b>cryo</b> ! Aligne des cellules cryo.',1)")
g("'Chaque monstre a une <b>faiblesse</b>, écrite sous l’arène.","'Chaque ennemi a une <b>faiblesse</b>, écrite sous l’arène.")
g("Ouvre le <b>sac</b> en haut à droite<br>pour boire une potion&nbsp;:","Ouvre la <b>soute</b> en haut à droite<br>pour un kit de réparation&nbsp;:")
g("t’a volé<br>une '+img(starIcon.toDataURL(),15)+' <b>étoile</b>&nbsp;!","t’a volé<br>une '+img(starIcon.toDataURL(),15)+' <b>puce</b>&nbsp;!")
g("Chaque <b>palier</b> compte 3 salles. La 3ᵉ cache un <b>gardien</b>. Plus haut : monstres plus forts","Chaque <b>pont</b> compte 3 salles. La 3ᵉ cache un <b>gardien</b>. Plus haut : ennemis plus forts")
g("tip('camp1','Ton équipe est soignée '+img(HEART_URL,14)+'<br>Touche la <b>marchande</b>","tip('camp1','Ton escouade est réparée '+img(HEART_URL,14)+'<br>Touche le <b>marchand</b>")
g("'Touche le '+img(FIRE_URL,18)+' <b>feu</b> pour la <b>couveuse</b> : un œuf y éclot en temps réel, même jeu fermé.'","'Touche la '+img(FIRE_URL,18)+' <b>borne</b> pour l’<b>incubateur</b> : un œuf y éclot en temps réel, même jeu fermé.'")
g("touche <b>Repartir</b> pour monter au palier suivant.","touche <b>Repartir</b> pour monter au pont suivant.")

# --- tutorial (Cerbère)
g("'Cerbère est à terre','Il ne peut plus se battre.<br>À toi de choisir&nbsp;:<p><b style=\"color:#ff6b6b\">L’achever</b> · tu gagnes <b>30 '+img(COIN_URL,14)+' or</b>,<br>mais Slim reste seul…<br>et seul, il est <b>très faible</b>.</p><p><b style=\"color:#ffd970\">'+img(starIcon.toDataURL(),15)+' Le capturer</b> · il devient<br>ton compagnon<br>et <b>triple tes dégâts</b>.</p>',[[img(starIcon.toDataURL(),18)+' Le capturer'],['L’achever · 30 '+img(COIN_URL,16)+' or']]",
  "'Cerbère est hors service','Il ne peut plus se battre.<br>À toi de choisir&nbsp;:<p><b style=\"color:#ff6b6b\">L’achever</b> · tu gagnes <b>30 '+img(COIN_URL,14)+' crédits</b>,<br>mais Pod reste seul…<br>et seul, il est <b>très faible</b>.</p><p><b style=\"color:#ffd970\">'+img(starIcon.toDataURL(),15)+' Le pirater</b> · il devient<br>ton compagnon<br>et <b>triple tes dégâts</b>.</p>',[[img(starIcon.toDataURL(),18)+' Le pirater'],['L’achever · 30 '+img(COIN_URL,16)+' crédits']]")
g("'Cerbère te rejoint !','Seul, Slim est presque inoffensif.<p>Avec Cerbère à ses côtés,<br><b>ses dégâts sont triplés</b>.</p>Mais les monstres<br>le frappent aussi&nbsp;:<br>s’il meurt, il ne reviendra pas<br>de cette ascension.',[['Entrer dans la tour']]",
  "'Cerbère rejoint l’escouade !','Seul, Pod est presque inoffensif.<p>Avec Cerbère à ses côtés,<br><b>ses dégâts sont triplés</b>.</p>Mais les ennemis<br>le frappent aussi&nbsp;:<br>s’il est détruit, il ne reviendra pas<br>de cette ascension.',[['Entrer dans la station']]")
g("'Cerbère est vaincu','Blessé, il s’enfuit dans la nuit<br>en lâchant <b>'+n+' '+img(COIN_URL,14)+' or</b>.<p>Mais seul,<br>Slim est <b>très faible</b>&nbsp;:<br>capture vite des monstres<br>pour t’aider !</p>',[['Entrer dans la tour']]",
  "'Cerbère est vaincu','Endommagé, il s’enfuit dans les conduits<br>en lâchant <b>'+n+' '+img(COIN_URL,14)+' crédits</b>.<p>Mais seul,<br>Pod est <b>très faible</b>&nbsp;:<br>pirate vite des unités<br>pour t’aider !</p>',[['Entrer dans la station']]")
g("panel('Le loup est trop fort…','Seule la <b>glace</b> le blesse vraiment.","panel('Cerbère est trop fort…','Seul le <b>cryo</b> le blesse vraiment.")
g("'Cerbère est mort','Il ne reviendra pas<br>de cette ascension.<p>Slim se bat désormais","'Cerbère est détruit','Il ne reviendra pas<br>de cette ascension.<p>Pod se bat désormais")
g("'À bout de forces'","'Systèmes critiques'")

# --- capture / team
g("panel('Équipe pleine','Slim ne peut garder<br>que <b>'+TEAM+' monstres</b>.","panel('Escouade pleine','Pod ne garde<br>que <b>'+TEAM+' unités</b> au plus.")
g("panel(foe.name+' capturé !'","panel(foe.name+' piraté !'")
g("(kept?'Rejoint l’équipe · <b>'+max+' PV</b>':'Relâché dans la tour')","(kept?'Rejoint l’escouade · <b>'+max+' PV</b>':'Relâché dans la station')")
g("'<b style=\"color:'+e.fx+'\">+1</b> aux runes '","'<b style=\"color:'+e.fx+'\">+1</b> aux cellules '")
g("[[S.r===2?'Fin du palier':'Salle suivante']]","[[S.r===2?'Fin du pont':'Salle suivante']]")
g("panel(a.name+' est mort','Il ne reviendra pas.'","panel(a.name+' est détruit','Il ne reviendra pas.'")
g("'<br><b style=\"color:#ff9ab0\">Le sac est perdu : tout ton butin aussi.</b>'","'<br><b style=\"color:#ff9ab0\">La soute est détruite : tout ton butin aussi.</b>'")

# --- floor end / camp
g("const LT=SP.level_up_banner?'Palier '+S.p:'Palier '+S.p+' terminé !'","const LT=SP.level_up_banner?'Pont '+S.p:'Pont '+S.p+' terminé !'")
g("'<div class=\"choice\">Slim · '","'<div class=\"choice\">Pod · '")
g("panel('Le feu de camp','Entre deux paliers,<br>allume un <b>'+img(FIRE_URL,20)+' feu de camp</b><br>avec une '+img(ITEMS.torch.url,18)+' torche&nbsp;:<p>· l’équipe récupère <b style=\"white-space:nowrap\">'+img(HEART_URL,15)+' tous ses PV</b><br>· un <b>marchand</b> passe<br>&nbsp;&nbsp;(potions, œufs, torches…)<br>· tu peux faire <b>couver un œuf</b></p>Sinon, tu montes directement…<br>sans soin.',[['Allumer le feu · 1 '+img(ITEMS.torch.url,18)],['Monter sans se reposer']]",
  "panel('La borne de recharge','Entre deux ponts,<br>active une <b>'+img(FIRE_URL,20)+' borne de recharge</b><br>avec une '+img(ITEMS.torch.url,18)+' cellule d’énergie&nbsp;:<p>· l’escouade récupère <b style=\"white-space:nowrap\">'+img(HEART_URL,15)+' tous ses PV</b><br>· un <b>marchand</b> passe<br>&nbsp;&nbsp;(kits, œufs, cellules…)<br>· l’<b>incubateur</b> fait éclore tes œufs</p>Sinon, tu montes directement…<br>sans réparation.',[['Activer la borne · 1 '+img(ITEMS.torch.url,18)],['Monter sans recharger']]")
g("[['↑ Monter au palier '+(S.p+1)],['Feu de camp · 1 '","[['↑ Monter au pont '+(S.p+1)],['Borne de recharge · 1 '")
g("panel('Éteindre le feu ?','Slim repart vers le <b>palier '+(S.p+1)+'</b>.',[['↑ Repartir'],['Rester au chaud'","panel('Quitter la borne ?','Pod repart vers le <b>pont '+(S.p+1)+'</b>.',[['↑ Repartir'],['Rester en recharge'")
g("go.textContent='Retour au feu'","go.textContent='Retour à la borne'")
g("win('Couveuse')","win('Incubateur')")
g("'Place un œuf au-dessus du feu. Il couve même quand tu n’es pas là.'","'Place un œuf dans l’incubateur. Il éclot même quand tu n’es pas là.'")
g("'<br>Il retourne à la nature.'","'<br>Il est relâché dans la station.'")
g("prêt à éclore au prochain feu","prêt à éclore à la prochaine borne")
g("'<span>Couveuse : '","'<span>Incubateur : '")
g("{key:'wanderer',name:'Marchand ambulant',say:'Des affaires ?'","{key:'wanderer',name:'Ferrailleur',say:'Pièces neuves, presque.'")
g("{key:'alchemist',name:'Alchimiste',say:'Une fiole ?'","{key:'alchemist',name:'Mécano',say:'Un kit ?'")
g("{key:'breeder',name:'Éleveuse',say:'Un bel œuf ?'","{key:'breeder',name:'Xénobiologiste',say:'Un œuf xéno ?'")
g("</b> or</div>'","</b> crédits</div>'")

# --- death
g("panel('Slim est tombé…','Il se réveille en bas de la tour.'","panel('Pod est hors service…','Il redémarre au sas d’arrimage.'")
g("' au palier '+S.p+'.'","' au pont '+S.p+'.'")
g("' (palier '+s.p+')'","' (pont '+s.p+')'")

# --- help / reset
i=t.index("panel('La tour lunaire','<p><b>Combat</b>");j=t.index("</p>',",i)+5
t=t[:i]+"panel('Station Ascension','<p><b>Combat</b> · glisse une cellule vers sa voisine pour en aligner 3. Vise la <b>faiblesse</b> de l’ennemi.</p><p><b>Surcharge</b> · les cellules de ton noyau remplissent la jauge. Pleine, Pod déclenche un <b>tir chargé</b> au coup suivant.</p><p><b>Piratage</b> · affaiblis-le sans le mettre hors service, puis lance une <b>puce</b>.</p><p><b>Ponts</b> · 3 salles puis un gardien. Plus haut : plus fort, plus de butin. Aucune réparation gratuite.</p><p><b>Borne de recharge</b> · une cellule d’énergie : réparation, marchand, incubateur à œufs.</p><p>Le <b>réparateur</b> répare l’escouade, la <b>soute</b> double le butin (mais si elle est détruite, tu perds tout). Pod garde <b>3 unités</b> au plus. Une unité à 0 PV est détruite pour de bon, Cerbère aussi. La <b>soute</b> en combat contient kits et nano-gels.</p><p>Si Pod est hors service, il redémarre en bas ; son escouade l’attend là où il est tombé.</p>'"+t[j:]
g("'Ta progression, ton or, tes monstres et ton bestiaire seront <b>effacés</b>.","'Ta progression, tes crédits, ton escouade et ta base de données seront <b>effacés</b>.")

# --- bag (pouch) & inventory
g("' Potion ×'+G.potion+'<br><small>+40 '+img(HEART_URL,11)+' PV pour Slim</small>'","' Kit ×'+G.potion+'<br><small>+40 '+img(HEART_URL,11)+' PV pour Pod</small>'")
g("' Élixir ×'+G.elixir+'","' Nano-gel ×'+G.elixir+'")
g(" tous les PV d’un monstre</small>"," tous les PV d’une unité</small>")
g("panel('Sac','Utiliser un objet&nbsp;:'","panel('Soute','Utiliser un objet&nbsp;:'")
g("coach('Slim a déjà <b>tous ses PV</b>.')","coach('Pod a déjà <b>tous ses PV</b>.')")
g("coach('Tes monstres ont déjà<br><b>tous leurs PV</b>.')","coach('Tes unités ont déjà<br><b>tous leurs PV</b>.')")
g("panel('Élixir de vie','Qui soigner&nbsp;?'","panel('Nano-gel','Qui réparer&nbsp;?'")
g("'Soigné !','#7dffc6',1)}else","'Réparé !','#7dffc6',1)}else")
g("'Soigné !','#7dffc6',1)}","'Réparé !','#7dffc6',1)}")
g("body.innerHTML=edit?'Équipe un <b>cristal</b> : il colore Slim et renforce son élément de <b>50 %</b>.':'Le cristal ne se change qu’en bas de la tour.'","body.innerHTML=edit?'Équipe un <b>noyau</b> : il colore Pod, renforce son élément de <b>50 %</b> et remplit sa <b>Surcharge</b>.':'Le noyau ne se change qu’au sas d’arrimage.'")
g("t2.innerHTML='Slim · <b","t2.innerHTML='Pod · <b")
g("'Capture un monstre lié à : '","'Pirate une unité liée à : '")
g("'</b> or</span></div>","'</b> crédits</span></div>")
g("'</b> étoiles</span></div>'","'</b> puces</span></div>'")
g("' Boire une potion (+40 PV)'","' Utiliser un kit (+40 PV)'")
g("go.textContent=edit?'Entrer dans la tour':'Retour au combat'","go.textContent=edit?'Entrer dans la station':'Retour au combat'")
g("panel('Bestiaire · '","panel('Base de données · '")
g("info('Équipe de Slim',","info('Escouade de Pod',")
g("'mort')+'</p>'","'détruit')+'</p>'")
g("'Un sorcier a changé Slim en petite gelée.<br>Pour retrouver sa forme, il doit gravir la <b>tour lunaire</b>…<br>mais un loup-garou garde l’entrée.'","'L’IA de la station a déraillé et Pod a été mis au rebut.<br>Pour la redémarrer, il doit remonter la <b>station Ascension</b>…<br>mais un méca-chien garde le sas.'")

g("img(ITEMS.torch.url)+' Torche'","img(ITEMS.torch.url)+' Cellule d’énergie'")
g("img(ITEMS.potion.url)+' Potion'","img(ITEMS.potion.url)+' Kit de réparation'")
# --- leftovers: Slim -> Pod everywhere else (font name protected)
t=t.replace('SlimSerif','\x00FONT\x00').replace('Slim','Pod').replace('\x00FONT\x00','SlimSerif')
open('template.html','w').write(t);print('ok20')
