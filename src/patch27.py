# Patch 27: combat screen from the user's mockups (BIBLE-SF.md § 0.6). One
# native canvas (216x384 centred, enlarged by a whole factor of physical
# pixels) drawn with the interface images of src/ui/. The old frame only
# remains for the recharge station.
import re
t=open('template.html').read()
def rep(a,b,n=1):
  global t;assert t.count(a)==n,(t.count(a),a[:110]);t=t.replace(a,b)
def cut(a,z,b):
  global t;assert t.count(a)==1,(t.count(a),a[:110]);i=t.index(a);j=t.index(z,i+len(a));t=t[:i]+b+t[j:]

# ---------- markup: canvas + invisible real buttons on top of it
i=t.index('<div id="ctl">');j=t.index('</button></div>',t.index('id="fire"',i))+len('</button></div>');t=t[:i]+t[j:]
rep('<canvas id="fx"></canvas>','''<canvas id="ui" aria-hidden="true"></canvas>
<div id="ov"><button id="oVie" aria-label="Vie de Pod et soute"></button><button id="oGear" aria-label="Réglages"></button><button id="oFoe" aria-label="Infos de l’ennemi"></button><button id="scan" aria-label="Scan"></button><button id="block" aria-label="Bloquer"></button><button id="fire" aria-label="Tir"></button><button id="oShip" aria-label="Vaisseau"></button><button id="oHack" aria-label="Pirater"></button></div>
<canvas id="fx"></canvas>''')
i=t.index('#ctl{position');j=t.index('</style>',i);t=t[:i]+"""@font-face{font-family:PodTitre;src:url(data:font/ttf;base64,__PODTITRE__)}@font-face{font-family:PodTexte;src:url(data:font/ttf;base64,__PODTEXTE__)}
body{background:#a39b92}body:before{display:none}#arena,#status{display:none!important}
#ui{position:fixed;image-rendering:pixelated;touch-action:none}#ov{position:fixed;--k:1px;pointer-events:none}
#ov button{position:absolute;margin:0;padding:0;border:0;background:none;pointer-events:auto;cursor:pointer;touch-action:manipulation;-webkit-touch-callout:none;user-select:none;-webkit-user-select:none}
#ov button:focus-visible{outline:2px solid #2d2623;outline-offset:-1px}#ov button[hidden]{display:none}#ov #fire,#ov #block{touch-action:none}
#app{visibility:hidden}body.camp #app{visibility:visible}body.camp #ui,body.camp #ov{display:none}body.camp{background:#1a1d26}
"""+t[j:]

# ---------- geometry (native px; arena y = native y - SY)
rep("let LW=260,AK=1\n","""let LW=216,AK=1,W0=216,H0=384,OX=0,OY=0,uiBack=null
const SY=37,ui=$('ui'),ux=ui.getContext('2d'),RACK=[['oVie',0,0,107,37],['oGear',179,344,37,40],['oFoe',109,0,107,52],['scan',156,154,42,28],['block',4,306,64,38],['fire',70,306,140,38],['oShip',8,344,66,40],['oHack',75,344,62,40]]
""")
rep("slimX=()=>LW/2-28,garouX=()=>slimX()-58,foeX=()=>LW/2+66,GY=113","slimX=()=>wolfUp()?76:49,garouX=()=>26,foeX=()=>168,GY=99")
rep("function arenaPt(x,y){const r=scene.getBoundingClientRect();return[r.left+x*AK,r.top+y*AK]}","function arenaPt(x,y){const r=ui.getBoundingClientRect();return[r.left+(OX+x)*AK,r.top+(OY+SY+y)*AK]}\nconst natPt=(x,y)=>arenaPt(x,y-SY)\n// left-handed: the lower half is mirrored, except the board\nconst lx=(x,w)=>G.left?216-x-w:x")
cut("function cellPt(r,c){","\n","function cellPt(r,c){return natPt(38.5+28*c,196.5+32*r)}")
cut("function pwPt(){","\n","function pwPt(){return natPt(lx(49,0),170)}")
cut("const starTarget=()=>","\n","const starTarget=()=>natPt(lx(105,0),356)")
cut("function cellFrom(e){","\n","function cellFrom(e){const[x0,y0]=natPt(24.5,180.5),c=Math.floor((e.clientX-x0)/AK/28),r=Math.floor((e.clientY-y0)/AK/32);return r>=0&&r<NR&&c>=0&&c<NC?[r,c]:null}")
t=t.replace("fly?14:0","fly?2:0");assert "fly?14" not in t
t=re.sub(r"\bbc\.addEventListener\('pointer(down|move|up|cancel)'",r"onBoard('pointer\1'",t)
rep("onBoard('pointerdown',e=>{","const onBoard=(n,f)=>{bc.addEventListener(n,f);ui.addEventListener(n,f)}\nonBoard('pointerdown',e=>{")
rep("bc.setPointerCapture(e.pointerId)","e.currentTarget.setPointerCapture(e.pointerId)")
cut("function sizeAll(){","\n}\n","""function sizeAll(){
 dpr=Math.min(3,devicePixelRatio||1)
 // native screen: whole number of physical pixels per game pixel, metal all around
 const D=devicePixelRatio||1,PW=Math.round(innerWidth*D),PH=Math.round(innerHeight*D),f=Math.min(PW/216,PH/384),k=Math.floor(f)>=f*.75?Math.floor(f):f
 W0=Math.min(376,Math.max(216,Math.floor(PW/k)));H0=Math.max(384,Math.floor(PH/k));OX=(W0-216)>>1;OY=Math.floor((H0-384)*.4);AK=k/D;CS=28*AK
 if(ui.width!==W0||ui.height!==H0){ui.width=W0;ui.height=H0;uiBack=null}
 const L=Math.floor((PW-W0*k)/2)/D,T=Math.floor((PH-H0*k)/2)/D,put=(e,x,y,w,h)=>{e.style.left=x+'px';e.style.top=y+'px';if(w){e.style.width=w+'px';e.style.height=h+'px'}}
 put(ui,L,T,W0*AK,H0*AK);put($('ov'),L+OX*AK,T+OY*AK);for(const[n,x,y,w,h]of RACK)put($(n),(y>150?lx(x,w):x)*AK,y*AK,w*AK,h*AK)
 // recharge station: the old square frame
 const wr=$('boardWrap'),W=Math.floor(Math.min(wr.clientWidth,wr.clientHeight*400/491)),s=Math.floor(W*352/400)
 if(W>0){$('relic').style.width=W+'px';$('relic').style.setProperty('--u',W/100+'px');frameArt();BS=s;bc.style.width=bc.style.height=s+'px';bc.width=bc.height=Math.round(s*dpr)}
 fx.width=innerWidth*dpr;fx.height=innerHeight*dpr""")
rep("new ResizeObserver(sizeAll)","new ResizeObserver(()=>requestAnimationFrame(sizeAll))")

# ---------- sprites: one game pixel = one art pixel
rep("const SCALE={'Colosse blindé':.95,'IA corrompue':.95,'Drake-X':.8,'Cerbère':1.5}","const SCALE={'Drake-X':.6}")
rep("m.white=silhouette(m.pic,'#fff');m.url","m.white=silhouette(m.pic,'#ff8a78');m.url",2)
rep("m.white=silhouette(wolfPic,'#fff')","m.white=silhouette(wolfPic,'#ff8a78')")
rep("view.robotAct=k==='dodge'?6:7;view.slimAtk=performance.now();","view.robotAct=k==='dodge'?p.dir>0?8:6:7;view.slimAtk=performance.now()-(k==='dodge'?0:240);")

# ---------- scene
i=t.index("function scenery(c,t){");j=t.index("function allyBox(a,i){",i)
t=t[:i]+r"""const EL=['plasma','cryo','ion','bio'],UI=n=>SP['ui/'+n],BT=n=>G.left?SP['gau/'+n]:UI(n)
const blit=(im,x,y)=>{if(im?.width)ux.drawImage(im,Math.round(x),Math.round(y))}
const strip=(im,i,n,x,y)=>{if(im?.width){const w=im.width/n;ux.drawImage(im,i*w,0,w,im.height,Math.round(x),Math.round(y),w,im.height)}}
// pixel text: drawn once, thresholded so the enlarged glyphs stay crisp, then cached
const GLY=new Map(),SUBST={'−':'-','–':'-','—':'-','×':'x','·':'-','…':'...',' ':' ',' ':' ','«':'"','»':'"'}
function glyphs(s,col,px,out){const key=s+'|'+col+'|'+px+'|'+(out||'');let g=GLY.get(key);if(g)return g
 const c=document.createElement('canvas'),q=c.getContext('2d',{willReadFrequently:true}),F=px+'px '+(px%9?'PodTitre':'PodTexte')+',monospace',str=[...s].map(x=>SUBST[x]??x).join('')
 q.font=F;const w=Math.ceil(q.measureText(str).width)+4,cap=Math.round(q.measureText('H').actualBoundingBoxAscent);c.width=w;c.height=px*2+4;q.font=F;q.fillStyle=col;q.fillText(str,2,cap+Math.ceil(px*.4)+2)
 const d=q.getImageData(0,0,w,c.height);for(let i=3;i<d.data.length;i+=4)d.data[i]=d.data[i]>127?255:0;q.putImageData(d,0,0)
 let r=c;if(out){r=document.createElement('canvas');r.width=w;r.height=c.height;const o=r.getContext('2d'),sh=silhouette(c,out);const k=(sh.width-w)/2;for(const[a,b]of[[-1,0],[1,0],[0,-1],[0,1],[-1,-1],[1,1],[-1,1],[1,-1]])o.drawImage(sh,a-k,b-k);o.drawImage(c,0,0)}
 r.tw=w-4;r.top=Math.ceil(px*.4)+2;if(GLY.size>400)GLY.clear();if(fontsIn)GLY.set(key,r);return r}
let fontsIn=false;Promise.all([document.fonts.load('5px PodTitre'),document.fonts.load('9px PodTexte')]).then(()=>{fontsIn=true;GLY.clear()},()=>{fontsIn=true})
// x,y = top left of the capitals; al 0 left, .5 centre, 1 right
function txt(s,x,y,col,px=9,al=0,out){const g=glyphs(String(s),col,px,out);ux.drawImage(g,Math.round(x-g.tw*al)-2,Math.round(y)-g.top)}
function backdrop(){
 const f=UI('fond-metal');if(!f?.width)return null
 const c=document.createElement('canvas');c.width=W0;c.height=H0;const g=c.getContext('2d')
 for(let a=-1;a<=1;a++)for(let b=-1;b<=1;b++){g.save();g.translate(OX+(a?a>0?432:0:0),OY+(b?b>0?768:0:0));g.scale(a?-1:1,b?-1:1);g.drawImage(f,0,0);g.restore()}
 const d=UI('decor-sas');if(d?.width){g.fillStyle='#2d2623';g.fillRect(0,OY+37,W0,1);g.drawImage(d,OX-80,OY+38)}
 const l=UI('lisiere-pupitre');if(l?.width){const y=OY+149;g.drawImage(f,0,154,1,5,0,y,W0,5);for(let x=OX-432;x<W0;x+=216)g.drawImage(l,x,y)
  // metal below the edge hides the bottom of the scene picture
  for(let a=-1;a<=1;a++){g.save();g.translate(OX+(a>0?432:0),OY);if(a)g.scale(-1,1);g.drawImage(f,0,154,216,12,0,154,216,12);g.restore()}}
 return c}
function drawArena(now){
 const c=ux;c.setTransform(1,0,0,1,0,0);c.globalAlpha=1;c.imageSmoothingEnabled=false
 uiBack??=backdrop();if(uiBack)c.drawImage(uiBack,0,0);else{c.fillStyle='#a39b92';c.fillRect(0,0,W0,H0)}
 c.save();c.beginPath();c.rect(0,OY+38,W0,111);c.clip();c.translate(OX,OY+SY)
 if(now<view.shake)c.translate(rnd(5)-2,rnd(3)-1)
 const X=slimX(),Y=foeX(),sha=UI('ombre-robot')
 if(wolfUp())blit(sha,garouX()-19,GY);blit(sha,X-19,GY);if(foe&&view.a>0){c.globalAlpha=view.a;blit(sha,Y-19,GY);c.globalAlpha=1}
 // hacked units: small, on the back row, never over Pod
 const shown=S.allies.slice(-4)
 shown.forEach((a,i)=>{const[x,y,w,h]=allyBox(a,i),bl=now-(a.hit||-1e4)<450&&Math.floor(now/60)%2;drawMon(c,a.name,x,y+h+Math.round(Math.sin(now/180+i)),h,now,true,bl?.3:1)})
 if(wolfUp()){const m=byName('Cerbère'),at=now-view.wolfAtk,bl=now-(view.wolfHurt||-1e4)<450&&Math.floor(now/60)%2;let row=0,i=Math.floor(now/150)%6;if(at>=0&&at<570){row=1;i=Math.min(5,Math.floor(at/95))}
  if(m.sheet){c.save();c.globalAlpha=bl?.35:1;c.translate(garouX(),GY+2+(m.pads?.[row]?.[i]??0));c.scale(-1,1);c.drawImage(m.sheet,i*m.fw,row*m.fh,m.fw,m.fh,-m.fw/2,-m.fh,m.fw,m.fh);c.restore()}}
 const sh=robotSheet(S.aff??1)
 if(sh){
  const hop=Math.max(0,1-(now-view.slimHop)/380),[f,row]=robotFrame(now)
  const ox=Math.round(X-32+Math.sin(hop*Math.PI)*6),oy=Math.round(GY-64-Math.sin(hop*Math.PI)*10)
  c.drawImage(sh,f*SW,row*SH,SW,SH,ox,oy,SW,SH)
  if(row===4&&f>=24&&f<=44&&foe&&view.a>0){const bx0=ox+62,by0=oy+28,ty=GY-Math.min(40,foe.pic.height*foe.s*.5),col=view.shotCol||'#86ffff',n=Math.max(1,Y-bx0),wd=Math.floor(now/40)%2
   for(let x=0;x<n;x++){const y=Math.round(by0+(ty-by0)*x/n);c.globalAlpha=.45;c.fillStyle=col;c.fillRect(bx0+x,y-4-wd,1,9+2*wd);c.globalAlpha=1;c.fillRect(bx0+x,y-2,1,5);c.fillStyle='#ffffff';c.fillRect(bx0+x,y-1,1,3)}}}
 const pip=(x,y,f)=>{c.fillStyle='#2d2623';c.fillRect(Math.round(x)-8,Math.round(y),16,4);c.fillStyle=f>.5?'#09cee9':f>.25?'#ff9a3c':'#ff4a3d';c.fillRect(Math.round(x)-7,Math.round(y)+1,Math.max(1,Math.round(14*f)),2)}
 shown.forEach((a,i)=>{const[x,y]=allyBox(a,i);pip(x,y-4,a.hp/a.max)});if(wolfUp())pip(garouX()-6,GY-58,S.gh/S.gm)
 if(S.poison)txt('CORROSION '+S.poison,X,GY-72,'#a6ff7d',9,.5,'#2d2623')
 if(foe&&view.a>0){
  const m=foe,w=Math.round(m.pic.width*m.s),h=Math.round(m.pic.height*m.s),v=Math.max(0,1-(now-view.hit)/350)
  const bob=m.fly?-2+Math.round(Math.sin(now/330)):0
  const x=Math.round(Y+view.dx+Math.sin(v*18)*v*5+(m.count<=1&&!foeTurn&&m.hp>0?Math.sin(now/28)*.8:0)),y=Math.round(GY+bob+view.dy+(m.fly?0:(m.pad||0)*m.s+2))
  c.save();c.globalAlpha=view.a;c.translate(x,y);if(view.sc!==1)c.scale(view.sc,view.sc)
  if(m.sheet){const at=now-view.foeAtk,ht=now-view.hit;let row=0,i=Math.floor(now/150)%6
   if(ht>=0&&ht<200&&m.hitPic?.width)c.drawImage(m.hitPic,-(w>>1),-h+(m.fly?0:m.hitPad*m.s-(m.pad||0)*m.s),w,h)
   else{if(at>=0&&at<570){row=1;i=Math.min(5,Math.floor(at/95))}c.drawImage(m.sheet,i*m.fw,row*m.fh,m.fw,m.fh,-(w>>1),-h+(m.fly?0:((m.pads?.[row]?.[i]??(m.pad||0))-(m.pad||0))*m.s),w,h)}}
  else{c.drawImage(m.pic,-(w>>1),-h,w,h);if(v>0){c.globalAlpha=view.a*v*.8;c.drawImage(m.white,-(w>>1),-h,w,h)}}
  c.restore()
  const sw=(now-(view.scan||-1e5))/1000;if(sw>0&&sw<1){const yy=Math.round(GY-Math.abs(Math.sin(sw*Math.PI*1.5))*Math.min(72,h));c.fillStyle='#09cee966';c.fillRect(Y-(w>>1),yy-3,w,7);c.fillStyle='#86ffff';c.fillRect(Y-(w>>1),yy,w,1)}}
 if(view.flee&&SP.garou_flee){const u=now-view.flee;if(u<2400)c.drawImage(SP.garou_flee,Math.round(Y-32+u*u*.00005+u*.04),Math.round(GY-62-Math.abs(Math.sin(u/75))*6));else view.flee=0}
 drawArenaFx(c,now)
 if(throwArc){const u=throwArc.u,x=Math.round(lerp(X+20,Y,u)),y=Math.round(GY-36-Math.sin(u*Math.PI)*34),sf=starAt(now);if(sf)c.drawImage(...sf,x-8,y-8,16,16);else c.drawImage(star,x-8,y-8,16,16)}
 if(ball){const sf=starAt(now),x=Math.round(Y+Math.sin(ball.rot)*8),y=Math.round(ball.y);if(sf)c.drawImage(...sf,x-8,y-15,16,16);else c.drawImage(star,x-8,y-15,16,16)}
 // moves left before the attack: fixed above the enemy, under the damage numbers
 if(foe&&foe.hp>0&&view.a>.9&&view.sc>.9&&!S.camp){const n=Math.max(0,foeTurn?0:foe.count);blit(UI(n<2?'compteur-coups-alerte':'compteur-coups'),144,55-SY);txt(n,184.5,59-SY,'#2d2623',9,.5)}
 for(let i=floaters.length;i--;){const f=floaters[i],u=(now-f.t0)/900;if(u>=1){floaters.splice(i,1);continue}
  c.globalAlpha=u>.8?.5:1;const y=Math.max(4,Math.round(f.y-E.out(u)*14))
  if(f.img)c.drawImage(f.img,Math.round(Math.min(f.x,99)-f.img.width/2),Math.max(14,y-12));else{const px=/^[−+]\d+$/.test(f.text)?18:9,g=glyphs(f.text,f.color,px,'#2d2623');txt(f.text,Math.max(g.tw/2+2,Math.min(LW-2-g.tw/2,f.x)),y-px+2,f.color,px,.5,'#2d2623')}}
 c.globalAlpha=1
 if(view.ban&&now-view.ban.t0<1700){const u=(now-view.ban.t0)/1700,s=view.ban.t.toUpperCase(),px=glyphs(s,'#fff4de',18,'#2d2623').tw>205?9:18,dx=u<.12?-Math.round((1-u/.12)*24):u>.85?Math.round((u-.85)/.15*24):0;c.globalAlpha=u<.12||u>.85?.6:1;txt(s,108+dx,40,'#fff4de',px,.5,'#2d2623');c.globalAlpha=1}
 c.restore();c.save();c.translate(OX,OY);drawHud(now);c.restore()
}
// face in the enemy frame: drawn portrait, else the front of its own sprite
const FACE={};function foeFace(f){const k=UI('portrait-cube-test');if(FOE_TEST&&isCube(f))return k;return FACE[f.name]??=(()=>{const c=document.createElement('canvas');c.width=28;c.height=30;const g=c.getContext('2d',{willReadFrequently:true}),p=f.pic,q=document.createElement('canvas');q.width=p.width;q.height=p.height;const z=q.getContext('2d');z.drawImage(p,0,0);const d=z.getImageData(0,0,p.width,p.height).data;let x0=p.width,y0=p.height;for(let y=0;y<p.height;y++)for(let x=0;x<p.width;x++)if(d[(y*p.width+x)*4+3]>40){x0=Math.min(x0,x);y0=Math.min(y0,y)}
 g.fillStyle='#2d2623';g.fillRect(0,0,28,30);g.drawImage(p,2-x0,2-y0);return c})()}
function drawHud(now){
 const c=ux,ink='#2d2623',f=foe&&S.camp!==2?foe:null
 // header: Pod on the left, the enemy mirrored on the right
 const life=(p,x)=>{const v=p>0?Math.max(1,Math.min(100,Math.ceil(100*p-1e-6))):0,vc=v<=10?'rouge':v<=30?'orange':'bleu';[...String(v).padStart(3,'0')].forEach((d,i)=>strip(UI('chiffres-vie-'+vc+'-planche-10'),+d,10,x+12*i,24))}
 blit(UI('entete-'+ROBOT_COL[S.aff??1]),4,4);life(S.hp/S.max,36)
 ;[...String(G.lvl||1).padStart(2,'0')].forEach((d,i)=>strip(UI('chiffres-niveau-planche-10'),+d,10,76+6*i,26));for(let i=0;i<Math.min(5,G.lvlN||0);i++)blit(UI('niveau-cran'),88+3*i,26)
 if(f){blit(UI('entete-ennemi'),111,4);life(f.hp/f.life,144);blit(UI('faiblesse-'+(f.known?EL[f.weak]:'inconnue')),129,24)
  blit(foeFace(f),183,5)
  let n=f.name.toUpperCase();if(glyphs(n,'#fff4de',9).tw>60)n=n.split(' ')[0].slice(0,11)
  blit(UI('nom-ennemi'),143,36);txt(n,209,39,f.guard?'#ff9a3c':'#fff4de',9,1)
  if(f.known&&now-(view.scan||-1e5)<4500){txt('PV '+Math.max(0,f.hp)+'/'+f.life,140,54,'#fff4de',9,1,ink);txt('ATTAQUE '+f.atk,140,65,'#ff9a3c',9,1,ink)}}
 // gauge and scan
 const w=pwOf(),n=notches(),e=w.pts>0?EL[domElem()]:'neutre',px=lx(26,47);txt('PUISSANCE',G.left?191:26,158,ink,5,G.left?1:0);strip(UI('puissance-'+e+'-planche-8'),n,8,px,165)
 const part=w.pts/PW_NOTCH-n;if(n<7&&part>.01){if(dynOn())strip(UI('cran-recharge-'+e+(n===6?'-dernier':'')+'-planche-6'),Math.floor(now/150)%6,6,px+2+6*n,167)
  else{c.fillStyle=ELEM[domElem()].dark;c.fillRect(px+2+6*n,167,Math.max(1,Math.round(5*part)),7)}}
 if(!foeTurn)blit(UI($('scan').matches(':active')?'scan-appui':f&&!f.known?'scan':'scan-utilise'),lx(165,23),158)
 // main button, and Bloquer beside it
 const fx0=lx(78,121),held=now-(view.blk||-1e4)<220
 if(foeTurn){const used=atk&&atk.used&&!atk.ok
  if(used){blit(BT('tir-grise'),fx0,314);c.fillStyle='#89817a';c.fillRect(fx0+(G.left?14:2),317,106,19);blit(BT('esquive-gestes'),fx0,314);c.globalAlpha=.55;c.fillStyle='#89817a';c.fillRect(fx0+(G.left?14:1),315,107,24);c.globalAlpha=1}
  else strip(BT('esquive-gestes-planche-4'),Math.floor(now/90)%4,4,lx(54,160),314)
  if(atk&&!atk.used){const p=(now-atk.t0)/atk.d;let i=Math.max(0,Math.min(4,Math.floor(p*5)));if(atk.feint&&p>.5)i=Math.max(0,4-Math.floor(p*5));if(!atk.feint&&inWin('dodge',now))i=5
   strip(BT('alerte-planche-6'),i,6,lx(66,134),303)}}
 else{const pr=press?.k==='tir'?(now-press.t)/HOLD:0,tp=(now-(view.tap||-1e4))/45
  if(!n&&!(tp>=0&&tp<4))blit(BT('tir-grise'),fx0,314);else if(pr>.2)strip(BT('tir-charge-planche-9'),Math.min(8,Math.floor(pr*9)),9,fx0,314);else if(tp>=0&&tp<4)strip(BT('tir-appui-planche-4'),Math.floor(tp),4,fx0,314);else blit(BT('tir'),fx0,314)}
 blit(BT(foeTurn?held?'bloquer-appui':atk?.used&&!held?'bloquer-grise':'bloquer':'bloquer-grise'),lx(14,52),315)
 // tabs
 blit(UI('onglet-vaisseau'),lx(15,54),350);const hk=f&&S.p&&G.stars>0&&f.hp>0;blit(UI(hk?'onglet-pirater':'onglet-pirater-grise'),lx(78,54),350);blit(UI('onglet-verrouille'),lx(142,32),350);blit(UI($('oGear').matches(':active')?'reglages-appui':'reglages'),lx(184,17),350)
 if(f&&S.p){const s=Math.round(chance()*100)+'%',x=lx(105,0);txt(s,x-5,367,ink,9,1);blit(UI('icone-pirater'),x+1,367);txt(G.stars,x+10,367,ink)}
 // element shown by the tutorial
 if(view.hl&&now<view.hl.t1){const B={scan:[162,155,29,26],fire:[75,311,127,32],hack:[75,347,60,19]}[view.hl.k];if(B&&Math.floor(now/260)%2){B[0]=lx(B[0],B[2]);c.fillStyle='#ff9a3c';for(const[a,b,q,z]of[[0,0,B[2],2],[0,B[3]-2,B[2],2],[0,0,2,B[3]],[B[2]-2,0,2,B[3]]])c.fillRect(B[0]+a,B[1]+b,q,z)}}
}
"""+t[j:]
cut("function allyBox(a,i){","\n","function allyBox(a,i){return[104+15*i,GY-40,32,32]}")
rep("function banner(text){","function banner(text){view.ban={t:text,t0:performance.now()};")

# ---------- board
cut(" const g=bx,P=PAD*dpr,C=CS*dpr;g.setTransform(1,0,0,1,0,0);g.clearRect(0,0,bc.width,bc.height)","\nfunction loop(now){",r""" const g=ux,D=G.dal?'dal/':'ui/',hint=hintMove&&now>hintAt?hintMove:null
 g.save();g.translate(OX,OY);g.beginPath();g.rect(22,181,174,128);g.clip()
 for(let r=0;r<NR;r++)for(let c=0;c<NC;c++){const o=grid[r]?.[c];if(!o||o.a<=0||o.sc<.98||Math.abs(o.y-r)+Math.abs(o.x-c)>.02)blit(UI('orbe-vide'),26+28*c,184+32*r)}
 for(let r=0;r<NR;r++)for(let c=0;c<NC;c++){const o=grid[r]?.[c];if(!o||o.a<=0||o.sc<=.05)continue
  let dx=0,dy=0;const isSel=sel&&sel[0]===r&&sel[1]===c
  if(hint&&hint.some(p=>p[0]===r&&p[1]===c)){const k=Math.round(Math.sin(now/70)*Math.max(0,Math.sin(now/420))*2);const[a,b]=hint;dx=(b[1]-a[1])*k;dy=(b[0]-a[0])*k}
  const im=SP[D+'orbe-'+EL[o.t]+['','-ligne','-colonne','-bombe'][o.sp||0]+(o.al?'-aligne':isSel&&!o.sp?'-selection':'')],x=26+28*o.x+dx,y=184+32*o.y+dy
  if(!im?.width)continue
  g.globalAlpha=Math.min(1,o.a);if(o.sc===1)blit(im,x,y);else{const s=Math.round(25*o.sc);g.drawImage(im,Math.round(x+12.5-s/2),Math.round(y+12.5-s/2),s,s)}
  if(isSel&&o.sp){g.fillStyle='#ffffff';for(const[a,b,w,h]of[[2,0,5,1],[18,0,5,1],[2,24,5,1],[18,24,5,1],[0,2,1,5],[24,2,1,5],[0,18,1,5],[24,18,1,5]])g.fillRect(Math.round(x)+a,Math.round(y)+b,w,h)}
  if(o.web){const X=Math.round(x),Y=Math.round(y);for(const[col,k]of[['#2d2623',1],['#fff4de',0]]){g.fillStyle=col;for(let i=2;i<23;i++){g.fillRect(X+i,Y+i+k,1,1);g.fillRect(X+24-i,Y+i+k,1,1);g.fillRect(X+i,Y+12+k,1,1);g.fillRect(X+12+k,Y+i,1,1)}for(let i=-6;i<=6;i++){const j=6-Math.abs(i);g.fillRect(X+12+i,Y+12+j+k,1,1);g.fillRect(X+12+i,Y+12-j+k,1,1)}}}}
 g.globalAlpha=1
 for(let i=beams.length;i--;){const b=beams[i],u=(now-b.t0)/320;if(u>=1){beams.splice(i,1);continue}
  g.globalAlpha=1-u*.6;g.fillStyle='#fff4de';const q=Math.max(1,Math.round(12*(1-u)))
  if(b.k==='h')g.fillRect(24,Math.round(196.5+32*b.i-q/2),170,q);else if(b.k==='v')g.fillRect(Math.round(38.5+28*b.i-q/2),182,q,126)
  else{const R=Math.round(16+u*30),X=38+28*b.c,Y=196+32*b.r;for(const[a,d,w,h]of[[-R,-R,2*R,2],[-R,R,2*R,2],[-R,-R,2,2*R],[R,-R,2,2*R+2]])g.fillRect(X+a,Y+d,w,h)}}
 g.restore()
}""")
rep("if(S){drawArena(now);drawBoard(now)}","if(S){const cp=S.camp===1;if(document.body.classList.contains('camp')!==cp){document.body.classList.toggle('camp',cp);sizeAll()}if(!cp)drawArena(now);drawBoard(now)}")

# aligned orbs light up before they break
rep("  // gauge & effects","  for(const k of[...clear,...make.keys()])grid[k/NC|0][k%NC].al=1\n  await wait(combo>3?100:180)\n  // gauge & effects")
rep("o.t=v.t;o.sp=v.sp;","o.al=0;o.t=v.t;o.sp=v.sp;")

# ---------- controls
cut("function ctlHud(camp){","\n}\n","""function ctlHud(camp){
 $('scan').hidden=camp||!foe||!!foe.known||foeTurn;$('scan').disabled=busy;$('oFoe').hidden=camp;$('oHack').disabled=camp||!S.p
 fire.setAttribute('aria-label',foeTurn?'Esquive : glisser, défense : appuyer':'Tir, '+notches()+' crans')""")
i=t.index("function paintAtk(now){");j=t.index("const coachGone=",i);t=t[:i]+t[j:]
t=t.replace("if(atk)paintAtk(performance.now());","").replace(";paintAtk(0)","").replace("\n paintAtk(performance.now())}","}");assert "paintAtk" not in t
rep("view.shotCol=ELEM[e].fx;view.robotAct=charged?4:1;","view.shotCol=ELEM[e].fx;if(!charged)view.tap=performance.now();view.robotAct=charged?4:1;")
rep("const fire=$('fire')\n","")
rep("const ABN={","const fire=$('fire')\nconst ABN={")
rep("$('scan').onclick=scan","""$('scan').onclick=scan
const idleUi=()=>!busy&&!$('modal').open&&S&&S.camp!==2
$('oFoe').onclick=()=>$('tip').onclick();$('oHack').onclick=()=>throwStar()
$('oVie').onclick=()=>{if(!idleUi())return;G.potion+G.elixir>0&&foe?pouch():inventory(false)}
$('oShip').onclick=async()=>{if(!idleUi())return;const c=await panel('Vaisseau','Pont '+Math.max(1,S.p)+' · '+img(COIN_URL,14)+' <b>'+G.gold+'</b> crédits',[['Escouade'],['Inventaire'],['Plan de la station'],['Base de données'],['Fermer']],null,true);[()=>$('team').onclick(),()=>$('stars').onclick(),()=>$('map').onclick(),()=>bestiary(true)][c]?.()}
$('oGear').onclick=async()=>{if(!idleUi())return;const on=(l,v)=>l+' : '+(v?'oui':'non'),c=await panel('Réglages','',[['Reprendre'],[on('Son',!muted)],[on('Orbes daltonien',G.dal)],['Main : '+(G.left?'gauche':'droite')],['Temps d’esquive : '+(G.slow?'long':'normal')],['Aide et nouvelle partie']],null,true)
 if(c===1)$('sound').onclick();if(c===2){G.dal=G.dal?0:1;save()}if(c===3){G.left=G.left?0:1;save();sizeAll()}if(c===4){G.slow=G.slow?0:1;save()}if(c===5)return $('help').onclick();if(c>0)$('oGear').onclick()}""")

# ---------- words: the user says "orbes"
for a,b in [("cellules ou plus : elles chargent","orbes ou plus : ils chargent"),("' PV · cellules '+","' PV · orbes '+"),("les cellules de son élément","les orbes de son élément"),
  ("Fais glisser une cellule pour en aligner <b>3</b> :<br>elles chargent","Fais glisser un orbe pour en aligner <b>3</b> :<br>ils chargent"),
  ("bloque 2 cellules, qui ne bougent plus tant qu’elles ne sont pas détruites","bloque 2 orbes, qui ne bougent plus tant qu’ils ne sont pas détruits"),
  ("convertit jusqu’à 3 cellules de ton élément en d’autres cellules","change jusqu’à 3 orbes de ton élément en une autre couleur"),
  ("Ouvre la <b>soute</b> en haut à droite","Touche ta <b>vie</b> en haut à gauche")]:rep(a,b)
t=t.replace("on fait glisser des cellules d’énergie pour aligner","on fait glisser des orbes d’énergie pour aligner").replace("Puissance avec les cellules,","Puissance avec les orbes,")
rep('aria-label="Cellules et actions"','aria-label="Borne de recharge"')
rep("img(ICON_URL[2],22)+'<span><b>Dynamo","img(SPR['ui/dynamo'],22)+'<span><b>Dynamo")
# ---------- Bloquer has its own button: touching Esquive without sliding costs nothing
cut("function foeSettle(){","\nfunction foeSlide","")
rep("press={k:'esq',t:performance.now(),x,last:x,n:atk};press.tm=setTimeout(foeSettle,180)}","press={k:'esq',t:performance.now(),x,last:x,n:atk}}\nfunction block(){if($('modal').open||$('coach').classList.contains('show')||!foeTurn)return;view.blk=performance.now();if(atk&&!atk.used)react('def',{t:view.blk,n:atk})}")
cut("function foeRelease(){","\n","function foeRelease(){dropPress()}")
rep("if(e.key===' '&&(document.activeElement===document.body||document.activeElement===fire)){e.preventDefault();pressDown(0)}","if(e.key===' '&&(document.activeElement===document.body||document.activeElement===fire||document.activeElement===$('block'))){e.preventDefault();if(foeTurn){if(!e.repeat)block()}else pressDown(0)}")
rep("$('oFoe').onclick=","$('block').addEventListener('pointerdown',e=>{if(!e.isPrimary)return;e.preventDefault();block()})\n$('oFoe').onclick=")
rep("ou <b>appuie</b> pour te défendre (dégâts ÷ 2)","ou touche <b>Bloquer</b> (dégâts ÷ 2)")
open('template.html','w').write(t);print('ok27')
