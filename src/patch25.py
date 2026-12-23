# Patch 25: combat V2, part 2 (BIBLE-SF.md § 0.4). The enemy turn is played in
# real time: slide left on the button to dodge (300 ms window), tap to defend
# (500 ms). One attempt per strike; every enemy has a fixed rhythm.
t=open('template.html').read()
def rep(a,b,n=1):
  global t;assert t.count(a)==n,(t.count(a),a[:110]);t=t.replace(a,b)
def cut(a,z,b):
  global t;assert t.count(a)==1,(t.count(a),a[:110]);i=t.index(a);j=t.index(z,i+len(a));t=t[:i]+b+t[j:]

rep("async function foeAttack(){\n","""// ms from the start of the telegraph to the impact; negative = feint
const RHY={'Siphon':1000,'Holospectre':1250,'Arachnodrone':900,'Sporoïde':1150,'Conteneur vorace':1350,'Colosse blindé':1600,'Rat cyborg':750,'Nanovase':1200,'Crabe cryo':1100,'IA corrompue':950,'Plasmoïde':850,'Datacube':1050,'Cerbère':1200}
function rhythm(f){if(f.name==='Drake-X')return[1000,-800,700,600]
 const d=RHY[f.name]||1100;return f.guard?S.p<2?[d,Math.max(600,d*.7)]:[d,Math.max(600,d*.7),Math.max(550,d*.6)]:[d]}
const SHARE=[0,1,.6,.45]
const WIN={dodge:[-200,100],def:[-350,150]}
let atk=null,burnt=0
const winMul=()=>G.slow?1.5:1
const inWin=(k,t)=>{const o=t-atk.beat,m=winMul();return o>=WIN[k][0]*m&&o<=WIN[k][1]*m}
function foePress(x){if(!atk||atk.used)return
 press={k:'esq',t:performance.now(),x,last:x,n:atk};press.tm=setTimeout(foeSettle,180)}
function foeSettle(){if(!press||press.k!=='esq')return
 if(press.x-press.last>8&&!press.ext){press.ext=1;press.tm=setTimeout(foeSettle,120);return}
 foeRelease()}
function foeSlide(x){press.last=x;if(press.x-x<22)return
 const p=press;dropPress();react('dodge',p)}
function foeRelease(){const p=press;dropPress();react('def',p)}
// judged on the instant the finger lands, so a slow slide gets the same window as a fast one
function react(k,p){
 if(!atk||atk.used||p.n!==atk)return;atk.used=1
 const y=GY-62
 if(atk.feint){burnt=1;float(slimX(),y,'Feinte !','#ff9ab0',1);tone(160,.15,'square',.05);return}
 if(inWin(k,p.t)){atk.ok=k;view.robotAct=k==='dodge'?6:7;view.slimAtk=performance.now();buzz(k==='dodge'?[15,20,15]:20)
  float(slimX(),y,k==='dodge'?'Esquivé !':'Défense','#5ff3ff',1);tone(k==='dodge'?1050:520,.16,'triangle',.1);if(k==='dodge')tone(1400,.16,'triangle',.08,.07)}
 else{float(slimX(),y,p.t<atk.beat?'Trop tôt':'Trop tard','#ff9ab0',1);tone(160,.15,'square',.05)}
 paintAtk(performance.now())}
async function strike(ms){
 const d=Math.abs(ms),t0=performance.now(),a=atk={t0,d,beat:t0+d,feint:ms<0,used:0,ok:null}
 if(!a.feint&&burnt){a.used=1;burnt=0}
 tone(300,.09,'square',.045);buzz(12);tone(400,.09,'square',.045,d*.5/1000)
 if(!a.feint)tone(880,.1,'square',.055,Math.max(0,d-200*winMul())/1000)
 if(a.feint){tween(view,{dx:-10},d*.5,E.out).then(()=>tween(view,{dx:0},d*.4,E.out));await wait(d);if(press?.n===a)dropPress();atk=null;return null}
 setTimeout(()=>{if(foe){view.foeAtk=performance.now();tween(view,{dx:-26},140,E.in)}},Math.max(0,d-120))
 await wait(d+150*winMul())
 for(let i=0;i<10&&press?.n===a;i++)await wait(35)  // a gesture started in time is always judged
 atk=null;return a.ok
}
function paintAtk(now){const r=fire.querySelector('.ring');if(!atk){fire.className=fire.className.replace(/ ?(foe|open|sweet|ok|ko)\\b/g,'');if(foeTurn)fire.classList.add('foe');return}
 const p=(now-atk.t0)/atk.d,rem=atk.feint&&p>.5?.5+(p-.5)*.8:Math.max(0,1-p),c=fire.classList
 r.style.inset=-3-rem*30+'px';r.style.opacity=atk.feint&&p>.5?Math.max(0,1-(p-.5)*2):1
 c.add('foe');c.toggle('open',!atk.used&&!atk.feint&&inWin('def',now));c.toggle('sweet',!atk.used&&!atk.feint&&inWin('dodge',now));c.toggle('ok',!!atk.ok);c.toggle('ko',!!atk.used&&!atk.ok)}
const coachGone=async()=>{while($('coach').classList.contains('show'))await wait(80)}
async function foeAttack(){
 wantShot=null;dropPress();foeTurn=true;burnt=0;hud();paintAtk(0)
 if(!(G.learn??={}).dodge){G.learn.dodge=1;save();coach('<b>L’ennemi attaque !</b><p>Quand le cadre <b>touche le bouton</b> :</p><p><b>◀ glisse à gauche</b> : esquive, 0 dégât et +1 cran<br><b>appuie</b> : défense, dégâts ÷ 2 (plus facile)</p>Un seul essai par coup.');await coachGone();await wait(350)}
 try{await foeCombo()}finally{atk=null;dropPress();foeTurn=false;paintAtk(0);hud()}
}
async function foeCombo(){
""")

# damage: one target for the whole combo, each strike judged on its own
cut(" await wait(150);view.foeAtk=performance.now()\n"," const fy=GY-foe.pic.height*foe.s-(foe.fly?14:0)\n if(foe.ab==='drain')",""" await wait(150)
 const alive=S.allies.filter(a=>a.hp>0),r0=Math.random(),tgt=alive.length&&r0<.3?alive[rnd(alive.length)]:null,wt=!tgt&&wolfUp()&&r0>=.3&&r0<.6
 const seq=rhythm(foe),hits=seq.filter(d=>d>0).length;let taken=0
 for(const ms of seq){
  const ok=await strike(ms);if(ms<0)continue
  if(ok==='dodge'){addPow(domElem(),PW_NOTCH/(S.aff===domElem()?1.5:1));float(slimX()+4,GY-76,'+1 cran','#5ff3ff')}
  else{
   const dmg=Math.max(1,Math.round(foe.atk*SHARE[hits]*(ok?.5:1)));taken+=dmg
   view.shake=performance.now()+280;tone(90,.3,'square',.08);buzz(60)
   if(wt){S.gh=Math.max(0,S.gh-dmg);view.wolfHurt=performance.now();float(garouX(),GY-70,'−'+dmg,'#ff6f8a',1);burst(...arenaPt(garouX(),GY-40),'#ff5b7b',8)}
   else if(tgt){tgt.hp=Math.max(0,tgt.hp-dmg);tgt.hit=performance.now();const[ax,ay]=allyPos(tgt);float(ax,ay-6,'−'+dmg,'#ff6f8a',1);burst(...arenaPt(ax,ay+8),'#ff5b7b',8)}
   else{S.hp=Math.max(0,S.hp-dmg);if(!ok)view.slimHurt=performance.now();float(slimX(),GY-48,'−'+dmg,'#ff6f8a',1);burst(...slimCenter(),'#ff5b7b',10)}}
  hud();await tween(view,{dx:0},200,E.out)
  if(wt?S.gh<=0:tgt?tgt.hp<=0:S.hp<=0)break}
 foeTurn=false;atk=null;paintAtk(0);hud()
 if(tgt&&tgt.hp<=0)await allyDown(tgt)
 if(wt&&S.gh<=0)await wolfDown()
 if(!taken){await wait(120);return}
""")
rep("Math.ceil(foe.atk/2)","Math.ceil(taken/2)")
rep("function loop(now){stepTweens(now);","function loop(now){stepTweens(now);if(atk)paintAtk(performance.now());")

rep("</style>","""#fire.foe{background:linear-gradient(#e6a25e,#d88a40);border-color:#ffd9b0;color:#2d1608}#fire.foe .ring{display:block;position:absolute;inset:-33px;border:4px solid #ffd9b0;border-radius:6px}
#fire.foe.open{background:linear-gradient(#5fe9f7,#08ceea);border-color:#fff;color:#062a30}#fire.foe.sweet{background:#d8fdff;box-shadow:0 0 18px #5ff3ff}#fire.foe.sweet .ring{border-color:#fff}
#fire.foe.ok{background:#7dffc6;color:#062a30}#fire.foe.ok .ring,#fire.foe.ko .ring{opacity:.25!important}#fire.foe.ko{background:#6b4a52;border-color:#a35b6b;color:#ffd6dd}
</style>""")

# ---------- help panel: rules + wider windows
rep("l’attaque et les PV.</p>","l’attaque et les PV.</p><p><b>Attaque ennemie</b> · quand le cadre touche le bouton, <b>glisse à gauche</b> pour esquiver (0 dégât, +1 cran) ou <b>appuie</b> pour te défendre (dégâts ÷ 2). Un essai par coup.</p>")
rep("[['Fermer'],['Nouvelle partie']],null,true,'parch')\n","[['Fermer'],['Nouvelle partie'],['Temps d’esquive : '+(G.slow?'long':'normal')]],null,true,'parch')\n if(c===2){G.slow=G.slow?0:1;save();return $('help').onclick()}\n")
open('template.html','w').write(t);print('ok25')
