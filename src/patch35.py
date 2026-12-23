# Enemy turn: free dodge and held guard (BIBLE-SF.md § 0.6 duodecies). Replaces the single try judged when the finger lands.
t=open('template.html').read()
def rep(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:120]);t=t.replace(a,b)
def cut(a,z,b):
    global t
    assert t.count(a)==1,(t.count(a),a[:120]);i=t.index(a);j=t.index(z,i);t=t[:i]+b+t[j:]

# ---- rules
cut("const WIN={dodge:","async function strike(ms){","""// D: untouchable time, TOL: a dodge may start this late after the hit, REC: recovery, PERF: perfect dodge, PX: length of a slide
const DK={D:450,TOL:80,REC:120,PERF:200,PX:14}
// dk: dodge in progress, dkq: gesture kept for the end of the recovery, dkl: dodges of this turn, guard: Pod blocks until the next hit
let atk=null,dk=null,dkq=null,dkl=[],guard=false
let ripT=0 // Infinity while Pod counter-attacks, then the end of it: gestures wait
const dkDur=()=>DK.D*(G.slow?1.5:1)*(has('noir')?1.25:1),dkEnd=()=>Math.max(ripT,dk?dk.t+dk.D+DK.REC:0)
const canReact=()=>foeTurn&&!$('modal').open&&!$('coach').classList.contains('show')
function dkGo(dir,t,fresh,tap){
 dk={t,D:dkDur(),end:0,dir,fresh,tap};dk.end=t+dk.D;dkl.push(dk);guard=false;view.gd=0;view.dodgeDir=dir
 tone(620,.07,'triangle',.05);tone(900,.07,'triangle',.04,.04);buzz(10)}
// starts the kept gesture at the exact end of the recovery, even when the picture is late
function dkStep(now){if(dkq&&foeTurn&&now>=dkEnd()){const q=dkq;dkq=null;dkGo(q.dir,Math.max(q.t,dkEnd()),false,q.tap)}}
// t: time of the gesture. id: finger. tap: this finger touched the button and has not slid yet
function dodge(dir,t=performance.now(),id=null,tap=false){
 if(!canReact())return;dkStep(t)
 // a finger that touched the button first, then slides: the slide is the real gesture
 if(!tap&&id!==null&&dk&&dk.tap===id&&t<dkEnd()){
  if(ripT>=t){dk.tap=null;view.dodgeDir=dir;return} // its touch has already dodged and counter-attacked: one gesture, one dodge
  dk.end=Math.min(dk.end,t);return dkGo(dir,t,true,null)}
 if(t<dkEnd())dkq={dir,t,tap:tap?id:null};else dkGo(dir,t,true,tap?id:null)}
function block(){if(!canReact())return;dkq=null;if(guard)return;guard=true;view.gd=performance.now();tone(520,.1,'triangle',.07);buzz(15)}
// a kept gesture (fresh = false) protects but does not counter-attack: hammering is safe, aiming pays
function dodgedAt(beat){let r=null;for(const k of dkl){
 if(k.t<=beat&&beat<k.end){if(k.fresh&&beat-k.t<=DK.PERF)return'perfect';r='dodge'}
 else if(k.t>beat&&k.t<=beat+DK.TOL)r='dodge'}
 return r}
function dkReset(){dkq=null;ripT=0;guard=false;view.gd=0}
// fingers: followed from the moment they land, so one that was already there can slide at any time
const fing=new Map(),evTime=e=>{const n=performance.now(),t=e.timeStamp;return t<=n&&t>n-60?t:n}
function fingMove(id,x,y,t){const f=fing.get(id);if(!f)return
 if(!foeTurn){f.x=x;f.y=y;f.v=null;return}
 const dx=x-f.x,dy=y-f.y
 // after a slide, only the way back counts as a new one
 if(f.v){const p=dx*f.v[0]+dy*f.v[1];if(p>0){f.x=x;f.y=y;return}if(p>-f.px)return}
 const l=Math.hypot(dx,dy);if(l<f.px)return
 f.v=[dx/l,dy/l];f.x=x;f.y=y;dodge(Math.abs(dx)>1?Math.sign(dx):-(view.dodgeDir||1),t,id)}
addEventListener('pointerdown',e=>{if(e.clientY>=innerHeight/2)fing.set(e.pointerId,{x:e.clientX,y:e.clientY,v:null,px:e.target===$('block')?2*DK.PX:DK.PX})},true)
addEventListener('pointermove',e=>{if(!fing.has(e.pointerId))return;const l=e.getCoalescedEvents?.()||[];for(const q of l.length?l:[e])fingMove(e.pointerId,q.clientX,q.clientY,evTime(q))},true)
// a slow picture may bring a quick slide as "down, up" only: the last position counts too
addEventListener('pointerup',e=>{fingMove(e.pointerId,e.clientX,e.clientY,evTime(e));fing.delete(e.pointerId)},true)
addEventListener('pointercancel',e=>fing.delete(e.pointerId),true)
// the browser must not take a slide for itself (scroll, back, double-tap zoom) during the enemy turn
for(const n of['touchstart','touchmove'])addEventListener(n,e=>{if(e.cancelable&&canReact())e.preventDefault()},{capture:true,passive:false})
""")
cut("async function strike(ms){","const coachGone=","""async function strike(ms){
 const d=Math.abs(ms),t0=performance.now(),a=atk={t0,d,beat:t0+d,feint:ms<0}
 tone(300,.09,'square',.045);buzz(12);tone(400,.09,'square',.045,d*.5/1000)
 if(a.feint){if(!foe.boss)tween(view,{dx:-10},d*.5,E.out).then(()=>tween(view,{dx:0},d*.4,E.out));await wait(d);atk=null;return null}
 tone(880,.1,'square',.055,Math.max(0,d-DK.PERF)/1000)
 setTimeout(()=>{if(foe){view.foeAtk=performance.now();tween(view,{dx:foe.boss?-8:-26},140,E.in)}},Math.max(0,d-120))
 await wait(d);while(performance.now()<a.beat)await wait(1)
 dkStep(performance.now());let ok=dodgedAt(a.beat)
 // TOL, plus one picture at 30 per second for an event still on its way
 if(!ok){await wait(DK.TOL+35);dkStep(performance.now());ok=dodgedAt(a.beat)}
 if(!ok&&guard){ok='def';view.gdHit=performance.now()}
 guard=false;view.gd=0;atk=null;return ok
}
""")
rep("wantShot=null;dropPress();foeTurn=true;burnt=0;hud()","wantShot=null;dropPress();dk=null;dkl=[];dkReset();foeTurn=true;hud()")
rep("finally{atk=null;dropPress();foeTurn=false;hud()}","finally{atk=null;dropPress();dkReset();foeTurn=false;hud()}")
rep(" foeTurn=false;atk=null;hud()\n if(tgt"," foeTurn=false;atk=null;dkReset();hud()\n if(tgt")
rep("if(ok==='dodge'){if(has('rose')&&S.hp<S.max){S.hp=Math.min(S.max,S.hp+3);float(slimX(),GY-48,'+3 PV','#7dffc6',1)}addPow(domElem(),PW_NOTCH,1);float(slimX()+4,GY-76,'+1 cran','#5ff3ff')}",
"""if(ok==='dodge'||ok==='perfect'){const p=ok==='perfect';if(has('rose')&&S.hp<S.max){S.hp=Math.min(S.max,S.hp+3);float(slimX(),GY-48,'+3 PV','#7dffc6',1)}
   if(p)await riposte();else{float(slimX(),GY-62,'Esquivé !','#5ff3ff',1);tone(1050,.16,'triangle',.1);buzz(20)}}""")
# ---- counter-attack: a free simple shot after a perfect dodge, about 400 ms
cut("  foe.hp=Math.max(S.p?0:Math.ceil(foe.life*.15),foe.hp-dmg)"," hud();await wait(charged?350:120)","  hitFoe(e,dmg,charged)}\n")
rep("async function shoot(charged){","""function hitFoe(e,dmg,charged){const weak=e===foe.weak,top=GY-foe.pic.height*foe.s-(foe.fly?2:0)
  foe.hp=Math.max(S.p?0:Math.ceil(foe.life*.15),foe.hp-dmg);view.hit=performance.now();if(bossIs(1))bossAct('1-degats',300);if(bossIs(2))bossAct(charged?'2-gros-coup':'2-degats',charged?1100:700);tone(150+e*30,.12,'square',.05)
  if(weak){foe.known=1;if(SP.super_effective?.width)floaters.push({x:Math.min(LW-52,foeX()),y:top-18,img:SP.super_effective,t0:performance.now()});else float(foeX(),top-26,'Critique !','#ffe35c',1)}
  else if(foe.ab==='resist'||foe.ab==='shield')float(foeX()-22,top-16,'Blindé…','#b8b0d0')
  float(foeX(),charged?GY-32:top-2,'−'+dmg,weak?'#ffe35c':'#fff','big');burst(...foeCenter(),ELEM[e].fx,charged?22:8)
  spawnFx('hit_'+['fire','ice','thunder','plant'][e],5,foeX(),GY-foe.pic.height*foe.s/2-(foe.fly?2:0),charged?52:34,320)}
async function riposte(){
 const e=domElem(),dmg=shotDmg(1,e);ripT=Infinity;if(!RM.matches)view.slow=performance.now()
 float(slimX(),GY-62,'Contre-attaque !','#ffd970',1);burst(...slimCenter(),'#ffd970',10);[1050,1400,2100].forEach((f,i)=>tone(f,.16+.06*i,'triangle',.09,.07*i));buzz([15,20,15,20,45])
 await wait(120);if(dk)dk.done=1;tween(view,{dx:0},200,E.out);view.robotAct=1;view.slimAtk=performance.now()-230;view.shotCol=ELEM[e].fx
 flyer(arenaPt(slimX()+24,GY-28),foeCenter(),ELEM[e].fx,0,130,7);tone(620,.09,'square',.05)
 await wait(130);hitFoe(e,dmg,false);hud();await wait(150);ripT=performance.now()}
// short slow motion of the scene, then it catches up: 120 ms at 30 %, 140 ms at 160 %
function slowNow(now){const d=now-(view.slow||-1e5);return d<=0||d>=260?now:view.slow+(d<120?.3*d:36+(d-120)*1.6)}
async function shoot(charged){""")
rep("{drawArena(now);drawBoard(now)}","{drawArena(slowNow(now));drawBoard(now)}")
rep("hud();await tween(view,{dx:0},200,E.out)\n","hud();if(ok!=='perfect')await tween(view,{dx:0},200,E.out)\n")
rep("if(wt?S.gh<=0:tgt?tgt.hp<=0:S.hp<=0)break}","if(foe.hp<=0||(wt?S.gh<=0:tgt?tgt.hp<=0:S.hp<=0))break}")
rep(" if(!taken){await wait(120);return}"," if(foe.hp<=0)return\n if(!taken){await wait(120);return}")
rep("{await foeAttack();foe.count=foe.every;hud()}}","{await foeAttack();foe.count=foe.every;hud()\n   if(!S.p&&foe.hp<=Math.ceil(foe.life*.15))return tutoChoice()\n   if(foe.hp<=0)return knockout()}}")
rep("view.shake=performance.now()+280;tone(90,.3,'square',.08);buzz(60)","view.shake=performance.now()+280;tone(90,.3,'square',.08);buzz(60);if(ok)float(slimX(),GY-64,'Bloqué','#5ff3ff',1)")

# ---- input
cut(" if(foeTurn)return foePress(x)\n"," if(foe.hp<=0)return","")
rep(" if(press.k==='esq')return foeSlide(x)\n","");rep(" if(press.k==='esq')return foeRelease()\n","")
rep("fire.addEventListener('pointerdown',e=>{if(!e.isPrimary)return;e.preventDefault();try{fire.setPointerCapture(e.pointerId)}catch(_){}pressDown(e.clientX)})",
"fire.addEventListener('pointerdown',e=>{if(!e.isPrimary&&!foeTurn)return;e.preventDefault();try{fire.setPointerCapture(e.pointerId)}catch(_){}if(foeTurn)dodge(-(view.dodgeDir||1),evTime(e),e.pointerId,true);else pressDown(e.clientX)})")
rep("$('block').addEventListener('pointerdown',e=>{if(!e.isPrimary)return;","$('block').addEventListener('pointerdown',e=>{")
rep("pressDown(0);pressMove(e.key==='ArrowLeft'?-99:99,0)}","dodge(e.key==='ArrowLeft'?-1:1)}")
rep("if(foeTurn){if(!e.repeat)block()}else pressDown(0)","if(foeTurn)block();else pressDown(0)")
rep("#ov #fire,#ov #block{touch-action:none}","#ov button{touch-action:none}")
rep("'Esquive : glisser, défense : appuyer'","'Esquive : toucher ou glisser'")

# ---- picture: the dash lasts as long as the protection, the shield stays up as long as the guard
rep("function robotFrame(now){\n","""function robotFrame(now){
 if(dk&&!dk.done&&dk.t>=view.slimHurt&&dk.t>=(view.slimAtk||0)){const u=Math.max(0,now-dk.t),r=dk.dir>0?8:6;if(u<dk.D)return[4+Math.floor(9*u/dk.D),r];if(u<dk.D+DK.REC)return[13+Math.floor(8*(u-dk.D)/DK.REC),r]}
 if(view.gd&&ripT!==Infinity){const u=Math.max(0,now-view.gd);return[u<150?9+Math.floor(u/30):14+Math.floor((u-150)/110)%4,7]}
 {const u=now-(view.gdHit||-1e4);if(u>=0&&u<430&&view.gdHit>(view.slimAtk||0))return[u<160?18+Math.floor(u/40)%2:26+Math.floor((u-160)/30),7]}
""")
rep("const ox=Math.round(X-32+Math.sin(hop*Math.PI)*6),","const du=dk?(now-dk.t)/dk.D:1,ox=Math.round(X-32+Math.sin(hop*Math.PI)*6+(du>0&&du<1?dk.dir*8*Math.sin(du*Math.PI):0)),")
cut(" if(foeTurn){const used=atk&&atk.used"," else{const pr=press?.k",""" if(foeTurn){dkStep(performance.now());strip(BT('esquive-gestes-planche-4'),Math.floor(now/90)%4,4,lx(54,160),314)
  if(atk){const p=(now-atk.t0)/atk.d;let i=Math.max(0,Math.min(4,Math.floor(p*5)));if(atk.feint&&p>.5)i=Math.max(0,4-Math.floor(p*5));if(!atk.feint&&now>=atk.beat-DK.PERF)i=5
   strip(BT('alerte-planche-6'),i,6,lx(66,134),303)}}
""")
rep(",held=now-(view.blk||-1e4)<220","")
rep("foeTurn?held?'bloquer-appui':atk?.used&&!held?'bloquer-grise':'bloquer':'bloquer-grise'","foeTurn?guard?'bloquer-appui':'bloquer':'bloquer-grise'")

# ---- charged shot: two notches at least (BIBLE-SF.md § 0.6 terdecies)
rep("if(notches()){fire.classList.add('hold');press.tm=setTimeout(()=>{dropPress();buzz(20);askShot(true)},HOLD)}",
"if(canCharge()){press.ch=1;fire.classList.add('hold');press.tm=setTimeout(()=>{dropPress();buzz(20);askShot(true)},HOLD)}\n else if(notches())press.tm=setTimeout(()=>{float(slimX(),GY-66,CH_MIN+' crans pour charger','#fff4de',1);tone(180,.1,'square',.04)},TAP)")
rep("function pressDown(x){","const CH_MIN=2,canCharge=()=>notches()>=CH_MIN\nfunction pressDown(x){")
rep("press?.k==='tir'?(now-press.t)/HOLD:0","press?.ch?(now-press.t)/HOLD:0")
rep("async function shoot(charged){\n const w=pwOf(),c=notches();if(!c)","async function shoot(charged){\n const w=pwOf(),c=notches();if(c<(charged?CH_MIN:1))")
rep("'Tir chargé : <b>toute la jauge</b>, bien plus fort'","'À partir de 2 crans : <b>toute la jauge</b>, bien plus fort'")
rep("Appui <b>maintenu</b> : toute la jauge, bien plus fort.","Appui <b>maintenu</b>, à partir de 2 crans : toute la jauge, bien plus fort.")

# ---- words
# new key: the rules changed, so old saves see it once more
rep("if(!(G.learn??={}).dodge){G.learn.dodge=1;save();","if(!(G.learn??={}).dodge2){G.learn.dodge2=1;save();")
rep("coach({h:'ATTAQUE',p:'Agis quand le cadre <b>touche le bouton</b>.',anim:[[6,'ESQUIVE','Glisse, gauche ou droite : <b>0 dégât</b>',1],[7,'BLOQUER','Un appui : <b>dégâts divisés par 2</b>']],end:'Un seul essai par coup.'})",
"coach({h:'ATTAQUE',anim:[[6,'ESQUIVE','Glisse ou touche, autant que tu veux. <b>0 dégât.</b>',1],[7,'BLOQUER','Un appui te protège jusqu’au coup. <b>Dégâts divisés par 2.</b>']],end:'Esquive au dernier moment : <b>contre-attaque !</b>'})")
rep("quand le cadre touche le bouton, <b>glisse à gauche ou à droite</b> pour esquiver (0 dégât, +1 cran) ou touche <b>Bloquer</b> (dégâts ÷ 2). Un essai par coup.",
"<b>glisse</b> en bas de l’écran ou touche <b>Esquive</b>, autant que tu veux (0 dégât). Esquive juste quand le cadre touche le bouton : Pod <b>contre-attaque</b> gratuitement. <b>Bloquer</b> : un appui te protège jusqu’au coup (dégâts ÷ 2).")
rep("['Le bon moment pour esquiver','dure 25 % plus longtemps.']","['Chaque esquive te protège','25 % plus longtemps.']")
# ---- "Vaisseau" becomes "Pod" on screen
rep("UI('onglet-vaisseau')","UI('onglet-pod')",t.count("UI('onglet-vaisseau')"))
rep("panel('Vaisseau'","panel('Pod'");rep('id="oShip" aria-label="Vaisseau"','id="oShip" aria-label="Pod"');rep("l:'Vaisseau'","l:'Pod'")
assert 'aisseau' not in t
for w in['burnt','winMul','inWin','foePress','foeSlide','foeRelease','.used','Trop t','view.blk','react(']:assert w not in t,w
open('template.html','w').write(t)
