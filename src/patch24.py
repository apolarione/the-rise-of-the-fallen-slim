# Patch 24: combat V2, part 1 (BIBLE-SF.md § 0). 6x4 board, the cells fill the
# Puissance gauge, TIR button (tap = 1 notch, hold = whole gauge), dominant
# element, Scan. Replaces the automatic Surcharge of patch 22.
import re
t=open('template.html').read()
def rep(a,b,n=1):
  global t;assert t.count(a)==n,(t.count(a),a[:110]);t=t.replace(a,b)
def cut(a,z,b):  # replaces from marker a up to (not including) marker z
  global t;assert t.count(a)==1,(t.count(a),a[:110]);i=t.index(a);j=t.index(z,i+len(a));t=t[:i]+b+t[j:]

# ---------- board: NC columns x NR rows
rep("const N=7\n","const NC=6,NR=4\n")
i=t.index("let BS=300,PAD=6");body=t[i:]
for a,b in [(r'%N\b','%NC'),(r'/N\|0','/NC|0'),(r'\br\*N\+c','r*NC+c'),(r'/N;buildTiles','/NC;buildTiles'),
  (r'\b(c|x)<N\b',r'\1<NC'),(r'\bc2>=N\b','c2>=NC'),(r'\be<N&&grid\[r\]\[e\]','e<NC&&grid[r][e]'),
  (r'\b(r|y)<N\b',r'\1<NR'),(r'\br2>=N\b','r2>=NR'),(r'\be<N&&grid\[e\]\[c\]','e<NR&&grid[e][c]'),
  (r'\bN-1\b','NR-1'),(r'\(N-r\)','(NR-r)'),(r'g\.rect\(P,P,N\*C,N\*C\)','g.rect(P,P,NC*C,NR*C)'),
  (r'\(1-u\),N\*C,C\*','(1-u),NC*C,C*'),(r'C\*\.44\*\(1-u\),N\*C\)','C*.44*(1-u),NR*C)'),
  (r'q\[0\]<N\b','q[0]<NR'),(r'q\[1\]<N\b','q[1]<NC')]:
  body,n=re.subn(a,b,body);assert n,a
t=t[:i]+body
assert not [l for l in t.split('\n') if re.search(r'(?<![\w.])N(?![\w:])',l) and len(l)<4000 and 'grid' in l]
# a very lopsided colour mix could never be reshuffled into a legal board
rep(" do{const ts=all.map(o=>o.t).sort(()=>Math.random()-.5);all.forEach((o,i)=>o.t=ts[i])}while("," let tries=0\n do{const ts=all.map(o=>tries>150?rnd(4):o.t).sort(()=>Math.random()-.5);tries++;all.forEach((o,i)=>o.t=ts[i])}while(")
rep("if(findRuns().length||!findMove())fillFresh()","if(grid.length!==NR||grid[0].length!==NC||findRuns().length||!findMove())fillFresh()")

# ---------- robot: rows 5 scan, 6 esquive, 7 defense
D=open('robot_d.json').read().strip()
cut("const ROBOT_D=","\n","const ROBOT_D="+D)
rep("ROBOT_SPD=[1,1.1,1,1.5,1.8]","ROBOT_SPD=[1,1.5,1,1.5,1.8,2.4,1.5,2.2,1.5]")
rep("col=ELEM[S.aff].fx\n   c.save()","col=view.shotCol||ELEM[S.aff].fx\n   c.save()")

# ---------- markup and CSS
rep('<div class="chg" title="Surcharge"><i id="charge"></i><span>Surcharge</span></div>','')
cut(".chg{position:relative","#hp{display:block","")
rep('<canvas id="board"></canvas>','<canvas id="board"></canvas><div id="ctl"><div class="row"><div id="pw"><span>Puissance</span><div class="crans">'+'<i><b></b></i>'*7+'</div></div><img id="pwe" alt=""><button id="scan">Scan</button></div><button id="fire"><i class="fill"></i><i class="ring"></i><span class="lab">TIR</span><small></small></button></div>')
rep("</style>","""#ctl{position:absolute;left:calc(var(--u)*7);right:calc(var(--u)*7);top:calc(var(--u)*64.6);height:calc(var(--u)*28);display:flex;flex-direction:column;gap:calc(var(--u)*1.6);z-index:1}
#ctl[hidden]{display:none}#ctl .row{display:flex;align-items:flex-end;gap:calc(var(--u)*2);height:calc(var(--u)*9.4);flex:none}
#pw{--pc:#5ff3ff;flex:1;min-width:0}#pw span{display:block;font:700 max(9px,calc(var(--u)*2.5))/1.1 var(--mono);letter-spacing:1px;text-transform:uppercase;color:var(--mute);margin-bottom:2px}
#pw .crans{display:grid;grid-template-columns:repeat(7,1fr);gap:2px;height:calc(var(--u)*5.6)}#pw i{background:#0d1016;border:1px solid #4a5466;overflow:hidden}#pw b{display:block;height:100%;width:0;background:var(--pc);opacity:.45;transition:width .2s}#pw i.on{border-color:var(--pc)}#pw i.on b{opacity:1}
#pwe{height:calc(var(--u)*6);image-rendering:pixelated}#pwe[hidden]{display:none}
#scan{height:calc(var(--u)*9);min-width:calc(var(--u)*17);padding:0 8px;border:1.5px solid var(--neon);border-radius:4px;background:#12313a;color:var(--neon);font:700 max(12px,calc(var(--u)*3.4))/1 var(--mono);text-transform:uppercase;letter-spacing:1px;touch-action:manipulation}#scan:active{transform:translateY(1px)}#scan:disabled{opacity:.4}
#fire{position:relative;flex:1;min-height:0;width:100%;border:2px solid #d8fdff;border-radius:4px;background:linear-gradient(#5fe9f7,#08ceea);color:#062a30;touch-action:none;-webkit-touch-callout:none;user-select:none;-webkit-user-select:none;cursor:pointer;padding:0;outline-offset:3px}
#fire .lab{position:relative;display:block;font:900 calc(var(--u)*6.4)/1 var(--mono);letter-spacing:3px;pointer-events:none}#fire small{position:relative;display:block;margin-top:2px;font:600 max(10px,calc(var(--u)*2.8))/1.1 system-ui,sans-serif;pointer-events:none}
#fire .fill{position:absolute;inset:0;background:#ffffffb0;transform:scaleX(0);transform-origin:0 50%;pointer-events:none}#fire.hold .fill{transform:scaleX(1);transition:transform .48s linear .12s}#fire .ring{display:none;pointer-events:none}
#fire.off{background:#2f3542;border-color:#4a5466;color:#8fa0b8}#fire.wait{filter:saturate(.6) brightness(.85)}
</style>""")

# ---------- gauge filling: replaces the damage of each match
rep("""  if(count[S.aff])S.charge=Math.min(CHARGE_MAX,(S.charge||0)+count[S.aff])
""","")
cut("  for(let t=0;t<4;t++)if(count[t]){const per=","\n","  if(combo===1&&swap)pwOf().last=grid[runs[0].cells[0][0]][runs[0].cells[0][1]].t\n  for(let t=0;t<4;t++)if(count[t])addPow(t,count[t]*(combo===1&&swap?PW_SWAP:PW_FALL));hud()")
rep("const count=[0,0,0,0,0];const mult=.6**(combo-1)","const count=[0,0,0,0,0]")
rep("if(i++%2===0)flyer(p,foeCenter(),ELEM[o.t].fx,i*12)","if(i++%2===0)flyer(p,pwPt(),ELEM[o.t].fx,i*12,320)")
rep("  // damage & effects","  // gauge & effects")

# ---------- shots
cut("let lastRes=0,lastSE=0","async function resolve(swap){","""const PW_NOTCH=8,PW_SWAP=4,PW_FALL=1,WEAK_K=2.5,CHARGE_K=.05,PW_N=7,PW_MAX=PW_NOTCH*PW_N,HOLD=600,TAP=250
const shotBase=()=>3+Math.max(1,S.p)
const pwOf=()=>S.pw??={pts:0,by:[0,0,0,0],last:S.aff??1}
const notches=()=>Math.floor(pwOf().pts/PW_NOTCH+1e-6)
function pwPt(){const b=$('pw').getBoundingClientRect();return[b.left+b.width/2,b.top+b.height*.7]}
// `by` mirrors what is in the gauge: its sum never exceeds the gauge, older cells give way to new ones
function fitPow(){const w=pwOf(),s=w.by.reduce((a,b)=>a+b);if(s>w.pts&&s>0)w.by=w.by.map(v=>v*w.pts/s)}
function addPow(e,n,raw){const w=pwOf(),g=n*(!raw&&S.aff===e?1.5:1);w.by[e]+=g;w.pts=Math.min(PW_MAX,w.pts+g);fitPow()}
function domElem(){const w=pwOf(),m=Math.max(...w.by);return m<=0||w.by[w.last]>=m-1e-6?w.last:w.by.indexOf(m)}
function shotDmg(n,e){const weak=e===foe.weak
 let d=n*shotBase()*(1+CHARGE_K*(n-1))*(weak?WEAK_K:1)*(1+.15*allyBonus(e))*(wolfUp()?1.5:1)
 if(!weak)d*=foe.ab==='resist'?.25:foe.ab==='shield'?.5:1
 return Math.max(1,Math.round(d))}
let wantShot=null
function askShot(charged){if(!foe||S.camp||foe.hp<=0||foeTurn)return
 if(busy){wantShot=charged?2:1;return}return shoot(charged)}
function flushShot(){const w=wantShot;wantShot=null;if(w&&!busy)shoot(w===2)}
async function shoot(charged){
 const w=pwOf(),c=notches();if(!c){tone(120,.12,'square',.04);return}
 busy=true;sel=null;hintMove=null
 const e=domElem(),n=charged?c:1,dmg=shotDmg(n,e),weak=e===foe.weak
 if(charged){w.pts=0;w.by=[0,0,0,0]}else{w.pts-=PW_NOTCH;fitPow()}
 w.last=e;hud()
 view.shotCol=ELEM[e].fx;view.robotAct=charged?4:1;view.slimAtk=view.wolfAtk=performance.now()
 if(charged){rampTone();await wait(Math.round((200+70+70+60+60+80+60*18)/ROBOT_SPD[4]));tone(80,.35,'square',.08);buzz(40);view.shake=performance.now()+260}
 else{await wait(230);flyer(arenaPt(slimX()+24,GY-28),foeCenter(),ELEM[e].fx,0,150,7);tone(620,.09,'square',.05);buzz(15);await wait(150)}
 const top=GY-foe.pic.height*foe.s-(foe.fly?14:0)
 if(!charged&&foe.ab==='blink'&&Math.random()<.2){float(foeX(),top-2,'Esquive','#d6f6ff',1);tone(900,.08,'sine',.05)}
 else{
  foe.hp=Math.max(S.p?0:Math.ceil(foe.life*.15),foe.hp-dmg);view.hit=performance.now();tone(150+e*30,.12,'square',.05)
  if(weak){foe.known=1;if(SP.super_effective?.width)floaters.push({x:Math.min(LW-52,foeX()),y:top-18,img:SP.super_effective,t0:performance.now()});else float(foeX(),top-26,'Critique !','#ffe35c',1)}
  else if(foe.ab==='resist'||foe.ab==='shield')float(foeX()-22,top-16,'Blindé…','#b8b0d0')
  float(foeX(),charged?GY-32:top-2,'−'+dmg,weak?'#ffe35c':'#fff','big');burst(...foeCenter(),ELEM[e].fx,charged?22:8)
  spawnFx('hit_'+['fire','ice','thunder','plant'][e],5,foeX(),GY-foe.pic.height*foe.s/2-(foe.fly?14:0),charged?52:34,320)}
 hud();await wait(charged?350:120)
 if(!S.p&&foe.hp<=Math.ceil(foe.life*.15)){wantShot=null;return tutoChoice()}
 if(foe.hp<=0){wantShot=null;return knockout()}
 save();busy=false;hud();armHint()
 if(S.p&&foe.hp/foe.life<=.4&&G.stars>0&&tip('capture','Il faiblit ! Touche <b>Pirater</b> pour lancer une <b>puce</b>. Plus il est faible, plus ça marche.')){wantShot=null;return}
 flushShot()
}
async function scan(){
 if(busy||!foe||S.camp||foe.known||foe.hp<=0)return
 busy=true;hud();view.robotAct=5;view.slimAtk=view.scan=performance.now();tone(500,.5,'sine',.06);tone(1000,.4,'sine',.05,.35)
 await wait(1000);foe.known=1;busy=false;hud();armHint();tone(1300,.12)
 float(Math.min(foeX(),LW-74),GY-24,'Faiblesse : '+ELEM[foe.weak].name,ELEM[foe.weak].fx,1)
 if(!S.p){coach('Cerbère est <b>blindé</b> : seul le <b>cryo</b> le blesse vraiment.<p>Le tir prend la couleur <b>la plus présente</b> dans la jauge : aligne surtout du cryo.</p>',1);hintMove=findMoveOf(1)||findMove();hintAt=performance.now()}
 flushShot()
}
""")
rep("const CHARGE_MAX=12\n","")
cut("async function overcharge(){","async function trySwap(a,b){","")
cut(" {const rs=findRuns(),L=Math.max("," await resolve([a,b])","")
cut(" if((S.charge||0)>=CHARGE_MAX&&!(G.learn","\n","")
rep(" save();busy=false;hud();armHint()\n\n"," save();busy=false;hud();armHint();flushShot();if(busy)return\n")
rep("async function goCamp(){S.charge=0;","async function goCamp(){S.pw=null;")
rep(" ball=null;Object.assign(view,{sc:.2,a:0,dx:30,dy:0})"," wantShot=null;{const w=pwOf();w.pts=Math.min(w.pts,3*PW_NOTCH);fitPow()}foe.known=dex.includes(foe.name)?1:0\n ball=null;Object.assign(view,{sc:.2,a:0,dx:30,dy:0})")
rep("hintMove=(foe&&findMoveOf(foe.weak))||findMove()","hintMove=(foe&&foe.known&&findMoveOf(foe.weak))||findMove()")

# ---------- balance (bot-tuned): enemies last 4-8 moves, hacked units keep their old HP
rep("m.life*k.life*g*(S.p?1.25:1)","m.life*k.life*g*(S.p?LIFE_K:1)")
rep("Math.round(foe.life*.6)","Math.round(foe.life*.6*1.25/LIFE_K)")
rep("const NC=6,NR=4\n","const NC=6,NR=4,LIFE_K=2.25\n")

# a vanishing bomb cell could end on a tiny negative scale: arc() threw and froze the render loop
rep("if(!o||o.a<=0)continue","if(!o||o.a<=0||o.sc<=0)continue")

# ---------- the button: one element, three gestures (press = {k,t,x})
rep("addEventListener('keydown',e=>{if(e.key==='Escape')sel=null})","""let press=null,foeTurn=false
const fire=$('fire')
function dropPress(){if(press){clearTimeout(press.tm);press=null}fire.classList.remove('hold')}
function pressDown(x){
 dropPress();if($('modal').open||$('coach').classList.contains('show')||!foe||S.camp)return
 if(foeTurn)return foePress(x)
 if(foe.hp<=0)return
 press={k:'tir',t:performance.now(),x}
 if(notches()){fire.classList.add('hold');press.tm=setTimeout(()=>{dropPress();buzz(20);askShot(true)},HOLD)}
}
function pressMove(x,y){if(!press)return
 if(press.k==='esq')return foeSlide(x)
 const b=fire.getBoundingClientRect();if(x<b.left-24||x>b.right+24||y<b.top-24||y>b.bottom+24)dropPress()}
function pressUp(){if(!press)return
 if(press.k==='esq')return foeRelease()
 const dt=performance.now()-press.t;dropPress();if(dt<TAP)askShot(false)}
fire.addEventListener('pointerdown',e=>{if(!e.isPrimary)return;e.preventDefault();try{fire.setPointerCapture(e.pointerId)}catch(_){}pressDown(e.clientX)})
fire.addEventListener('pointermove',e=>{if(e.isPrimary)pressMove(e.clientX,e.clientY)})
fire.addEventListener('pointerup',e=>{if(e.isPrimary)pressUp()})
fire.addEventListener('pointercancel',dropPress)
fire.addEventListener('contextmenu',e=>e.preventDefault())
$('scan').onclick=scan
addEventListener('keydown',e=>{if(e.key==='Escape')sel=null
 if($('modal').open||e.repeat)return
 if(e.key===' '&&(document.activeElement===document.body||document.activeElement===fire)){e.preventDefault();pressDown(0)}
 if(e.key==='ArrowLeft'&&foeTurn){pressDown(0);pressMove(-99,0)}})
addEventListener('keyup',e=>{if(e.key===' ')pressUp()})""")

# ---------- HUD
cut(" {const v=Math.min(1,(S.charge||0)/CHARGE_MAX)","\n"," ctlHud(camp)")
rep("function hud(){\n","""const ABN={resist:'Blindage',drain:'Siphon',fade:'Camouflage',regen:'Spores',shield:'Bouclier',quick:'Rapide',poison:'Corrosion',web:'Filet',blink:'Phase',scramble:'Glitch',greedy:'Vol de puce',heavy:'Colosse',rage:'Surchauffe',curse:'Virus'}
function ctlHud(camp){
 $('ctl').hidden=S.camp===1;const w=pwOf(),n=notches(),e=domElem(),any=w.pts>0
 $('pw').style.setProperty('--pc',any?ELEM[e].fx:'#5ff3ff')
 document.querySelectorAll('#pw i').forEach((c,i)=>{const f=Math.max(0,Math.min(1,w.pts/PW_NOTCH-i));c.classList.toggle('on',f>.999);c.firstChild.style.width=100*f+'%'})
 $('pwe').hidden=!any;if(any)$('pwe').src=ICON_URL[e]
 $('scan').hidden=camp||!!foe.known||foeTurn;$('scan').disabled=busy
 const f=$('fire');f.classList.toggle('off',!n&&!foeTurn);f.classList.toggle('wait',busy&&!foeTurn)
 f.querySelector('.lab').textContent=foeTurn?'ESQUIVE':'TIR'
 f.querySelector('small').textContent=foeTurn?'◀ glisse : esquive · appuie : défense':n?'maintenir : tir chargé ×'+n:'aligne des cellules'
}
const QM='...11111.../..1111111../.111...111./.11.....11./........11./.......11../......11.../.....11..../.....11..../.........../.....11..../.....11....'
function hud(){
""")
rep("""'<span style="color:'+ELEM[S.aff].fx+'">×1,5</span>'""","""'<span style="color:'+ELEM[S.aff].fx+'">+50 %</span>'""") if t.count("""'<span style="color:'+ELEM[S.aff].fx+'">×1,5</span>'""") else rep("""<span style="color:'+ELEM[S.aff].fx+'">×1,5</span>""","""<span style="color:'+ELEM[S.aff].fx+'">+50 %</span>""")
rep("$('ehp').textContent=Math.max(0,foe.hp)+' / '+foe.life+' PV'","$('ehp').textContent=foe.known?Math.max(0,foe.hp)+' / '+foe.life+' PV':'??? PV'")
rep("orb('weak','Faiblesse',[5,204,258,120][foe.weak],RUNES[foe.weak])","foe.known?orb('weak','Faiblesse',[5,204,258,120][foe.weak],RUNES[foe.weak]):orb('weak','Faiblesse',221,QM)")
rep("$('weak').title='Faiblesse · '+ELEM[foe.weak].name","$('weak').title='Faiblesse · '+(foe.known?ELEM[foe.weak].name:'inconnue')")
rep("$('intent').innerHTML=foe.hp>0?'Attaque dans","$('intent').innerHTML=foe.hp>0?(foe.known?'<span style=\"color:#8fa0b8\">−'+foe.atk+' PV · '+ABN[foe.ab]+'</span> ':'')+'Attaque dans")
rep("$('tip').onclick=()=>{if(!foe||S.camp)return;","$('tip').onclick=()=>{if(!foe||S.camp)return;if(!foe.known)return info(foe.name,'<p>Données inconnues.</p><p>Lance un <b>Scan</b> : il révèle sa faiblesse, son attaque et ses PV. C’est gratuit, une fois par ennemi.</p>',foe.pic);")

# ---------- scan sweep and "about to strike" shiver on the monster
rep("  c.restore()}\n if(view.flee&&","""  c.restore()
  const sw=(now-(view.scan||-1e5))/1000;if(sw>0&&sw<1){const yy=GY-Math.abs(Math.sin(sw*Math.PI*1.5))*Math.min(80,h);c.fillStyle='#5ff3ff44';c.fillRect(Y-w/2-6,yy-5,w+12,10);c.fillStyle='#d8fdff';c.fillRect(Y-w/2-6,yy,w+12,1)}}
 if(view.flee&&""")
rep("const x=Y+view.dx+Math.sin(v*18)*v*6,","const x=Y+view.dx+Math.sin(v*18)*v*6+(m.count<=1&&!foeTurn&&m.hp>0?Math.sin(now/28)*.8:0),")

# ---------- texts
rep("Faiblesse : <b>'+ELEM[foe.weak].name+' ×2</b>","Faiblesse : <b>'+ELEM[foe.weak].name+' ×2,5</b>")
rep("dégâts ×3':'détruit'","tirs +50 %':'détruit'")
rep("' PV · '+ELEM[S.aff].name+' ×1,5</p>'","' PV · cellules '+ELEM[S.aff].name.toLowerCase()+' : charge +50 %</p>'")
rep("'renforce '+ELEM[a.power].name.toLowerCase()","'tirs '+ELEM[a.power].name.toLowerCase()+' +15 %'")
rep("'+1 aux cellules '+ELEM[foe.power].name.toLowerCase()","'+15 % aux tirs '+ELEM[foe.power].name.toLowerCase()")
rep("""">+1</b> aux cellules '+e.name.toLowerCase()""","""">+15 %</b> aux tirs '+e.name.toLowerCase()""")
rep("<b>et</b>" if False else "et <b>triple tes dégâts</b>","et <b>renforce tes tirs de 50 %</b>")
rep("<b>ses dégâts sont triplés</b>","<b>ses tirs font +50 % de dégâts</b>")
rep("<b>sans ses dégâts ×3</b>","<b>sans son bonus de +50 %</b>")
rep("renforce son élément de <b>50 %</b> et remplit sa <b>Surcharge</b>.","et les cellules de son élément chargent la <b>Puissance</b> <b>50 %</b> plus vite.")
rep("il colore Pod, et les cellules","il colore Pod et les cellules")
t=t.replace("+ELEM[cur].name+' ×1,5</b>'","+ELEM[cur].name+' : charge +50 %</b>'").replace("+el.name+' ×1,5</i>'","+el.name+' +50 %</i>'")
rep("esquive parfois tes attaques (1 chance sur 5)","esquive parfois tes tirs simples (1 chance sur 5), jamais un tir chargé")
rep("<p><b>Combat</b> · glisse une cellule vers sa voisine pour en aligner 3. Vise la <b>faiblesse</b> de l’ennemi.</p><p><b>Surcharge</b> · les cellules de ton noyau remplissent la jauge. Pleine, Pod déclenche un <b>tir chargé</b> au coup suivant.</p>",
 "<p><b>Combat</b> · aligne 3 cellules ou plus : elles chargent la <b>Puissance</b>.</p><p><b>Tir</b> · appui court : 1 cran. Appui <b>maintenu</b> : toute la jauge, bien plus fort. Le tir prend la couleur la plus présente dans la jauge ; tirer ne coûte pas de coup.</p><p><b>Scan</b> · révèle la <b>faiblesse</b> (dégâts ×2,5), l’attaque et les PV.</p>")
rep("et déclenche un tir de Surcharge quand sa jauge est pleine.","charge sa jauge de Puissance avec les cellules, puis tire au bon moment et esquive les attaques.")
rep("Chaque alignement fait tirer Pod,","Chaque alignement charge le tir de Pod,")
rep("Chaque ennemi a une <b>faiblesse</b>, écrite sous l’arène. Vise-la : dégâts ×2 !","Chaque ennemi a une <b>faiblesse</b>. Touche <b>Scan</b> pour la connaître, puis vise-la : dégâts ×2,5 !")
rep("if(S.tm===2){coach('Cerbère <b>résiste</b> à presque tout…<br>Sa faiblesse : le <b>cryo</b> ! Aligne des cellules cryo.',1);hintMove=findMoveOf(1)||findMove();hintAt=performance.now()}",
 "if(S.tm===1)coach('La <b>Puissance</b> monte !<p><b>TIR</b>, appui court : 1 cran.<br>Appui <b>maintenu</b> : toute la jauge, bien plus fort.</p>',2);if(S.tm===2&&!foe.known)coach('Touche <b>Scan</b> pour découvrir la <b>faiblesse</b> de Cerbère.',4)")
rep(" if(!S.p)S.tm=0\n"," if(!S.p){S.tm=0;coach('Fais glisser une cellule pour en aligner <b>3</b> :<br>elles chargent la <b>Puissance</b> de Pod.',3)}\n")
open('template.html','w').write(t);print('ok24')
