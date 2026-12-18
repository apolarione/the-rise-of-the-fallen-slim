/* ---------- rooms & paliers ---------- */
const byName=n=>M.find(m=>m.name===n)
const roleOf=n=>n==='Braise'?null:byName(n)?.role
const healers=()=>S.allies.filter(a=>a.hp>0&&roleOf(a.name)==='healer').length
const hasBag=()=>S.allies.some(a=>a.hp>0&&roleOf(a.name)==='bag')
const mkAlly=(name,max)=>({name,power:name==='Braise'?0:byName(name).power,hp:max,max})
const ROLE={healer:'<b style="color:#7dffc6">Soigneur</b> : soigne l’équipe à chaque coup.',bag:'<b style="color:#ffd970">Sac</b> : butin ×2… mais s’il meurt, tu perds tout !'}
const tipOn=k=>!G.skip&&!(G.learn||{})[k]
function tip(k,html){if(!tipOn(k))return false;(G.learn??={})[k]=1;save();coach(html+'<a class="skip">Passer les astuces</a>');return true}
async function tutoChoice(){
 busy=true;coach();hud();float(foeX(),GY-70,'À bout de forces','#ffd970',1);tone(300,.3,'triangle',.08)
 await wait(700)
 const c=await panel('Garou est à terre','Il ne peut plus se battre.<br>À toi de choisir&nbsp;:<p><b style="color:#ff6b6b">L’achever</b> · tu gagnes <b>30 '+img(COIN_URL,14)+' or</b>,<br>mais Slim reste seul…<br>et seul, il est <b>très faible</b>.</p><p><b style="color:#ffd970">'+img(starIcon.toDataURL(),15)+' Le capturer</b> · il devient<br>ton compagnon<br>et <b>triple tes dégâts</b>.</p>',[[img(starIcon.toDataURL(),18)+' Le capturer'],['L’achever · 30 '+img(COIN_URL,16)+' or']],byName('Garou').pic)
 if(c===0){spawnFx('capture_flash',6,foeX(),GY-30,90,500);tone(900,.25);tone(1318,.35,'triangle',.11,.2);await tween(view,{sc:.1,a:0},300,E.in);return captured()}
 foe.hp=0;hud();return knockout()
}
const img=(url,h=18)=>'<img src="'+url+'" alt="" style="height:'+h+'px;image-rendering:pixelated;vertical-align:middle">'
function newRun(aff){
 S={aff,p:G.tuto?1:0,r:0,room:0,poison:0,hp:100,max:100,allies:[],dex:[],met:[],camp:0,coach:{}}
 G.started=1;fillFresh();enterRoom()
}
async function enterRoom(){
 S.room=S.p?roomIdx(S.p,S.r):0;S.camp=0;coach()
 let m,guard=false
 if(!S.p)m=byName('Garou')
 else{guard=S.r===2;const pool=guard&&S.p%3===0?['Drake écarlate']:poolOf(S.p),fresh=pool.filter(n=>!dex.includes(n)),pk=fresh.length&&Math.random()<.6?fresh:pool;m=byName(S.next&&byName(S.next)?S.next:pk[rnd(pk.length)])}
 S.next=m.name
 const k=scaleOf(Math.max(1,S.p)),g=guard&&m.name!=='Drake écarlate'?1.3:1
 foe={...m,life:Math.round(m.life*k.life*g),atk:Math.round(m.atk*k.atk*(guard?1.1:1)),count:m.every,guard};foe.hp=foe.life;S.met.push(foe.name)
 save()
 scene.animate([{opacity:0},{opacity:1}],{duration:380})
 ball=null;Object.assign(view,{sc:.2,a:0,dx:30,dy:0})
 busy=true;hud()
 banner(S.p?(guard?'Gardien du palier '+S.p:'Palier '+S.p+' · salle '+(S.r+1)):'Le parvis de la tour')
 await tween(view,{sc:1,a:1,dx:0},450,E.back)
 float(foeX(),GY+16,guard?'Gardien !':dex.includes(foe.name)?foe.name:'Nouveau !',guard?'#ff9a6b':dex.includes(foe.name)?'#fff':'#7dffc6',1)
 if(S.p&&S.r===0){const i=G.stranded.findIndex(s=>s.p===S.p)
  if(i>=0){const st=G.stranded.splice(i,1)[0];S.allies.push(...st.allies);save();hud()
   await panel('Retrouvailles !','<b>'+st.allies.map(a=>a.name).join(', ')+'</b> t’attendai'+(st.allies.length>1?'ent':'t')+' ici.',[['Au combat !']],picOf(st.allies[0].name))}}
 busy=false;hud();armHint()
 if(!S.p)S.tm=0
 else if(S.p===1&&S.r===0){await wait(400);tip('palier','Chaque <b>palier</b> compte 3 salles. La 3ᵉ cache un <b>gardien</b>. Plus haut : monstres plus forts, meilleur butin.')}
}
function portrait(pic){const c=document.createElement('canvas');c.width=pic.width;c.height=pic.height;c.className='pic';c.getContext('2d').drawImage(pic,0,0);return c}
// returns [gold, extra-items html]
function loot(){
 const bag=hasBag(),base=S.p?4+3*S.p+rnd(4)+(foe.guard?6+3*S.p:0):30,n=base*(bag?2:1),out=[]
 G.gold+=n
 if(foe.guard){
  if(Math.random()<(bag?.7:.4)){const k=S.p>=3&&Math.random()<.35?'rare':'egg';G[k]++;out.push(img(ITEMS[k].url)+' '+ITEMS[k].name)}
  if(Math.random()<(bag?.6:.35)){G.torch++;out.push(img(ITEMS.torch.url)+' Torche')}}
 else if(bag&&Math.random()<.25){G.potion++;out.push(img(ITEMS.potion.url)+' Potion')}
 save();return[n,out.join(' · ')]
}
async function captured(){
 ball=null;const isNew=!dex.includes(foe.name);if(isNew){dex.push(foe.name);saveDex()}
 S.dex.push(foe.name)
 if(foe.name==='Garou'){G.garou=1;G.tuto=1;save();confetti()
  await panel('Garou te rejoint !','Il veille désormais sur Slim : <b>+'+GAROU+' dégâts</b> à chaque coup, et les monstres ne l’attaquent jamais.',[['Entrer dans la tour']],wolfPic)
  return nextRoom()}
 const max=Math.max(12,Math.round(foe.life*.6));S.allies.push(mkAlly(foe.name,max))
 const e=ELEM[foe.power],gem=giveCrystal(foe.power),role=foe.role
 const[n,items]=loot();confetti();coinShower(n,arenaPt(foeX(),GY-20))
 await panel(foe.name+' capturé !',(isNew?'<b class="new">Nouveau !</b> ':'')+'Rejoint l’équipe · <b>'+max+' PV</b><br>'+(role?ROLE[role]:'<b style="color:'+e.fx+'">+1</b> aux runes '+e.name.toLowerCase())+(gem?'<br>'+img(CRY_URL[foe.power],24)+' <b style="color:'+e.fx+'">'+cryName(foe.power)+' !</b>':'')+(items?'<br>'+items:''),[[S.r===2?'Fin du palier':'Salle suivante']],foe.pic)
 nextRoom(items)
}
async function knockout(){
 const flee=!S.p&&SP.garou_flee?.width
 coach();if(flee){view.flee=performance.now();view.a=0;tone(220,.25,'sawtooth',.06)}else{shatter();spawnFx('ko_burst',6,foeX(),GY-30,76,520)}
 const[n,items]=loot();coinShower(n,arenaPt(foeX(),GY-24))
 G.stars++;flyer(arenaPt(foeX(),GY-30),starTarget(),'#ffd970',150,650,7);setTimeout(()=>{bumpStars();hud();tone(1200,.2)},800)
 if(!flee)await tween(view,{a:0,dy:12},300,E.in)
 if(items)float(foeX(),GY-46,'+ '+items.replace(/<[^>]+>/g,'').trim(),'#ffe9a0',1)
 if(!S.p){G.tuto=1;G.garou=0;save();await wait(1500);await panel('Garou est vaincu','Blessé, il s’enfuit dans la nuit<br>en lâchant <b>'+n+' '+img(COIN_URL,14)+' or</b>.<p>Mais seul,<br>Slim est <b>très faible</b>&nbsp;:<br>capture vite des monstres<br>pour t’aider !</p>',[['Entrer dans la tour']],flee?SP.flee_pic:wolfPic);return nextRoom()}
 await wait(1500)
 nextRoom(items)
}
async function nextRoom(items){
 S.next=null
 if(!S.p){S.p=1;S.r=0;return enterRoom()}
 if(S.r<2){S.r++;return enterRoom()}
 G.best=Math.max(G.best,S.p);let gem=-1
 if(S.p%3===0){const miss=[0,1,2,3].filter(e=>!inv.crystals.includes(e));if(miss.length){gem=miss[rnd(miss.length)];giveCrystal(gem)}}
 save();busy=true;hud();confetti()
 const LT=SP.level_up_banner?'Palier '+S.p:'Palier '+S.p+' terminé !',LB=(SP.level_up_banner?'<img class="lvl" src="'+SPR.level_up_banner+'" alt="">':'')+(gem>=0?img(CRY_URL[gem],26)+' <b style="color:'+ELEM[gem].fx+'">'+cryName(gem)+' !</b><br>':'')+(items?items+'<br>':'')+'<div class="choice">Slim · '+img(HEART_URL,14)+' <b>'+S.hp+' / '+S.max+' PV</b></div>'
 if(tipOn('camp')){(G.learn??={}).camp=1;if(G.torch<1)G.torch=1;save()
  await panel(LT,LB,[['Continuer']])
  const c0=await panel('Le feu de camp','Entre deux paliers,<br>allume un <b>'+img(FIRE_URL,20)+' feu de camp</b><br>avec une '+img(ITEMS.torch.url,18)+' torche&nbsp;:<p>· l’équipe récupère <b style="white-space:nowrap">'+img(HEART_URL,15)+' tous ses PV</b><br>· un <b>marchand</b> passe<br>&nbsp;&nbsp;(potions, œufs, torches…)<br>· tu peux faire <b>couver un œuf</b></p>Sinon, tu montes directement…<br>sans soin.',[['Allumer le feu · 1 '+img(ITEMS.torch.url,18)],['Monter sans se reposer']],null,false,'parch')
  if(c0===0){G.torch--;return goCamp()}S.p++;S.r=0;return enterRoom()}
 const c=await panel(LT,LB,[['↑ Monter au palier '+(S.p+1)],['Feu de camp · 1 '+img(ITEMS.torch.url,16)+' ('+G.torch+')',G.torch<1]])
 if(c===1){G.torch--;return goCamp()}
 S.p++;S.r=0;enterRoom()
}
async function goCamp(){await campfire();S.shop=null;S.next=null;S.p++;S.r=0;fillFresh();enterRoom()}
async function allyDown(a){
 await wait(250)
 if(G.elixir>0){G.elixir--;a.hp=Math.ceil(a.max/2);a.hit=performance.now();const[x,y]=allyPos(a);float(x,y-10,'Élixir !','#7dffc6',1);tone(660,.2);tone(990,.3,'triangle',.1,.12);save();hud();return}
 S.allies.splice(S.allies.indexOf(a),1);tone(140,.5,'sawtooth',.07);buzz([40,40,80])
 let lost=''
 if(roleOf(a.name)==='bag'&&!hasBag()){lost='<br><b style="color:#ff9ab0">Le sac est perdu : tout ton butin aussi.</b>';G.gold=0;G.potion=0;G.elixir=0;G.torch=0;G.egg=0;G.rare=0}
 save();hud()
 await panel(a.name+' est mort','Il ne reviendra pas.'+lost,[['Continuer']],picOf(a.name))
}
async function gameOver(){
 await wait(300);tone(120,.6,'sawtooth',.07);coach()
 if(!S.p){await panel('Le loup est trop fort…','Seule la <b>glace</b> le blesse vraiment. Réessaie !',[['Réessayer']],byName('Garou').pic);return newRun(1)}
 const alive=S.allies.filter(a=>a.hp>0)
 if(alive.length){const st=G.stranded.find(s=>s.p===S.p);if(st)st.allies.push(...alive);else G.stranded.push({p:S.p,allies:alive})}
 S.dead=1;G.run=null
 if(G.torch<1)G.torch=1
 save()
 await panel('Slim est tombé…','Il se réveille en bas de la tour.'+(alive.length?'<br><b>'+alive.map(a=>a.name).join(', ')+'</b> l’attend'+(alive.length>1?'ent':'')+' au palier '+S.p+'.':''),[['Repartir']])
 newRun(await prepare())
}

/* ---------- juice ---------- */
function banner(text){const b=$('banner');b.textContent=text;b.classList.remove('show');void b.offsetWidth;b.classList.add('show')}
function coach(html,step){const c=$('coach');if(!html){c.classList.remove('show');return}if(step&&S.coach[step])return;if(step)S.coach[step]=1;c.innerHTML=html;c.classList.add('show')}
$('coach').onclick=e=>{if(e.target.classList.contains('skip')){G.skip=1;save()}coach()}
const starTarget=()=>{const b=$('stars').getBoundingClientRect();return[b.left+16,b.top+19]}
let coinsFlying=0,goldShown=null
function coinShower(total,[x,y]){
 const n=Math.min(16,Math.max(4,Math.round(total/2))),now=performance.now(),bag=S.allies.find(a=>a.hp>0&&roleOf(a.name)==='bag')
 let left=total;if(goldShown==null)goldShown=G.gold-total
 for(let i=0;i<n;i++){const v=i===n-1?left:Math.floor(total/n);left-=v;coinsFlying++
  parts.push({k:'coin',x,y,vx:(Math.random()-.5)*260,vy:-180-Math.random()*220,t0:now+i*28,last:0,val:v,spin:Math.random()*6,bag})}
 tone(988,.08);tone(1318,.1,'triangle',.08,.06)
}
function coinTarget(p){if(p.bag&&S.allies.includes(p.bag)){const[ax,ay]=allyPos(p.bag);return arenaPt(ax,ay+10)}return slimCenter()}
function stepCoin(p,now){
 const dt=Math.min(.05,(now-(p.last||now))/1000);p.last=now;const age=(now-p.t0)/1000
 const floor=arenaPt(0,GY+4)[1]
 if(age<.6){p.vy+=900*dt;p.x+=p.vx*dt;p.y+=p.vy*dt;if(p.y>floor){p.y=floor;p.vy*=-.45;p.vx*=.7}}
 else{const[tx,ty]=coinTarget(p),dx=tx-p.x,dy=ty-p.y,d=Math.hypot(dx,dy)||1,acc=2600+age*4000
  p.vx=p.vx*.86+dx/d*acc*dt;p.vy=p.vy*.86+dy/d*acc*dt;p.x+=p.vx*dt;p.y+=p.vy*dt
  if(d<16){coinsFlying--;goldShown=(goldShown??G.gold)+p.val;const g=$('goldv');if(g)g.textContent=goldShown;const s=$('stars');s.classList.remove('bump');void s.offsetWidth;s.classList.add('bump')
   tone(1500+Math.random()*500,.05,'square',.03);if(SP.coin_sparkle?.width)parts.push({k:'img',img:SP.coin_sparkle,frames:4,x:tx,y:ty,t0:now,dur:280,size:22});else burst(tx,ty,'#ffd970',3,.5);if(!coinsFlying){goldShown=null;hud()};return true}}
 const sx=Math.abs(Math.cos(age*10+p.spin)),s=14
 fxx.globalCompositeOperation='source-over';if(COIN_FR.length)fxx.drawImage(COIN_FR[Math.floor(age*14+p.spin)%8],p.x-8,p.y-8,16,16);else fxx.drawImage(coinIcon,p.x-s*sx/2,p.y-s/2,Math.max(2,s*sx),s);fxx.globalCompositeOperation='lighter'
 if(age>2.5){coinsFlying--;if(!coinsFlying){goldShown=null;hud()}return true}
}
function shatter(){
 if(!foe)return;const p=foe.pic,g=p.getContext('2d'),d=g.getImageData(0,0,p.width,p.height).data,now=performance.now()
 const step=Math.max(2,Math.round(p.width/26)),sc=foe.s*AK,[ox,oy]=arenaPt(foeX()-p.width*foe.s/2,GY-p.height*foe.s-(foe.fly?14:0))
 for(let y=0;y<p.height;y+=step)for(let x=0;x<p.width;x+=step){const i=(y*p.width+x)*4;if(d[i+3]<128)continue
  const a=Math.random()*6.28,v=60+Math.random()*160;parts.push({k:'spark',x:ox+x*sc,y:oy+y*sc,vx:Math.cos(a)*v,vy:Math.sin(a)*v-90,color:'rgb('+d[i]+','+d[i+1]+','+d[i+2]+')',t0:now,dur:500+Math.random()*400,size:Math.max(2,step*sc*.9)})}
 view.shake=now+260;tone(70,.35,'sawtooth',.08);tone(200,.25,'square',.04,.05);buzz([20,30,40])
}
function confetti(){const now=performance.now(),W=innerWidth;for(let i=0;i<60;i++)parts.push({k:SP.confetti?.width?'img':'spark',img:SP.confetti,frames:6,fr:i%6,x:W/2+(Math.random()-.5)*W*.6,y:innerHeight*.35,vx:(Math.random()-.5)*300,vy:-200-Math.random()*300,color:['#ffd970','#7dffc6','#ff8aa8','#8ff0ff','#c991ff'][i%5],t0:now+i*6,dur:900+Math.random()*600,size:3+Math.random()*3})
 tone(784,.15);tone(988,.15,'triangle',.1,.1);tone(1318,.3,'triangle',.1,.2)}

/* ---------- dialogs ---------- */
function panel(title,body,buttons,pic,dismiss,cls='frame'){
 return new Promise(res=>{
  const m=$('modal');m.className=cls;m.innerHTML='';if(pic)m.append(portrait(pic))
  const h=document.createElement('h2');h.textContent=title;const d=document.createElement('div');d.className='body';d.innerHTML=body;m.append(h,d)
  buttons.forEach(([label,off],i)=>{const b=document.createElement('button');if(/</.test(label))b.innerHTML=label;else b.textContent=label;b.disabled=!!off;if(i===0)b.className='primary';b.onclick=()=>{m.close();tone(540);res(i)};m.append(b)})
  m.oncancel=e=>{if(!dismiss)e.preventDefault();else res(-1)}
  m.showModal()
 })
}
function info(title,body,pic){if(!busy&&!$('modal').open)panel(title,body,[['Fermer']],pic,true,'parch')}
$('help').onclick=async()=>{if(busy||$('modal').open)return;const c=await panel('La tour lunaire','<p><b>Combat</b> · glisse une rune vers sa voisine pour en aligner 3. Vise la <b>faiblesse</b> du monstre.</p><p><b>Capture</b> · affaiblis-le sans le mettre K.O., puis lance une <b>étoile</b>.</p><p><b>Paliers</b> · 3 salles puis un gardien. Plus haut : plus fort, plus de butin. Aucun soin gratuit.</p><p><b>Feu de camp</b> · une torche : soin, marchand, couveuse à œufs.</p><p><b>Soigneur</b> soigne l’équipe, le <b>sac</b> double le butin (mais s’il meurt, tu perds tout). Un monstre à 0 PV meurt pour de bon, sauf avec un <b>élixir</b>.</p><p>Si Slim tombe, il revient en bas ; ses monstres l’attendent là où il est tombé.</p>',[['Fermer'],['Nouvelle partie']],null,true,'parch')
 if(c===1&&await panel('Nouvelle partie ?','Ta progression, ton or, tes monstres et ton bestiaire seront <b>effacés</b>. Le tutoriel recommencera.',[['Tout effacer'],['Annuler']],null,true,'parch')===0){save=()=>{};['slimland-save','slimland-inv','slimland-dex'].forEach(k=>{try{localStorage.removeItem(k)}catch(e){}});location.reload()}}
$('team').onclick=()=>{info('Équipe de Slim',(G.garou?'<p>'+img(wolfPic.toDataURL(),28)+' <b>Garou</b> · +'+GAROU+' à chaque coup</p>':'')+'<p>'+img(slimPreview(S.aff).toDataURL(),28)+' <b>Slim</b> · '+S.hp+' / '+S.max+' PV · '+ELEM[S.aff].name+' ×1,5</p>'+S.allies.map(a=>{const r=roleOf(a.name);return '<p>'+img(picUrl(a.name),24)+' <b>'+a.name+'</b> · '+a.hp+'/'+a.max+' PV · '+(r==='healer'?'soigneur':r==='bag'?'sac':'renforce '+ELEM[a.power].name.toLowerCase())+'</p>'}).join('')+(G.stranded.length?'<p>⚑ En attente : '+G.stranded.map(s=>s.allies.map(a=>a.name).join(', ')+' (palier '+s.p+')').join(' · ')+'</p>':''))}
$('stars').onclick=()=>{if(!busy&&!$('modal').open)inventory(false)}
$('capture').onclick=()=>S.camp?openShop():throwStar()
function bestiary(dismiss){
 const cards=M.map(m=>{const got=dex.includes(m.name)
  return '<div class="dx"><img src="'+(got?m.url:m.dark)+'" alt=""><b>'+(got?m.name:'???')+'</b>'+(got?'<span>'+(m.role==='healer'?img(HEART_URL,11)+' Soigneur':m.role==='bag'?(ORBI[0]?img(ORBI[0].toDataURL(),12)+' ':'')+'Sac':img(ICON_URL[m.power],11)+' '+ELEM[m.power].name)+'</span>':'<span>'+tierText(m).replace(' · ','<br>')+'</span>')+'</div>'}).join('')
 return panel('Bestiaire · '+dex.length+' / '+M.length,'<div class="dexgrid">'+cards+'</div>',[[dismiss?'Fermer':'Nouvelle partie']],null,dismiss,'parch tall')
}
$('book').onclick=()=>{if(S.camp)return leaveCamp();if(!busy)bestiary(true)}
$('weak').onclick=()=>S.camp?openNest():$('tip').onclick()
$('tip').onclick=()=>{if(!foe||S.camp)return;info(foe.name,(foe.guard?'<p><b>♛ Gardien du palier</b></p>':'')+'<p>'+foe.hp+' / '+foe.life+' PV · frappe '+foe.atk+' tous les '+foe.every+' coups</p><p>Faiblesse : <b>'+ELEM[foe.weak].name+' ×2</b></p><p>'+AB[foe.ab]+'</p><p>Capturé : '+(foe.role?ROLE[foe.role]:'+1 aux runes '+ELEM[foe.power].name.toLowerCase())+'</p>',foe.pic)}

