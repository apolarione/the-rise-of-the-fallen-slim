# Patch 32: animated title logo, deck pictures with sliding doors, Boss 01 in two
# phases on deck 3 (BIBLE-SF.md § 0.6). Pictures: src/scene_assets.py.
t=open('template.html').read()
def rep(a,b,n=1):
  global t;assert t.count(a)==n,(t.count(a),a[:110]);t=t.replace(a,b)
def cut(a,z,b=''):
  global t;assert t.count(a)==1,(t.count(a),a[:110]);i=t.index(a);j=t.index(z,i+len(a));t=t[:i]+b+t[j:]

# ---------- sleep mode fixes
rep("area:[8,205,200,97],back:backTo,b:[{id:'v-quitter-large',r:[12,306,192,32],l:'Quitter',f:backTo}]",
    "area:[8,205,200,97],back:hangUp,b:[{id:'v-quitter-large',r:[12,306,192,32],l:'Quitter',f:hangUp}]")
rep("function openShop(){","// leaving the shop also ends the call: straight back to the sleep menu\nconst hangUp=()=>{if($('modal').open)return;tone(300,.15,'square',.04);do popSC();while(SC?.n==='appel')}\nfunction openShop(){")
rep("()=>'Réveille Pod et monte au pont '+(S.p+1)+'.'","()=>G.incub.length<2&&(G.egg||G.rare)?'Un plan attend d’être imprimé.':'Réveille Pod et monte au pont '+(S.p+1)+'.'")

# ---------- title logo
cut("// the title picture alone","\nconst hasGame=","""// the title picture alone: 14 images in a loop, fixed picture when motion is reduced
const LOGO_MS=[420,160,90,220,320,90,70,70,80,80,70,80,90,260],LOGO_T=LOGO_MS.reduce((a,b)=>a+b)
function drawLogo(now){if(RM.matches)return blit(UI('logo-glitch-fixe'),5,8);let u=now%LOGO_T,i=0;while(u>=LOGO_MS[i])u-=LOGO_MS[i++];strip(UI('logo-glitch-planche-14'),i,14,5,8)}""")

# ---------- decks and doors
rep("function drawArena(now){","""// One long picture per deck. cx = middle of the view; px, in, dark = the team walking through the door.
const DEC=n=>SP['dec/'+n]
const DOOR_X={0:108,1:551,2:90,3:1016},ROOM_X={1:[230,850,400],2:[620,860,300],3:[180,450,740]}
const FLICK=[[124,61,88,36],[310,18,14,105],[401,19,15,106],[564,56,85,40],[769,18,15,101],[915,18,15,107]]
const deck={n:0,cx:108,door:0,px:0,in:0,dark:0,skip:0}
const deckLeft=()=>Math.round(Math.max(0,Math.min(1102-W0,deck.cx-108-OX)))
function setDeck(p,r){const n=p?(p-1)%3+1:0;Object.assign(deck,{n,cx:n?ROOM_X[n][r]:108,door:0,px:0,in:0,dark:0,skip:0})}
function drawDeck(c,now){
 const n=deck.n,im=DEC('pont-'+n),y=OY+38,l=n?deckLeft():0
 if(n){if(!im?.width)return;c.drawImage(im,l,0,W0,111,0,y,W0,111)
  const f=n===3&&!RM.matches&&DEC('pont-3-lumieres');if(f?.width){const k=Math.floor(now/120)%50;let sx=0;for(const[a,b,w,h]of FLICK){if(a+w>l&&a<l+W0)c.drawImage(f,sx,107*k,w,h,a-l,y+b,w,h);sx+=w}}}
 const d=Math.round(deck.door),q=DEC('porte-'+(n||'sas'));if(d>0&&q?.width)c.drawImage(q,(d-1)*73,0,73,63,n?DOOR_X[n]-36-l:OX+72,y+27,73,63)}
// Pod walks to the door of the deck, goes in, the door shuts. A tap shortens it.
async function throughDoor(){
 if(foe?.boss&&view.a>0)await tween(view,{a:0},250,E.lin)
 if(RM.matches)return
 const go=(to,ms,e=E.io,d=0)=>tween(deck,to,deck.skip?1:ms,e,deck.skip?0:d),fast=()=>{deck.skip=1;for(const w of tweens)if(w.o===deck){w.dur=1;w.t0=Math.min(w.t0,performance.now())}}
 addEventListener('pointerdown',fast,true)
 try{
  const a=deckLeft(),old=deck.cx;deck.cx=DOOR_X[deck.n];const b=deck.n?deckLeft():0;deck.cx=old
  const x=deck.n?DOOR_X[deck.n]-b-OX:108,far=deck.n?Math.abs(b-a):0
  // start from the clamped middle, or the picture would wait before moving
  if(deck.n){deck.cx=a+108+OX;if(far>4)await go({cx:b+108+OX},Math.max(350,Math.min(900,far*1.4)))}
  tone(180,.25,'sawtooth',.03);tone(90,.3,'square',.03,.05)
  await Promise.all([go({door:9},340,E.lin),go({px:x-slimX()},420,E.io,60)])
  await go({in:1},300,E.lin)
  tone(120,.2,'square',.04,.12);await Promise.all([go({door:0},240,E.lin),go({dark:1},160,E.lin,140)])
 }finally{removeEventListener('pointerdown',fast,true)}
}
function drawArena(now){""")
rep("c.save();c.beginPath();c.rect(0,OY+38,W0,111);c.clip();c.translate(OX,OY+SY)","c.save();c.beginPath();c.rect(0,OY+38,W0,111);c.clip();drawDeck(c,now);c.translate(OX,OY+SY)")
rep(" if(wolfUp())blit(sha,garouX()-19,GY);blit(sha,X-19,GY);if(foe&&view.a>0){c.globalAlpha=view.a;blit(sha,Y-19,GY);c.globalAlpha=1}",
""" if(foe&&view.a>0&&!foe.boss){c.globalAlpha=view.a;blit(sha,Y-19,GY);c.globalAlpha=1}
 const walk=deck.px!==0||deck.in>0;c.save()
 if(walk){const k=1-.4*deck.in;c.translate(X+Math.round(deck.px),GY-10*deck.in);c.scale(k,k);c.translate(-X,-GY)}
 if(deck.in>=1){c.beginPath();c.rect(0,0,0,0);c.clip()}
 if(wolfUp())blit(sha,garouX()-19,GY);blit(sha,X-19,GY)""")
rep("c.fillStyle='#ffffff';c.fillRect(bx0+x,y-1,1,3)}}}\n","c.fillStyle='#ffffff';c.fillRect(bx0+x,y-1,1,3)}}}\n c.restore()\n")
rep(" shown.forEach((a,i)=>{const[x,y]=allyBox(a,i);pip("," if(!walk)shown.forEach((a,i)=>{const[x,y]=allyBox(a,i);pip(");rep("if(wolfUp())pip(garouX()","if(wolfUp()&&!walk)pip(garouX()")
rep(" for(let i=floaters.length;i--;){const f=floaters[i],u=(now-f.t0)/900;"," if(deck.dark>0){c.globalAlpha=deck.dark;c.fillStyle='#2d2623';c.fillRect(-OX,0,W0,113);c.globalAlpha=1}\n for(let i=floaters.length;i--;){const f=floaters[i],u=(now-f.t0)/900;")
# the next room is saved before the walk: closing the game there never replays a beaten room
rep(" if(!S.p){S.p=1;S.r=0;return enterRoom()}\n if(S.r<2){S.r++;return enterRoom()}"," const next=async()=>{if(S.p&&S.r<2)S.r++;else{S.p++;S.r=0}save();await throughDoor();return enterRoom()}\n if(!S.p||S.r<2)return next()")
rep("return goCamp()}S.p++;S.r=0;return enterRoom()}","return goCamp()}return next()}")
rep(" S.p++;S.r=0;enterRoom()\n}"," return next()\n}")

# ---------- Boss 01
rep("const ROOMS=[","""// Drake-X stays the boss of the higher decks. Boss 01 is not in M: it cannot be hacked nor printed.
// Phase 1: asleep in its tank, no attack, BOSS_MOVES swaps to break it. Phase 2: the life left (BOSS_MIN at least), BOSS_ATK times stronger.
const BOSS={name:'Boss 01',boss:1,s:1,life:153,atk:13,every:2,weak:1,power:0,ab:'none'}
const BOSS_MOVES=12,BOSS_MIN=.4,BOSS_ATK=2.6,BOSS_WEAK=[1,2]
const ROOMS=[""")
rep("isCube=m=>!!(FOE_TEST&&m&&m.name","isCube=m=>!!(FOE_TEST&&m&&!m.boss&&m.name")
rep("const byName=n=>M.find(m=>m.name===n)","const byName=n=>n===BOSS.name?BOSS:M.find(m=>m.name===n)")
rep("return 'Gardien · pont 3'","return 'Gardien · pont 6'")
rep("{const r=foe.hp/foe.life;return Math.max(.03","{if(foe.boss)return 0;const r=foe.hp/foe.life;return Math.max(.03")
rep("const hk=f&&S.p&&","const hk=f&&!f.boss&&S.p&&")
rep("const can=!busy&&G.stars>0&&","const can=!busy&&!foe.boss&&G.stars>0&&")
rep(" if(busy||!foe||G.stars<=0||foe.hp<=0)return\n"," if(foe?.boss&&!busy&&foe.hp>0){tone(220,.12,'square',.04);float(foeX(),GY-50,'Impossible à pirater','#ff9ab0',1);return}\n if(busy||!foe||G.stars<=0||foe.hp<=0)return\n")
rep("+AB[foe.ab]+'</p><p>Piraté : '+(foe.role","+AB[foe.ab]+'</p><p>'+(foe.boss?'Impossible à pirater':'Piraté : '+(foe.role");rep("ELEM[foe.power].name.toLowerCase())+'</p>',foe.pic)}","ELEM[foe.power].name.toLowerCase()))+'</p>',foe.pic)}")
rep(" if(S.p&&foe.hp/foe.life<=.4&&G.stars>0&&tip("," if(S.p&&!foe.boss&&foe.hp/foe.life<=.4&&G.stars>0&&tip(")
rep("function rhythm(f){if(f.name==='Drake-X')return[1000,-800,700,600]","function rhythm(f){if(f.boss||f.name==='Drake-X')return[1000,-800,700,600]")
# sheets: name -> [frame width, images], drawn from the middle of the tank or the body
rep("function drawArena(now){","""const BSH={'1-pose':[75,28],'1-agitation':[75,28],'1-degats':[75,4],'1-mort':[75,17],transition:[130,69],'2-pose':[130,25],'2-attaque':[130,20],'2-degats':[130,12],'2-gros-coup':[130,20],'2-mort':[130,36]}
const B_TR=[...Array(69)].map((_,i)=>(i<8?160:i<52?140:i<65?80:120)/1.7),B_TR_T=B_TR.reduce((a,b)=>a+b)
const bossSheet=k=>DEC(k==='transition'?'boss-transition':'boss-'+k)
function bossPic(){const p=foe.ph===1,k=p?'1-pose':'2-pose',im=bossSheet(k),b=p?[0,39,75,69]:[12,24,104,78],crop=(x,y,w,h)=>{const c=document.createElement('canvas');c.width=w;c.height=h;if(im?.width)c.getContext('2d').drawImage(im,x,y,w,h,0,0,w,h);return c}
 foe.pic=crop(...b);foe.white=silhouette(foe.pic,'#ff8a78');foe.face=crop(...(p?[21,57,28,30]:[14,30,28,30]))}
const bossAct=(k,dur,hold)=>{view.bs={k,dur,hold,t0:performance.now()}}
function bossFrame(now){
 const b=view.bs,u=b?now-b.t0:0
 if(b&&(b.hold||u<b.dur&&!(atk&&foe.ph>1))){const n=BSH[b.k][1];if(b.k!=='transition')return[b.k,Math.min(n-1,Math.max(0,Math.floor(u/b.dur*n)))]
  let i=0,v=u;while(i<n-1&&v>=B_TR[i])v-=B_TR[i++];return[b.k,i]}
 if(foe.ph===1)return[foe.count<=6||now-view.hit<600?'1-agitation':'1-pose',Math.floor(now/(foe.count<=3?70:140))%28]
 // claws up while the frame closes on the button, strike (image 11) on the beat; a feint goes back down
 if(atk){const p=(now-atk.t0)/atk.d;if(atk.feint)return['2-attaque',Math.max(0,Math.round((p<.5?p:1-p)*14))];return['2-attaque',p<1?Math.floor(p*11):Math.min(19,11+Math.floor((now-atk.beat)/60))]}
 const r=11+Math.floor((now-(view.foeAtk+120))/60);if(r>=11&&r<20)return['2-attaque',r]
 return['2-pose',Math.floor(now/240)%25]}
let bossBuf=null
function drawBoss(c,now){
 const[k,i]=bossFrame(now),im=bossSheet(k),w=BSH[k][0];if(!im?.width)return
 const cx=k[0]==='1'?34:k==='transition'?66:65,down=k==='transition'?Math.round(6*Math.max(0,Math.min(1,(i-12)/20))):k[0]==='2'?6:0
 const x=Math.round(foeX()+view.dx-cx),y=Math.round(GY+2-108+down+view.dy),v=foe.ph===1&&k!=='transition'?Math.max(0,1-(now-view.hit)/350):0
 let src=im,sx=i%10*w,sy=Math.floor(i/10)*108
 if(v>0){bossBuf??=document.createElement('canvas');bossBuf.width=w;bossBuf.height=108;const g=bossBuf.getContext('2d');g.drawImage(im,sx,sy,w,108,0,0,w,108);g.globalCompositeOperation='source-atop';g.globalAlpha=v*.7;g.fillStyle='#fff4de';g.fillRect(0,0,w,108);src=bossBuf;sx=sy=0}
 c.save();c.globalAlpha=view.a;const X=x+Math.round(Math.sin(v*18)*v*2+(foe.ph===1&&foe.count<=3&&foe.hp>0&&!view.bs&&!RM.matches?Math.sin(now/35)*.8:0));c.drawImage(src,sx,sy,w,108,X,y,w,108)
 // cracks over the tank, moved with the hit
 const f=foe.hp/foe.life,cr=bossSheet('1-fissures');if(foe.ph===1&&k!=='1-mort'&&k!=='transition'&&f<.66&&cr?.width)c.drawImage(cr,f<.33?75:0,0,75,108,X+(k==='1-degats'?[-1,1,0,0][i]:0),y,75,108)
 c.restore()}
const bossIs=ph=>foe?.boss&&foe.ph===ph
// set the phase of the boss in front of Pod; atk0 = attack before the phase bonus
function bossStage(ph){foe.ph=ph;foe.weak=BOSS_WEAK[ph-1];foe.ab=ph===1?'none':'rage';foe.atk=Math.round(foe.atk0*(ph===1?1:BOSS_ATK));bossPic()}
function bossInit(){const b=S.boss;foe.atk0=foe.atk;foe.count=BOSS_MOVES;foe.known=0;bossStage(b?.ph||1);if(b){foe.hp=b.hp;foe.count=b.count;foe.known=b.known;foe.atk=b.atk}}
// each swap from the 6th before the end: heartbeat, then the tank shakes
function bossStir(){if(foe.count>6)return;const hot=foe.count<=3;tone(70,.18,'square',hot?.08:.05);tone(62,.22,'square',hot?.08:.05,.2);if(hot){view.shake=performance.now()+260;buzz([30,60,30])}}
// awake once the swaps are spent and no shot is left
const bossDue=()=>bossIs(1)&&foe.hp>0&&foe.count<=0&&!notches()
async function bossWake(){await bossPhase2();save();busy=false;hud();armHint()}
// end of phase 1: the glass gives way, the liquid runs out, the creature stays asleep on the floor of the tank
async function bossBreak(){bossAct('1-mort',RM.matches?1:1890,1);tone(1400,.25,'square',.04);tone(80,.5,'sawtooth',.08);tone(140,1.4,'triangle',.05,.3);view.shake=performance.now()+300;buzz([40,30,60]);await wait(RM.matches?300:2300)}
// out of swaps: the tank breaks, the creature comes out. A tap skips to the end.
// the shock wave of the awakening empties the Power gauge
function bossWave(){const full=notches();S.pw={pts:0,by:[0,0,0,0],last:pwOf().last};view.wave=performance.now();view.shake=view.wave+450;tone(52,.7,'sawtooth',.1);tone(420,.35,'square',.04,.05);buzz([90,40,60]);if(full)float(slimX(),GY-66,'Puissance vidée !','#ff9a3c',1)}
function drawWave(c,now){const u=(now-(view.wave??-1e5))/800;if(u<0||u>=1||RM.matches)return
 for(const[d,col]of[[0,'#fff'],[.07,'#86ffff'],[.16,'#09cee9']]){const R=(E.out(u)-d)*230;if(R<8)continue
  c.fillStyle=col;c.globalAlpha=u>.75?.5:1;for(let a=0,n=Math.ceil(R*2.6);a<n;a++){const x=Math.round(foeX()+Math.cos(a/n*6.283)*R),y=Math.round(GY-38+Math.sin(a/n*6.283)*R*.55);if(y>0&&y<111)c.fillRect(x,y,3,2)}}
 c.globalAlpha=1}
async function bossPhase2(){
 busy=true;wantShot=null;sel=null;hud();await wait(500);if(!foe?.boss)return
 if(!RM.matches){
  bossAct('transition',B_TR_T,1);const at=n=>B_TR.slice(0,n).reduce((a,b)=>a+b),cue=[[at(3),()=>tone(500,.1,'square',.04)],[at(8),()=>{tone(80,.5,'sawtooth',.08);tone(1400,.25,'square',.04);view.shake=performance.now()+420;buzz([40,30,60])}],[at(20),()=>tone(140,1.6,'triangle',.07)],[at(54),()=>{tone(60,.4,'square',.09);view.shake=performance.now()+320;buzz(80)}]]
  let stop=0;const f=()=>{stop=1};addEventListener('pointerdown',f,true)
  const t0=performance.now();while(!stop&&performance.now()-t0<B_TR_T){while(cue.length&&performance.now()-t0>=cue[0][0])cue.shift()[1]();await wait(40)}
  removeEventListener('pointerdown',f,true)}
 bossStage(2);foe.hp=Math.max(foe.hp,Math.ceil(foe.life*BOSS_MIN));foe.count=foe.every;foe.known=0;view.scan=-1e5;view.bs=null;view.dx=view.dy=0;bossWave();save();hud();await wait(RM.matches?300:650);banner('Phase 2');tone(110,.5,'sawtooth',.07);await wait(500)}
function drawArena(now){""")
rep(" if(foe&&view.a>0){\n  const m=foe,w="," if(foe?.boss&&view.a>0){drawBoss(c,now);const sw=(now-(view.scan||-1e5))/1000;if(sw>0&&sw<1){const yy=Math.round(GY-Math.abs(Math.sin(sw*Math.PI*1.5))*76);c.fillStyle='#09cee966';c.fillRect(Y-46,yy-3,92,7);c.fillStyle='#86ffff';c.fillRect(Y-46,yy,92,1)}}\n else if(foe&&view.a>0){\n  const m=foe,w=")
rep("if(FOE_TEST&&isCube(f))return k;return FACE[f.name]","if(f.face)return f.face;if(FOE_TEST&&isCube(f))return k;return FACE[f.name]")
rep("foe.hp=Math.max(S.p?0:Math.ceil(foe.life*.15),foe.hp-dmg);view.hit=performance.now()","foe.hp=Math.max(S.p?0:Math.ceil(foe.life*.15),foe.hp-dmg);view.hit=performance.now();if(bossIs(1))bossAct('1-degats',300);if(bossIs(2))bossAct(charged?'2-gros-coup':'2-degats',charged?1100:700)")
rep(" if(foe.hp<=0){wantShot=null;return knockout()}\n save();"," if(foe.hp<=0){wantShot=null;return knockout()}\n if(bossDue())return bossWake()\n save();")
rep("tween(view,{dx:-26},140,E.in)}}","tween(view,{dx:foe.boss?-8:-26},140,E.in)}}")
rep(" if(a.feint){tween(view,{dx:-10},d*.5,E.out).then(()=>tween(view,{dx:0},d*.4,E.out));"," if(a.feint){if(!foe.boss)tween(view,{dx:-10},d*.5,E.out).then(()=>tween(view,{dx:0},d*.4,E.out));")
rep("else{shatter();spawnFx('ko_burst',6,foeX(),GY-30,76,520)}","else if(bossIs(1))await bossBreak();else if(foe.boss){bossAct('2-mort',RM.matches?1:3800,1);tone(70,.6,'sawtooth',.08);tone(55,1.2,'square',.05,1);view.shake=performance.now()+400;buzz([40,30,40,30,90])}else{shatter();spawnFx('ko_burst',6,foeX(),GY-30,76,520)}")
rep(" if(!flee)await tween(view,{a:0,dy:12},300,E.in)"," if(bossIs(2))await wait(RM.matches?600:4000)\n if(!flee&&!bossIs(1))await tween(view,{a:0,dy:foe.boss?0:12},300,E.in)")
rep("m=byName(S.next&&byName(S.next)?S.next:pk[rnd(pk.length)])}","m=guard&&S.p===3?BOSS:byName(S.next&&S.next!==BOSS.name&&byName(S.next)?S.next:pk[rnd(pk.length)])}")
rep("g=guard&&m.name!=='Drake-X'?1.3:1","g=guard&&!m.boss&&m.name!=='Drake-X'?1.3:1")
rep(" scene.animate([{opacity:0},{opacity:1}],{duration:380})"," setDeck(S.p,S.r);view.bs=null\n if(!RM.matches){deck.dark=1;deck.px=-60;tween(deck,{dark:0},260,E.lin);tween(deck,{px:0},420,E.out)}")
rep("Object.assign(view,{sc:.2,a:0,dx:30,dy:0})","Object.assign(view,foe.boss?{sc:1,a:1,dx:0,dy:-110}:{sc:.2,a:0,dx:30,dy:0})")
rep("banner(S.p?(guard?'Gardien du pont '+S.p:","banner(S.p?(guard?'Gardien du pont '+S.p:")
rep(" await tween(view,{sc:1,a:1,dx:0},450,E.back)\n if(!isCube(foe)||guard)float("," if(foe.boss){await tween(view,{dy:0},RM.matches?1:900,E.in);tone(60,.4,'square',.09);view.shake=performance.now()+300;buzz(60);if(bossIs(1))banner('Détruis-le avant son réveil !')}\n else await tween(view,{sc:1,a:1,dx:0},450,E.back)\n if(!foe.boss&&(!isCube(foe)||guard))float(")
rep("life:d.foe.life||m.life,guard:d.foe.guard};","life:d.foe.life||m.life,guard:d.foe.guard};setDeck(S.p,S.r);if(foe.boss)bossInit();")


# ---------- allies are cubes too while FOE_TEST is on (only the look and the name)
rep("isCube=m=>!!(FOE_TEST&&m&&!m.boss&&m.name!=='Cerbère'&&m.name!=='Drake-X')","isCube=m=>!!(FOE_TEST&&m&&!m.boss)")
rep("for(const m of M)if(isCube(m)){m.ab='none';m.fly=1}","for(const m of M)if(isCube(m)){m.fly=1;if(m.name!=='Cerbère'&&m.name!=='Drake-X')m.ab='none'}")
rep("function wolfPortrait(){if(!wolf.naturalWidth)return","function wolfPortrait(){if(FOE_TEST||!wolf.naturalWidth)return")
rep("m.s=SCALE[m.name]||1","m.s=isCube(m)?1:SCALE[m.name]||1")
rep(" const can=im=>frameOf(im,0,1)\n"," if(FOE_TEST&&SP.cube_test?.width){wolfPic.width=wolfPic.height=64;wolfPic.getContext('2d').drawImage(SP.cube_test,0,0,64,64,0,0,64,64)}\n const can=im=>frameOf(im,0,1)\n")
rep("const flee=!S.p&&SP.garou_flee?.width","const flee=!S.p&&!isCube(foe)&&SP.garou_flee?.width")
rep("else if(foe.boss){bossAct('2-mort'","else if(!S.p){tone(220,.25,'sawtooth',.06);tween(view,{dx:80},450,E.in)}else if(foe.boss){bossAct('2-mort'")
rep("typeof o==='string'?'<p>'+cubeTxt(o)+'</p>':crt(o)","typeof o==='string'?'<p>'+cubeTxt(o)+'</p>':cubeTxt(crt(o))")
rep("\">Cerbère '+(S.gh>0?","\">'+cubeTxt('Cerbère')+' '+(S.gh>0?");rep("$('team').title='Équipe · Cerbère + '","$('team').title='Équipe · '+cubeTxt('Cerbère')+' + '")
rep("+foe.name;$('ehp')","+cubeTxt(foe.name);$('ehp')")
# in the scene: Pod's companion is a small cube behind him, each cube carries its role icon
rep("  if(m.sheet){c.save();c.globalAlpha=bl?.35:1;c.translate(garouX()","  if(isCube(m)){const h=44,x=garouX()+4-(h>>1),y=GY-h+Math.round(Math.sin(now/260)*1.5),ht=now-(view.wolfHurt||-1e4);if(ht<200&&m.hitPic?.width)c.drawImage(m.hitPic,x,y,h,h);else if(m.sheet){c.globalAlpha=bl?.35:1;c.drawImage(m.sheet,i*m.fw,row*m.fh,m.fw,m.fh,x,y,h,h);c.globalAlpha=1}}\n  else if(m.sheet){c.save();c.globalAlpha=bl?.35:1;c.translate(garouX()")
rep("h,now,true,bl?.3:1)})","h,now,true,bl?.3:1);const m=byName(a.name),q=im2(a.name);if(isCube(m)){if(now-(a.hit||-1e4)<200&&m.hitPic?.width)c.drawImage(m.hitPic,x-(h>>1),y,h,h);if(!walk&&q?.width&&now-(view.scan||-1e5)>=5500)blit(q,x-(q.width>>1),y-8)}})")
# cubes stand behind Pod: the units in a back row on the left, above the companion
rep("slimX=()=>wolfUp()?90:49","slimX=()=>wolfUp()||FOE_TEST&&S&&S.allies.length?90:49")
rep("pip(x,y-4,a.hp/a.max,wolfUp()?8:12)","pip(x,FOE_TEST?y+20:y-4,a.hp/a.max,wolfUp()&&!FOE_TEST?8:12)")
rep("function allyBox(a,i){","const roleEl=n=>{const r=roleOf(n);return r==='healer'?'soin':r==='bag'?'soute':EL[byName(n).power]},im2=n=>{const e=roleEl(n);return e==='soin'?SP['vei/soin']:e==='soute'?SP['vei/carte-credit-petite']:UI('faiblesse-'+e)}\n// all cubes look alike in the lists: show the role next to the name\nconst roleTag=n=>{if(!isCube(byName(n)))return'';const e=n==='Cerbère'?'ion':roleEl(n),s=SPR[e==='soute'?'vei/carte-credit':'vei/element-'+e];return s?' '+img(s,18):''}\nfunction allyBox(a,i){if(FOE_TEST)return[12+19*i,GY-68,24,24];")
rep("img(picUrl(x.name),22)+' '+x.name","img(picUrl(x.name),22)+' '+x.name+roleTag(x.name)");rep("img(picUrl(a.name),22)+' '+a.name+'","img(picUrl(a.name),22)+' '+a.name+roleTag(a.name)+'")
rep("picUrl(x.n),22)+' '+x.n+' · '","picUrl(x.n),22)+' '+x.n+roleTag(x.n)+' · '")
rep("pip(garouX()-6,GY-58,S.gh/S.gm)","pip(garouX()+(FOE_TEST?4:-6),FOE_TEST?GY-43:GY-58,S.gh/S.gm)")

# ---------- sleep mode: approved pose and light
cut("// Pod asleep in the airlock. Provisional","function purse(){","""// Pod settles on the floor while the light goes down, stays still, then the same backwards.
const DOZE=[120,100,90,90,90,90,90,420],RISE=[560,80,70,70,80,110,120],DOZE_MS=1090
const at=(T,u)=>{let i=0;while(i<T.length-1&&u>=T[i])u-=T[i++];return i}
function sleepScene(now){
 const c=ux,w=view.wakeAt!=null,u=RM.matches?1e9:now-(w?view.wakeAt:view.sleepAt||0),k=Math.max(0,Math.min(4,Math.floor(u/DOZE_MS*4))),l=RM.matches?4:w?Math.max(0,3-k):k
 if(W0>216){c.save();c.globalCompositeOperation='multiply';c.fillStyle=['#fff','#d2dbe4','#9fb2c6','#6a85a2','#6a85a2'][l];c.fillRect(-OX,38,OX,111);c.fillRect(216,38,W0-216-OX,111);c.restore()}
 strip(DEC('veille-lumiere'),l,5,0,38);strip(DEC('veille-'+curSkin()),w&&!RM.matches?8+at(RISE,u):at(DOZE,u),15,83,75)}
""")
rep("purse();sleepScene();","purse();sleepScene(now);")
rep(" S.camp=1;S.hp=S.max;"," view.sleepAt=performance.now();view.wakeAt=null;S.camp=1;S.hp=S.max;")
rep("function wake(){if(!campRes)return;const r=campRes;campRes=null;S.camp=0;while(SC)popSC();","function wake(){if(!campRes)return;const r=campRes;campRes=null;if(RM.matches)return wakeUp(r);view.wakeAt=performance.now();tone(330,.3);$('sov').inert=true;setTimeout(()=>wakeUp(r),DOZE_MS)}\nfunction wakeUp(r){$('sov').inert=false;S.camp=0;while(SC)popSC();")
rep("act:i=>{tone(540);VMENU[i][2]()}","act:i=>{if(!campRes)return;tone(540);VMENU[i][2]()}")

# the boss counts swaps before it wakes up; phase, swaps, life and scan are saved with the run
rep("async function trySwap(a,b){\n","async function trySwap(a,b){\n if(bossIs(1)&&foe.count<=0){busy=true;return bossWake()}\n")
rep(" if(foe.count<=0){await foeAttack();foe.count=foe.every;hud()}}"," if(bossIs(1))bossStir();else if(foe.count<=0){await foeAttack();foe.count=foe.every;hud()}}\n if(bossDue())await bossPhase2()")
rep("function save(){","function save(){if(foe&&S)S.boss=foe.boss&&foe.hp>0&&foe.ph?{ph:foe.ph,count:foe.count,hp:foe.hp,known:foe.known,atk:foe.atk}:null;")
rep("foe.hp=foe.life;S.met.push(foe.name)","foe.hp=foe.life;const resumed=foe.boss&&!!S.boss;if(foe.boss)bossInit();S.met.push(foe.name)")
rep("w.pts=Math.min(w.pts,3*PW_NOTCH);fitPow()}foe.known=","if(!resumed)w.pts=Math.min(w.pts,3*PW_NOTCH);fitPow()}if(!foe.boss)foe.known=")
rep("n<2?'compteur-coups-alerte'","n<(bossIs(1)?4:2)?'compteur-coups-alerte'")
rep("['ATTAQUE '+f.atk,'#ff9a3c']","[bossIs(1)?'RÉVEIL DANS '+f.count:'ATTAQUE '+f.atk,'#ff9a3c']")
rep("' PV · frappe '+foe.atk+' tous les '+foe.every+' coups</p>","' PV · '+(bossIs(1)?'endormi, réveil dans '+foe.count+' coup'+(foe.count>1?'s':''):'frappe '+foe.atk+' tous les '+foe.every+' coups')+'</p>")
rep("+'Attaque dans <b","+(bossIs(1)?'Réveil':'Attaque')+' dans <b")
# beaten asleep: one rare plan more
rep(" if(foe.guard){\n  if(Math.random()<(bag?.7:.4))"," if(bossIs(1)){G.rare++;out.push(img(ITEMS.rare.url)+' '+ITEMS.rare.name)}\n if(foe.guard){\n  if(Math.random()<(bag?.7:.4))")
# the shuffle can never loop for ever: it stops if the grid was replaced meanwhile, or after 2000 tries
rep(" let tries=0\n do{const ts="," if(grid[0][0]!==all[0])return\n let tries=0\n do{if(tries>2000){fillFresh();return}const ts=")
rep(" drawArenaFx(c,now)\n"," drawArenaFx(c,now);drawWave(c,now)\n")
# titles on a dark band above Pod's face; the level line waits for the XP line to leave
rep("c.globalAlpha=u<.12||u>.85?.6:1;txt(s,108+dx,40,'#fff4de',px,.5,'#2d2623')","const bh=px===18?22:14;c.globalAlpha=u<.12||u>.85?.5:.92;c.fillStyle='#2d2623';c.fillRect(-OX,31,W0,bh);c.fillStyle='#09cee9';c.fillRect(-OX,31+bh,W0,1);c.globalAlpha=u<.12||u>.85?.6:1;txt(s,108+dx,33,'#fff4de',px,.5,'#2d2623')")
rep("tone(f,.16,'triangle',.1,i*.09))},500)}","tone(f,.16,'triangle',.1,i*.09))},950)}")
open('template.html','w').write(t);print('ok32')
