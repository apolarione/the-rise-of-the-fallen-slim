import re
t=open('template.html').read()
def rep(a,b,n=1):
  global t;assert t.count(a)==n,(t.count(a),a[:100]);t=t.replace(a,b)
# ---- difficulty
rep("foe={...m,life:Math.round(m.life*k.life*g),atk:Math.round(m.atk*k.atk*(guard?1.1:1)),","foe={...m,life:Math.round(m.life*k.life*g*(S.p?1.25:1)),atk:Math.round(m.atk*k.atk*(guard?1.1:1)*(S.p?1.3:1)),")
# ---- stars are rare: no star from star tiles, only guardians drop one, pricier in shops
rep("if(v.sp===3){G.stars++;flyer(cellPt(r,c),(()=>{const b=$('stars').getBoundingClientRect();return[b.left+16,b.top+19]})(),'#ffd970',0,650,7);setTimeout(()=>{bumpStars();hud();tone(1200,.2)},650)}}","}")
rep(" G.stars++;flyer(arenaPt(foeX(),GY-30),starTarget(),'#ffd970',150,650,7);setTimeout(()=>{bumpStars();hud();tone(1200,.2)},800)",
    " if(foe.guard){G.stars++;flyer(arenaPt(foeX(),GY-30),starTarget(),'#ffd970',150,650,7);setTimeout(()=>{bumpStars();hud();tone(1200,.2)},800)}")
t,n=re.subn(r"\['stars',(\d+)\]",lambda m:"['stars',"+str(int(m.group(1))*2+6)+"]",t);assert n>=2,n
# ---- team of 2
rep("async function captured(){","""const TEAM=3
async function addAlly(a,pic){
 if(S.allies.length<TEAM){S.allies.push(a);return 1}
 const c=await panel('Équipe pleine','Slim ne peut garder<br>que <b>'+TEAM+' monstres</b>.<p>Qui relâcher&nbsp;?</p>',[...S.allies.map(x=>[img(picUrl(x.name),22)+' '+x.name]),[img(picUrl(a.name),22)+' '+a.name+' (nouveau)']],pic||picOf(a.name))
 if(c>=0&&c<S.allies.length){S.allies.splice(c,1,a);save();hud();return 1}
 return 0
}
async function captured(){""")
rep("const max=Math.max(12,Math.round(foe.life*.6));S.allies.push(mkAlly(foe.name,max))","const max=Math.max(12,Math.round(foe.life*.6)),kept=await addAlly(mkAlly(foe.name,max),foe.pic)")
rep("'Rejoint l’équipe · <b>'+max+' PV</b><br>'","(kept?'Rejoint l’équipe · <b>'+max+' PV</b>':'Relâché dans la tour')+'<br>'")
rep("b.onclick=()=>{if(SP.egg_hatch?.width&&!b.dataset.go)","b.onclick=async()=>{if(SP.egg_hatch?.width&&!b.dataset.go)")
rep("G.incub.splice(i,1);const a=hatchling(e.kind);S.allies.push(a);S.dex.push(a.name);","G.incub.splice(i,1);const a=hatchling(e.kind);S.dex.push(a.name);const kept=await addAlly(a);")
rep("draw(img(byName(a.name).url,48)+'<br><b>'+a.name+'</b> est né !'+(isNew?' <b class=\"new\">Nouveau</b>':''))","draw(img(byName(a.name).url,48)+'<br><b>'+a.name+'</b> est né !'+(isNew?' <b class=\"new\">Nouveau</b>':'')+(kept?'':'<br>Il retourne à la nature.'))")
rep("if(i>=0){const st=G.stranded.splice(i,1)[0];S.allies.push(...st.allies);save();hud()","if(i>=0&&S.allies.length<TEAM){const st=G.stranded.splice(i,1)[0],back=st.allies.splice(TEAM-S.allies.length);if(back.length)G.stranded.push({p:S.p,allies:back});S.allies.push(...st.allies);save();hud()")
# ---- death is final (allies and Garou for the run)
t,n=re.subn(r" if\(G\.elixir>0\)\{G\.elixir--;a\.hp=Math\.ceil\(a\.max/2\);[^\n]*?return\}\n","",t);assert n==1
t,n=re.subn(r" if\(G\.elixir>0\)\{G\.elixir--;S\.gh=Math\.ceil\(S\.gm/2\);[^\n]*?return\}\n","",t);assert n==1
rep("await panel('Garou est à terre','Il se relèvera au prochain<br>'+img(FIRE_URL,18)+' <b>feu de camp</b>.<p>D’ici là, Slim se bat<br><b>sans ses dégâts ×3</b>…</p>',[['Continuer']],SP.flee_pic||wolfPic)",
    "await panel('Garou est mort','Il ne reviendra pas<br>de cette ascension.<p>Slim se bat désormais<br><b>sans ses dégâts ×3</b>…</p>',[['Continuer']],wolfPic)")
rep("S.gh=S.gm;S.allies.forEach(a=>a.hp=a.max);","S.gh=S.gh>0?S.gm:0;S.allies.forEach(a=>a.hp=a.max);")
rep("if(G.garou&&S.gh<=0&&SP.garou_sleep){","if(0){")
rep("else if(G.garou&&wolf.complete&&wolf.naturalWidth){","else if(wolfUp()&&wolf.complete&&wolf.naturalWidth){")
rep("for(const[a,r]of[...(G.garou?[[garouX(),34]]:[])","for(const[a,r]of[...(wolfUp()?[[garouX(),34]]:[])")
rep("if(G.garou&&SP.garou_sleep){const i=Math.floor(t/520)%4;g.drawImage(SP.garou_sleep","if(wolfUp()&&SP.garou_sleep){const i=Math.floor(t/520)%4;g.drawImage(SP.garou_sleep")
rep("const spots=G.garou?","const spots=wolfUp()?")
rep("(S.gh>0?S.gh+' / '+S.gm+' PV · dégâts ×3':'à terre jusqu’au feu de camp')","(S.gh>0?S.gh+' / '+S.gm+' PV · dégâts ×3':'mort')")
rep("le frappent aussi&nbsp;:<br>s’il tombe, il se relève<br>au prochain '+img(FIRE_URL,16)+' <b>feu de camp</b>.","le frappent aussi&nbsp;:<br>s’il meurt, il ne reviendra pas<br>de cette ascension.")
rep("Un monstre à 0 PV meurt pour de bon, sauf avec un <b>élixir</b>.","Slim garde <b>3 monstres</b> au plus. Un monstre à 0 PV meurt pour de bon, Garou aussi. Le <b>sac</b> en combat contient potions et élixirs.")
# ---- elixir = full heal for a creature
rep("ITEMS.elixir.desc='Sauve un monstre<br>de la mort'","ITEMS.elixir.desc='Soigne un monstre<br>'+H+' tous ses PV'")
rep("desc:'Sauve un monstre de la mort'","desc:'Soigne tous les PV d’un monstre'")
# ---- mini bag in combat
t,n=re.subn(r"\{const q=\$\('quaff'\);if\(q\)\{.*?q\.onclick=\(\)=>drink\(\)\}\}",
 "{const q=$('quaff');if(q){const n=G.potion+G.elixir,on=n>0&&!!foe&&!S.camp&&S.p>0;q.hidden=!on;if(on){q.innerHTML='<img src=\"'+(ORBI[0]?(window.BAGU||=ORBI[0].toDataURL()):ITEMS.potion.url)+'\" alt=\"\">×'+n;q.disabled=false;q.title='Sac'}q.onclick=()=>pouch()}}",t,flags=re.S);assert n==1
rep("async function drink(){","""async function pouch(){
 if(busy||!foe||S.camp||$('modal').open)return
 const opts=[]
 if(G.potion>0)opts.push(['potion',img(ITEMS.potion.url,22)+' Potion ×'+G.potion+'<br><small>+40 '+img(HEART_URL,11)+' PV pour Slim</small>'])
 if(G.elixir>0)opts.push(['elixir',img(ITEMS.elixir.url,22)+' Élixir ×'+G.elixir+'<br><small>'+img(HEART_URL,11)+' tous les PV d’un monstre</small>'])
 if(!opts.length)return
 const c=await panel('Sac','Utiliser un objet&nbsp;:',[...opts.map(o=>[o[1]]),['Fermer']],ORBI[0]||null,true)
 const k=opts[c]?.[0]
 if(k==='potion'){if(S.hp>=S.max){coach('Slim a déjà <b>tous ses PV</b>.');return}return drink()}
 if(k==='elixir'){
  const tg=[...(wolfUp()&&S.gh<S.gm?[{n:'Garou',g:1}]:[]),...S.allies.filter(a=>a.hp>0&&a.hp<a.max).map(a=>({n:a.name,a}))]
  if(!tg.length){coach('Tes monstres ont déjà<br><b>tous leurs PV</b>.');return}
  const j=await panel('Élixir de vie','Qui soigner&nbsp;?',[...tg.map(x=>[img(x.g?wolfPic.toDataURL():picUrl(x.n),22)+' '+x.n+' · '+(x.g?S.gh+' / '+S.gm:x.a.hp+' / '+x.a.max)+' PV']),['Annuler']],ITEMS.elixir.pic,true)
  const x=tg[j];if(!x)return
  G.elixir--;if(x.g){S.gh=S.gm;float(garouX(),GY-80,'Soigné !','#7dffc6',1)}else{x.a.hp=x.a.max;x.a.hit=0;const[ax,ay]=allyPos(x.a);float(ax,ay-10,'Soigné !','#7dffc6',1)}
  tone(660,.2);tone(990,.3,'triangle',.1,.12);save();hud()}
}
async function drink(){""")
rep("PV bas ! Touche la <b>potion</b> sous ta barre de vie : +40 '+img(HEART_URL,13)+' PV.","PV bas ! Ouvre le <b>sac</b> en haut à droite<br>pour boire une potion&nbsp;: +40 '+img(HEART_URL,13)+' PV.")
open('template.html','w').write(t);print('ok16')
t=open('template.html').read()
assert t.count("(G.garou&&S.p&&!camp?")==1
t=t.replace("(G.garou&&S.p&&!camp?","(wolfUp()&&S.p&&!camp?");open('template.html','w').write(t);print('ok16b')
