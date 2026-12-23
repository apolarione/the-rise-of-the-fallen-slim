# Patch 30: skins replace the cores (BIBLE-SF.md § 0.5), player level, Skin
# screen from the mockups, migration of older saves.
t=open('template.html').read()
def rep(a,b,n=1):
  global t;assert t.count(a)==n,(t.count(a),a[:110]);t=t.replace(a,b)
def cut(a,z,b):
  global t;assert t.count(a)==1,(t.count(a),a[:110]);i=t.index(a);j=t.index(z,i+len(a));t=t[:i]+b+t[j:]

# ---------- data (order = numbers drawn in the list images)
rep("function save(){G.run=","""const SKINS=[
 {k:'orange',lv:1,d:['Tous les orbes chargent','la Puissance 12,5 % plus vite.']},
 {k:'bleu',lv:10,el:1,d:['Les orbes Cryo chargent','la Puissance 50 % plus vite.']},
 {k:'vert',lv:5,el:3,d:['Les orbes Bio chargent','la Puissance 50 % plus vite.']},
 {k:'noir',lv:20,d:['Le bon moment pour esquiver','dure 25 % plus longtemps.']},
 {k:'rose',lv:16,d:['Une esquive réussie','répare 3 PV.']},
 {k:'rouge',lv:3,el:0,d:['Les orbes Plasma chargent','la Puissance 50 % plus vite.']},
 {k:'jaune',lv:7,el:2,d:['Les orbes Ion chargent','la Puissance 50 % plus vite.']},
 {k:'violet',lv:13,d:['Pirater réussit plus souvent :','+10 points de chance.']},
 {k:'or',lv:25,d:['Un tir chargé à 7 crans','rend 1 cran.']}]
const skinBy=k=>SKINS.find(s=>s.k===k)||SKINS[0],skinName=s=>s.k[0].toUpperCase()+s.k.slice(1)
// skin worn now: fixed for the whole run, else the chosen one
const curSkin=()=>S&&S.p!=null&&S.camp!==2&&S.skin?S.skin:G.skin
const has=k=>curSkin()===k,skinOpen=s=>G.lvl>=s.lv||(G.own||[]).includes(s.k)
// levels: 30 XP for the first, then 10 more each time (level 10 = 630 XP)
const xpNeed=l=>20+10*l
function syncLvl(){let l=1,x=G.xp||0;while(l<99&&x>=xpNeed(l)){x-=xpNeed(l);l++}G.lvl=l;G.lvlX=x;G.lvlN=Math.min(5,Math.floor(5*x/xpNeed(l)))}
function gainXp(){const n=(foe.guard?25:10)*Math.max(1,S.p),l=G.lvl;G.xp=(G.xp||0)+n;syncLvl();float(slimX(),GY-62,'+'+n+' XP','#86ffff',1);if(G.lvl>l)setTimeout(()=>{float(slimX(),GY-72,'Niveau '+G.lvl+' !','#ffe35c',1);[660,880,1320].forEach((f,i)=>tone(f,.16,'triangle',.1,i*.09))},500)}
async function skinNews(){const from=G.seen||1;if(G.lvl<=from)return;G.seen=G.lvl;save()
 for(const s of SKINS.filter(s=>s.lv>from&&s.lv<=G.lvl&&!(G.own||[]).includes(s.k)))await panel('Skin '+skinName(s)+' débloqué','<b>Niveau '+s.lv+'</b><p>'+s.d.join(' ')+'</p>Choisis-le au départ de la prochaine ascension, dans <b>Apparence</b>.',[['Continuer']],slimPreview(s.k))}
// saves from before the skins: the equipped core gives the skin, every owned core stays usable
if(!G.skin){const C=['rouge','bleu','jaune','vert']
 if(G.started||G.tuto){G.own=[...new Set((inv.crystals||[]).map(e=>C[e]).filter(Boolean))];G.skin=C[inv.equip]||'bleu';if(!G.own.includes(G.skin))G.own.push(G.skin)
  if(G.xp==null){G.xp=0;for(let p=1;p<=(G.best||0);p++)G.xp+=45*p}
  if(G.run&&!G.run.skin)G.run.skin=C[G.run.aff]||G.skin;syncLvl();G.seen=G.lvl}
 else{G.skin='orange';G.own=[];G.xp=0}}
if(!SKINS.some(s=>s.k===G.skin))G.skin='orange'
syncLvl()
function save(){G.run=""")
i=t.index("function saveInv(){");j=t.index("function slimPreview(e){",i);t=t[:i]+t[j:]
rep("function robotSheet(e){const s=SP['robot_'+ROBOT_COL[e??1]];return s&&s.width?s:null}","function robotSheet(k){const s=SP['robot_'+(k||curSkin())];return s&&s.width?s:null}")
t=t.replace("robotSheet(S.aff??1)","robotSheet()").replace("robotSheet(S?.aff??1)","robotSheet()").replace("slimPreview(S.aff)","slimPreview(curSkin())")
rep("UI('entete-'+ROBOT_COL[S.aff??1])","UI('entete-'+curSkin())")
rep("const ROBOT_COL=['rouge','bleu','jaune','vert']\n","")

# ---------- effects
rep("function addPow(e,n,raw){const w=pwOf(),g=n*(!raw&&S.aff===e?1.5:1);","function addPow(e,n,raw){const w=pwOf(),k=skinBy(curSkin()),g=n*(raw?1:k.k==='orange'?1.125:k.el===e?1.5:1);")
rep("*(foe.ab==='fade'?.75:1)))}","*(foe.ab==='fade'?.75:1)+(has('violet')?.1:0)))}")
rep("const o=t-atk.beat,m=winMul();","const o=t-atk.beat,m=winMul()*(k==='dodge'&&has('noir')?1.25:1);")
rep("if(ok==='dodge'){addPow(domElem(),PW_NOTCH,1);","if(ok==='dodge'){if(has('rose')&&S.hp<S.max){S.hp=Math.min(S.max,S.hp+3);float(slimX(),GY-48,'+3 PV','#7dffc6',1)}addPow(domElem(),PW_NOTCH,1);")
rep("if(charged){w.pts=0;w.by=[0,0,0,0]}","if(charged){w.pts=0;w.by=[0,0,0,0];if(c>=PW_N&&has('or')){w.pts=w.by[e]=PW_NOTCH;float(slimX()+4,GY-76,'+1 cran','#ffe35c')}}")
rep("' PV · orbes '+ELEM[S.aff].name.toLowerCase()+' : charge +50 %</p>'","' PV · skin '+curSkin()+'</p><p>'+skinBy(curSkin()).d.join(' ')+'</p>'")
rep("function newRun(aff){\n S={aff,","function newRun(){\n S={aff:skinBy(G.skin).el??1,skin:G.skin,")
rep("S={aff:inv.equip,p:1,","S={aff:1,skin:G.skin,p:1,")

# ---------- XP on every win, cores gone
rep(" S.dex.push(foe.name)\n"," S.dex.push(foe.name);gainXp()\n")
rep("async function knockout(){\n","async function knockout(){\n gainXp()\n")
rep("async function nextRoom(items){\n","async function nextRoom(items){\n busy=true;await skinNews()\n")
rep(",gem=giveCrystal(foe.power),role=foe.role",",role=foe.role")
cut("+(gem?'<br>'+img(CRY_URL[foe.power]","+(items?'<br>'+items:'')","")
rep("G.best=Math.max(G.best,S.p);let gem=-1\n","G.best=Math.max(G.best,S.p)\n")
cut(" if(S.p%3===0){const miss=","\n save();busy=true;hud();confetti()","")
t=t.replace("G.best=Math.max(G.best,S.p)\n\n save()","G.best=Math.max(G.best,S.p)\n save()")
cut("+(gem>=0?img(CRY_URL[gem]","+(items?items+'<br>'","")

# ---------- preparation / inventory: the skin takes the place of the cores
cut("  body.innerHTML=edit?'Équipe un <b>noyau</b>","  draw();top.append(pv)","""  const k=skinBy(edit?G.skin:curSkin());body.innerHTML='Skin <b>'+skinName(k)+'</b> : '+k.d.join(' ')
  const sk=document.createElement('button');sk.textContent='Apparence';sk.onclick=()=>{m.close();tone(540);if(edit)res('skin');else{res();openSkin()}}
  const lv=document.createElement('span');lv.innerHTML='Niveau <b>'+G.lvl+'</b> · '+G.lvlX+' / '+xpNeed(G.lvl)+' XP';pv.append(slimPreview(k.k),lv)
""")
rep("  draw();top.append(pv)","  top.append(pv)")
rep("if(edit)m.append(h,top,body,g,bag)","if(edit)m.append(h,top,body,sk,bag)")
rep("m.append(h,top,bag,p,body,g)}","m.append(h,top,body,bag,p);if(S.camp!==1)m.append(sk)}")
rep("res(cur);drink()","res();drink()");rep("tone(800,.15,'triangle',.1,.08);res(cur)}","tone(800,.15,'triangle',.1,.08);res()}");rep("else res(cur)};m.showModal()","else res()};m.showModal()")
cut("function prepare(){","\n","async function prepare(){await skinNews();while(await inventory(true)==='skin')await openSkin()}")
rep("[['Escouade'],['Inventaire'],","[['Apparence'],['Escouade'],['Inventaire'],");rep("[()=>$('team').onclick(),()=>$('stars')","[()=>openSkin(),()=>$('team').onclick(),()=>$('stars')")

# ---------- Skin screen (canvas) and its touch areas
rep('<canvas id="fx"></canvas>','<div id="sov"><button id="kUp" aria-label="Skin précédent"></button><button id="kDown" aria-label="Skin suivant"></button><button id="kPrev" aria-label="Skin précédent"></button><button id="kNext" aria-label="Skin suivant"></button><button id="kShip" aria-label="Retour au vaisseau"></button><button id="kGear" aria-label="Réglages"></button></div>\n<canvas id="fx"></canvas>')
t=t.replace("#ov{position:fixed;--k:1px;pointer-events:none}","#ov,#sov{position:fixed;pointer-events:none}").replace("\n#ov button{position:absolute","\n#ov button,#sov button{position:absolute")
rep("body.camp #ui,body.camp #ov{display:none}","body.camp #ui,body.camp #ov,body.skin #ov,body:not(.skin) #sov{display:none}")
rep("['oHack',75,344,62,40]]","['oHack',75,344,62,40]],KRACK=[['kUp',4,222,38,31],['kDown',4,253,38,31],['kPrev',50,204,116,29],['kNext',50,267,116,30],['kShip',0,342,65,42],['kGear',179,342,37,42]]")
rep("put($('ov'),L+OX*AK,T+OY*AK);for(const[n,x,y,w,h]of RACK)","put($('ov'),L+OX*AK,T+OY*AK);put($('sov'),L+OX*AK,T+OY*AK);for(const[n,x,y,w,h]of[...RACK,...KRACK])")
# (the two list entries stay centred: mirrored, they fall on the same place)
rep("ui.height=H0;uiBack=null}","ui.height=H0;uiBack=skinBack=null}");rep("uiBack=null\nconst SY","uiBack=null,skinBack=null\nconst SY")
rep("function backdrop(){","function backdrop(scene=1){");rep(" const d=UI('decor-sas');if(d?.width)"," if(!scene)return c\n const d=UI('decor-sas');if(d?.width)")
rep(" const life=(p,x)=>{"," const life=lifeDig\n");i=t.index(" const life=lifeDig\n")+len(" const life=lifeDig\n");j=t.index("\n",i);body=t[i:j];t=t[:i]+t[j+1:]
i=t.index(" blit(UI('entete-'+curSkin()),4,4)");j=t.index("\n if(f){blit(UI('entete-ennemi')",i);head=t[i:j];t=t[:i]+" headPod()"+t[j:]
rep("function drawHud(now){","function lifeDig(p,x){"+body+"\nfunction headPod(){const c=ux,life=lifeDig\n"+head+"}\n"+"""let SK=null // Skin screen: {i shown, res}
function openSkin(){return new Promise(res=>{if(SK)return res();SK={i:SKINS.findIndex(s=>s.k===G.skin),res,busy,t:-1e5};busy=true;sel=null;dropPress();document.body.classList.add('skin');sizeAll()})}
function closeSkin(){if(!SK||$('modal').open)return;const k=SK;SK=null;busy=k.busy;document.body.classList.remove('skin');tone(540);save();if(S)hud();k.res()}
function moveSkin(d){if(!SK||$('modal').open)return;SK.i=(SK.i+d+SKINS.length)%SKINS.length;SK.d=d;SK.t=performance.now();const s=SKINS[SK.i];if(skinOpen(s)){G.skin=s.k;save();tone(700,.08)}else tone(220,.1,'square',.04)}
function drawSkin(now){
 const c=ux,ink='#2d2623',K=n=>SP['skin/'+n],s=SKINS[SK.i],at=d=>SKINS[(SK.i+d+SKINS.length)%SKINS.length].k,ok=skinOpen(s)
 c.setTransform(1,0,0,1,0,0);c.globalAlpha=1;c.imageSmoothingEnabled=false
 skinBack??=backdrop(0);if(skinBack)c.drawImage(skinBack,0,0);else{c.fillStyle='#a39b92';c.fillRect(0,0,W0,H0)}
 c.save();c.translate(OX,OY);headPod()
 if(ok){const sh=robotSheet(s.k);if(sh){let q=now%ROBOT_T[0],i=0;while(i<ROBOT_D[0].length-1&&q>=ROBOT_D[0][i])q-=ROBOT_D[0][i++];c.drawImage(sh,i*SW,0,SW,SH,46,52,128,128)}}
 else{const r=K('robot-'+s.k+'-bloque');if(r?.width)c.drawImage(r,46,50,128,128);blit(K('cadre'),42,61);blit(K('cadenas'),99,101);txt('Débloqué au niveau '+s.lv,198,182,ink,9,1)}
 blit(K('titre-skin'),18,188);blit(K('fleche-haut'),lx(22,13),244);blit(K('fleche-bas'),lx(22,13),256)
 const u=(now-SK.t)/120,dy=u<1?Math.round(8*(1-u))*SK.d:0
 blit(K('skin-'+at(-1)),54,207+dy);blit(K('skin-'+at(1)),54,267+dy);blit(K('skin-'+s.k+(ok?'-choisi':'-bloque')),43,235+dy)
 s.d.forEach((l,i)=>txt(l,108,307+12*i,ink,9,.5))
 if(ok&&S&&S.camp!==2&&s.k!==curSkin())txt('Équipé au prochain départ.',108,334,'#7a3813',9,.5)
 blit(UI('onglet-vaisseau'),lx(10,54),350);blit(UI('onglet-apparence-actif'),lx(66,78),348);blit(UI('onglet-verrouille'),lx(146,32),350);blit(UI($('kGear').matches(':active')?'reglages-appui':'reglages'),lx(184,17),350)
 c.restore()}
function drawHud(now){""")
rep("if(!cp)drawArena(now);drawBoard(now)}","if(SK)drawSkin(now);else{if(!cp)drawArena(now);drawBoard(now)}}")
rep("const idleUi=()=>!busy&&","const idleUi=()=>(!busy||SK)&&")
rep("$('help').onclick=async()=>{if(busy||","$('help').onclick=async()=>{if(busy&&!SK||")
rep("$('oFoe').onclick=","""$('kUp').onclick=$('kPrev').onclick=()=>moveSkin(-1);$('kDown').onclick=$('kNext').onclick=()=>moveSkin(1);$('kShip').onclick=closeSkin;$('kGear').onclick=()=>$('oGear').onclick()
{let y0=null,sw=0;const on=e=>SK&&!$('modal').open&&(e.target===ui||$('sov').contains(e.target)) // a swipe may start on a list line
addEventListener('pointerdown',e=>{y0=on(e)?e.clientY:null;sw=0});addEventListener('pointerup',e=>{if(SK&&y0!=null&&Math.abs(e.clientY-y0)>24){sw=performance.now();moveSkin(e.clientY<y0?1:-1)}y0=null});addEventListener('pointercancel',()=>y0=null)
$('sov').addEventListener('click',e=>{if(performance.now()-sw<300){e.stopPropagation();e.preventDefault()}},true)}
$('oFoe').onclick=""")
rep("addEventListener('keydown',e=>{if(e.key==='Escape')sel=null\n","addEventListener('keydown',e=>{if(e.key==='Escape')sel=null\n if(SK&&!$('modal').open){if(e.key==='ArrowUp')moveSkin(-1);if(e.key==='ArrowDown')moveSkin(1);if(e.key==='Escape')closeSkin();return}\n")
# the way in stays on screen when the bag is long
rep('dialog .choice,dialog .note,','dialog.frame>.primary{position:sticky;bottom:0;z-index:2}\ndialog .choice,dialog .note,')
open('template.html','w').write(t);print('ok30')
