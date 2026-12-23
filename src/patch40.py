# Missions: three at a time, paid at once, in the tab that was locked (BIBLE-SF.md § 0.6 quindecies D).
t=open('template.html').read()
def rep(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:120]);t=t.replace(a,b)

rep("/* ---------- modules ---------- */\n","""/* ---------- missions ---------- */
// t text, n goal, c credits. The main one belongs to the ascension (S.boss1: 1 done, -1 missed), the others to the player (G.miss)
const BOSS_MIS={t:'Détruis le Boss 01 avant son réveil.',c:60}
const MIS={
 intact:{t:'Finis un combat sans perdre de PV.',n:1,c:20},
 contre:{t:'Réussis 3 contre-attaques.',n:3,c:20},
 sept:{t:'Tir chargé à 7 crans sur la faiblesse.',n:1,c:15},
 special:{t:'Déclenche 3 orbes spéciaux.',n:3,c:15},
 pirate:{t:'Pirate 2 unités.',n:2,c:25},
 pont:{t:'Finis un pont sans te mettre en veille.',n:1,c:30},
 instable:{t:'Détruis 2 orbes instables à temps.',n:2,c:20}}
function missFill(){const l=G.miss.l,out=G.miss.last;while(l.length<2){const free=Object.keys(MIS).filter(k=>k!==out&&!l.some(m=>m.k===k));l.push({k:free[rnd(free.length)],n:0})}}
function missInit(){const l=(G.miss?.l||[]).filter((m,i,a)=>MIS[m?.k]&&m.n>=0&&m.n<MIS[m.k].n&&a.findIndex(q=>q.k===m.k)===i).slice(0,2);G.miss={dot:0,...G.miss,l};missFill()}
missInit()
const toasts=[]
function missPay(text,c){G.gold+=c;G.miss.dot=1;toasts.push({text,c,t0:0});tone(660,.12,'triangle',.09);tone(880,.12,'triangle',.09,.1);tone(1320,.25,'triangle',.09,.2);buzz([20,30,20]);save();hud()}
function mission(k,n=1){if(!S?.p)return;const m=G.miss.l.find(m=>m.k===k);if(!m)return
 m.n+=n;if(m.n<MIS[k].n){save();return}
 // the next one takes the same line of the list
 const i=G.miss.l.indexOf(m);G.miss.last=k;G.miss.l.splice(i,1);missFill();if(!i)G.miss.l.reverse();missPay(MIS[k].t,MIS[k].c)}
function missionBoss(ok){if(S.boss1)return;S.boss1=ok?1:-1;if(ok)missPay(BOSS_MIS.t,BOSS_MIS.c);else save()}
// a hit on Pod is remembered for the room, also after a reload
const hurt=()=>{S.hurt=S.p+'.'+S.r}
const fightDone=()=>{if(S.hurt!==S.p+'.'+S.r)mission('intact')}
function drawToast(now){const d=toasts[0];if(!d||$('modal').open)return
 if(!d.t0)d.t0=now;const u=(now-d.t0)/3200;if(u>=1){toasts.shift();return}
 const c=ux,out=u<.04||u>.96;c.globalAlpha=out?.5:.95;c.fillStyle='#2d2623';c.fillRect(-OX,80,W0,31);c.fillStyle='#09cee9';c.fillRect(-OX,80,W0,1);c.globalAlpha=out?.6:1
 const s='MISSION FINIE',w=glyphs(s,'#86ffff',9).tw,q=glyphs('+'+d.c,'#fff4de',9).tw,x=108-Math.round((14+w+10+q+14)/2);blit(SP['mod/case-cochee'],x,85);txt(s,x+14,86,'#86ffff');txt('+'+d.c,x+24+w,86,'#fff4de');blit(V('carte-credit-petite'),x+26+w+q,85);txt(d.text,108,99,'#fff4de',9,.5);c.globalAlpha=1}
const misTab=()=>!S?.p?UI('onglet-verrouille'):SP['mod/onglet-missions'+(SC?.n==='missions'?'-actif':G.miss.dot?'-fini':'')]
function wrap(s,w){const L=[''];for(const m of s.split(' ')){const q=(L[L.length-1]+' '+m).trim();if(glyphs(q,'#fff4de',9).tw>w)L.push(m);else L[L.length-1]=q}return L}
function openMissions(){
 if($('modal').open||!S?.p)return;if(SC?.n==='missions')return closeMissions();if(SC?.pick)return
 const was=busy;busy=true;tone(540);G.miss.dot=0;save()
 pushSC({n:'missions',back:closeMissions,res:()=>{busy=was;hud()},draw:drawMissions,
  b:[{id:'kBack',r:[38,300,140,32],l:'Retour',f:closeMissions},shipBtn(()=>{closeMissions();$('oShip').onclick()}),{id:'kMis',r:[139,344,38,40],l:'Missions',f:closeMissions},gearBtn()]})
 $('sov').insertAdjacentHTML('afterbegin','<p class="sr">'+missRows().map(m=>m.t+' '+(m.s||m.n+' sur '+m.of)+', '+m.c+' crédits.').join(' ')+'</p>')}
function closeMissions(){if(SC?.n!=='missions'||$('modal').open)return;tone(540);popSC()}
const missRows=()=>[{...BOSS_MIS,main:1,n:S.boss1===1?1:0,of:1,s:S.boss1===1?'Réussie':S.boss1===-1?'Ratée':S.p>3?'Passée':''},...G.miss.l.map(m=>({...MIS[m.k],n:m.n,of:MIS[m.k].n}))]
function drawMissions(now){
 const c=ux,ink='#2d2623';headPod();purse();txt('MISSIONS',18,50,ink,15);c.fillStyle=ink;c.fillRect(120,56,80,1);c.fillRect(140,58,60,1)
 missRows().forEach((m,i)=>{const x=12,y=72+72*i,w=192,h=66
  c.fillStyle=ink;c.fillRect(x,y,w-4,h);c.fillRect(x,y,w,h-4);c.fillRect(x+w-4,y,2,h-2);c.fillStyle=m.main?'#ff9a3c':'#89817a';c.fillRect(x,y,w,1)
  txt(m.main?'PRINCIPALE':'MISSION',x+8,y+6,m.main?'#ff9a3c':'#c6bfb4',5)
  const g=glyphs(String(m.c),'#fff4de',9).tw;txt(m.c,x+w-8,y+6,'#fff4de',9,1);blit(V('carte-credit-petite'),x+w-8-g-15,y+5)
  blit(SP['mod/case-'+(m.n>=m.of?'cochee':'vide')],x+8,y+20);wrap(m.t,160).forEach((l,j)=>txt(l,x+23,y+21+12*j,'#fff4de'))
  blit(SP['mod/barre-vide'],x+23,y+52);const b=SP['mod/barre-pleine'];if(m.n>0&&b?.width){const k=1+Math.round(58*Math.min(1,m.n/m.of));c.drawImage(b,0,0,k,5,x+23,y+52,k,5)}
  txt(m.s||m.n+' / '+m.of,x+90,y+51,m.s==='Réussie'?'#86ffff':m.s?'#ff9a3c':'#c6bfb4')
  if(m.main&&m.s!=='Réussie')txt(m.s?'Prochaine ascension':'Pont 3',x+w-8,y+51,'#c6bfb4',9,1)})
 const p=held('kBack');c.fillStyle=ink;c.fillRect(38,300,140,30);c.fillStyle=p?'#86ffff':'#09cee9';c.fillRect(40,302,136,26);if(!p){c.fillStyle='#86ffff';c.fillRect(40,302,136,2);c.fillStyle='#057894';c.fillRect(40,326,136,2)}txt('RETOUR',108,310,ink,10,.5)
 blit(UI('onglet-pod'),lx(15,54),350);blit(UI('onglet-pirater-grise'),lx(78,54),350);blit(misTab(),lx(142,32),350);drawGear()}

/* ---------- modules ---------- */
""")
# tab
rep('<button id="oHack" aria-label="Pirater"></button></div>','<button id="oHack" aria-label="Pirater"></button><button id="oMis" aria-label="Missions"></button></div>')
rep("['oHack',75,344,62,40]]","['oHack',75,344,62,40],['oMis',139,344,38,40]]")
rep("blit(UI('onglet-verrouille'),lx(142,32),350)","blit(misTab(),lx(142,32),350)",2)
rep("blit(UI('onglet-verrouille'),lx(146,32),350)","blit(misTab(),lx(146,32),350)")
rep("$('oHack').disabled=camp||!S.p\n","$('oHack').disabled=camp||!S.p;$('oMis').disabled=!S.p;$('oMis').setAttribute('aria-label',S.p?'Missions'+(G.miss.dot?', une mission finie':''):'Verrouillé')\n")
rep("$('oHack').onclick=()=>throwStar()","$('oHack').onclick=()=>throwStar();$('oMis').onclick=()=>{if(idleUi())openMissions()}")
rep("b:[...(o.b||[]),shipBtn(()=>$('oShip').onclick()),gearBtn()]","b:[...(o.b||[]),shipBtn(()=>$('oShip').onclick()),misBtn(),gearBtn()]")
rep("l:'Pod',f})\n","l:'Pod',f}),misBtn=()=>({id:'kMis',r:[139,344,38,40],l:'Missions',f:()=>{if(idleUi())openMissions()}})\n")
rep("shipBtn(closeSkin),gearBtn()]","shipBtn(closeSkin),{...misBtn(),r:[144,344,34,40],f:()=>{SC.roll.finish();openMissions()}},gearBtn()]")
rep(" drawModCard(c,now)\n"," drawModCard(c,now);drawToast(now)\n")
rep("img.orbe{image-rendering",".sr{position:absolute;width:1px;height:1px;overflow:hidden;opacity:0;margin:0}img.orbe{image-rendering")
# what makes them go forward
rep("async function riposte(){\n","async function riposte(){\n mission('contre')\n")
rep("  hitFoe(e,dmg,charged)}\n hud();await wait(charged?350:120)\n","  hitFoe(e,dmg,charged);if(charged&&c>=PW_N&&weak)mission('sept')}\n hud();await wait(charged?350:120)\n")
rep("done.add(k)\n   const r=k/NC|0,c=k%NC,sp=","done.add(k);mission('special')\n   const r=k/NC|0,c=k%NC,sp=")
rep("function defuse(o){\n","function defuse(o){\n mission('instable')\n")
rep("  return nextRoom()}\n const max=","  return nextRoom()}\n mission('pirate');fightDone()\n const max=")
rep("async function knockout(){\n dropMods();view.md=null\n","async function knockout(){\n dropMods();view.md=null;if(bossIs(1))missionBoss(1);fightDone()\n")
rep("bossStage(2);foe.hp=Math.max","missionBoss(0);bossStage(2);foe.hp=Math.max")
rep(" if(!S.p||S.r<2)return next()\n"," if(!S.p||S.r<2)return next()\n const climb=()=>{mission('pont');return next()}\n")
rep("return goCamp()}return next()}","return goCamp()}return climb()}")
rep(" if(c===1){G.torch--;return goCamp()}\n return next()\n"," if(c===1){G.torch--;return goCamp()}\n return climb()\n")
# hits on Pod
rep("else{S.hp=Math.max(0,S.hp-dmg);if(!ok)","else{hurt();S.hp=Math.max(0,S.hp-dmg);if(!ok)")
rep("S.poison--;S.hp=","S.poison--;hurt();S.hp=")
rep("S.hp-=d;view.slimHurt","if(d)hurt();S.hp-=d;view.slimHurt")
# help
rep("<p><b>Mode veille</b> · une cellule","<p><b>Missions</b> · trois à la fois, dans l’onglet Missions. Une mission finie paie tout de suite.</p><p><b>Mode veille</b> · une cellule")
open('template.html','w').write(t)
