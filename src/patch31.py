# Patch 31: sleep mode replaces the recharge station, one touch list for every
# screen, title screen (BIBLE-SF.md § 0.6 septies and octies).
import re
t=open('template.html').read()
def rep(a,b,n=1):
  global t;assert t.count(a)==n,(t.count(a),a[:110]);t=t.replace(a,b)
def cut(a,z,b=''):
  global t;assert t.count(a)==1,(t.count(a),a[:110]);i=t.index(a);j=t.index(z,i+len(a));t=t[:i]+b+t[j:]

# ---------- skins in unlock order
i=t.index("const SKINS=[\n")+len("const SKINS=[\n");j=t.index("]\nconst skinBy",i)
L=[l.rstrip(',') for l in t[i:j].split('\n')];L.sort(key=lambda l:int(re.search(r'lv:(\d+)',l).group(1)));assert len(L)==9
t=t[:i]+',\n'.join(L)+t[j:]

# ---------- native screens: one at a time, drawn on the canvas, with real buttons on top
cut("let SK=null // Skin screen","function drawHud(now){",r"""const RM=matchMedia('(prefers-reduced-motion: reduce)')
// Current screen {n name, b buttons [{id,r:[x,y,w,h],l label,f action}], roll, area, draw(now), back(), sky backdrop, res}
// or null (combat). r is mirrored for left-handed play.
let SC=null
function pushSC(o){o.prev=SC;o.t0=performance.now();sel=null;dropPress();SC=o;o.roll?.start();scDom()}
function popSC(){const o=SC;SC=o.prev;scDom();o.res?.()}
function scDom(){const v=$('sov');document.body.classList.toggle('sc',!!SC);v.replaceChildren()
 if(SC?.roll){const d=document.createElement('div');d.id='roll';d.tabIndex=0;d.setAttribute('role','listbox');d.setAttribute('aria-live','polite');v.append(d);SC.roll.bind(d)}
 for(const b of SC?.b||[]){const e=document.createElement('button');e.id=b.id;e.setAttribute('aria-label',b.l);e.onclick=()=>{if(!$('modal').open)b.f()};v.append(e)}
 sizeAll()}
function placeSC(){if(!SC)return;const at=(e,[x,y,w,h])=>{if(e)Object.assign(e.style,{left:(y>150?lx(x,w):x)*AK+'px',top:y*AK+'px',width:w*AK+'px',height:h*AK+'px'})}
 for(const b of SC.b||[])at($(b.id),b.r);if(SC.roll)at($('roll'),SC.area)}
const held=id=>$(id)?.matches(':active')

/* Touch list: follows the finger, keeps a little momentum, then the nearest line settles and becomes
   the active one. A tap picks a line, a tap on the active line runs it; a drag never runs anything.
   o: {n() lines, step px, loop, hit(y) line under the finger or null, name(i), act(i), settle(i)} */
class Roll{
 constructor(o){Object.assign(this,o);this.pos=this.to=o.at||0;this.drag=null;this.rub=0;this.last=0}
 start(){this.last=performance.now();this.on=this.i}
 get i(){const n=this.n(),k=Math.round(this.pos);return n?this.loop?((k%n)+n)%n:Math.max(0,Math.min(n-1,k)):0}
 lim(p){return this.loop?p:Math.max(0,Math.min(this.n()-1,p))}
 go(p){this.to=this.lim(p);this.moving=1;if(RM.matches)this.pos=this.to}
 move(d){this.go(Math.round(this.to)+d)}
 bind(d){this.el=d;this.label()
  d.onpointerdown=e=>{if(!e.isPrimary||$('modal').open)return;e.preventDefault();d.focus({preventScroll:true});d.setPointerCapture(e.pointerId);this.drag={id:e.pointerId,y:e.clientY,p:this.pos,far:0,s:[[performance.now(),e.clientY]]}}
  d.onpointermove=e=>{const g=this.drag;if(!g||e.pointerId!==g.id)return;const dy=e.clientY-g.y;if(!g.far&&Math.abs(dy)<7)return
   if(!g.far){g.far=1;g.y+=Math.sign(dy)*7}
   g.s.push([performance.now(),e.clientY]);if(g.s.length>6)g.s.shift()
   const p=g.p-(e.clientY-g.y)/AK/this.step,q=this.lim(p);this.pos=q+(p-q)*.3}
  d.onpointerup=e=>{const g=this.drag;if(!g||e.pointerId!==g.id)return;this.drag=null
   if(!g.far){const y=(e.clientY-$('sov').getBoundingClientRect().top)/AK,k=this.hit(y);if(k==null)return this.go(Math.round(this.pos));if(k===Math.round(this.pos)&&Math.abs(this.pos-k)<.3){this.pos=k;this.done();this.act?.(this.i)}else this.go(k);return}
   const a=g.s[0],b=g.s[g.s.length-1],dt=b[0]-a[0],v=dt>0&&performance.now()-b[0]<80?-(b[1]-a[1])/dt/AK/this.step:0
   this.go(Math.round(this.pos+Math.max(-2.4,Math.min(2.4,v*130))))}
  d.onpointercancel=()=>{if(this.drag){this.drag=null;this.go(Math.round(this.pos))}}}
 label(){this.on=this.i;this.el?.setAttribute('aria-label',this.n()?this.name(this.i):'Liste vide')}
 done(){if(this.loop){const n=this.n();this.pos=((this.pos%n)+n)%n}this.to=this.pos;this.moving=0;this.settle?.(this.i)}
 finish(){if(this.moving||this.drag){this.drag=null;this.pos=this.moving?this.to:this.lim(Math.round(this.pos));this.done()}}
 tick(now){const dt=Math.min(50,now-this.last);this.last=now
  if(!this.drag&&this.moving){this.pos+=(this.to-this.pos)*(1-Math.exp(-dt/85));if(Math.abs(this.to-this.pos)<.012){this.pos=this.to;this.done()}}
  if(this.i!==this.on){this.label();tone(620,.03,'square',.03);buzz(6)}}
}
// draws fn through a window of the screen; the edges dissolve when the list goes on
const FADE={};let winC=null
function windowed(x,y,w,h,up,down,fn){const K=n=>SP['vei/masque-fondu-'+n],key=[w,h,up,down].join()
 winC??=document.createElement('canvas');if(winC.width!==w||winC.height!==h){winC.width=w;winC.height=h}
 const g=winC.getContext('2d'),old=ux;g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;g.globalCompositeOperation='source-over';g.imageSmoothingEnabled=false;g.clearRect(0,0,w,h);g.translate(-x,-y);ux=g;try{fn()}finally{ux=old}
 if(up||down){const m=FADE[key]??=(()=>{const c=document.createElement('canvas');c.width=w;c.height=h;const q=c.getContext('2d');q.fillRect(0,up?8:0,w,h-(up?8:0)-(down?8:0));for(let i=0;i<w;i+=4){if(up&&K('haut')?.width)q.drawImage(K('haut'),i,0);if(down&&K('bas')?.width)q.drawImage(K('bas'),i,h-8)}return c})()
  g.setTransform(1,0,0,1,0,0);g.globalCompositeOperation='destination-in';g.drawImage(m,0,0)}
 ux.drawImage(winC,x,y)}
// cursor image: ends and grip kept, the rest stretched
function thumb(im,x,y,h){if(!im?.width)return;const w=im.width,H=im.height,m=8;y=Math.round(y);ux.drawImage(im,0,0,w,2,x,y,w,2);ux.drawImage(im,0,3,w,1,x,y+2,w,h-4);ux.drawImage(im,0,H-2,w,2,x,y+h-2,w,2);ux.drawImage(im,0,(H-m)>>1,w,m,x,y+((h-m)>>1),w,m)}
const V=n=>{const g=G.left&&SP['vei/'+n+'-gaucher'];return g&&g.width?g:SP['vei/'+n]}
// button image of the screen button `id`
function vbut(id,x,y,st=''){const im=V('bouton-'+(held(id)?id.slice(2)+'-appui':id.slice(2)+st));if(im)blit(im,lx(x,im.width),y)}
function drawSC(now){const c=ux;SC.roll?.tick(now)
 c.setTransform(1,0,0,1,0,0);c.globalAlpha=1;c.imageSmoothingEnabled=false
 const sky=SC.sky||'fond-metal',k=sky+(SC.scene?1:0);if(skies.k!==k){skies.c=backdrop(SC.scene||0,sky);skies.k=skies.c?k:''}
 if(skies.c)c.drawImage(skies.c,0,0);else{c.fillStyle='#a39b92';c.fillRect(0,0,W0,H0)}
 c.save();c.translate(OX,OY);SC.draw(now);c.restore()}
const gearBtn=()=>({id:'kGear',r:[179,342,37,42],l:'Réglages',f:()=>$('oGear').onclick()}),shipBtn=f=>({id:'kShip',r:[4,342,68,42],l:'Vaisseau',f})
const drawGear=()=>blit(UI(held('kGear')?'reglages-appui':'reglages'),lx(184,17),350)

/* ---------- Skin screen ---------- */
function openSkin(){return new Promise(res=>{if(SC?.n==='skin')return res();const was=busy;busy=true
 const roll=new Roll({n:()=>SKINS.length,step:30,at:SKINS.findIndex(s=>s.k===G.skin),hit(y){const k=Math.round(this.pos)+Math.round((y-250)/30);return Math.abs(y-250)<46&&k>=0&&k<SKINS.length?k:null},name:i=>'Skin '+skinName(SKINS[i])+(skinOpen(SKINS[i])?'':', débloqué au niveau '+SKINS[i].lv),
  settle(i){const s=SKINS[i];if(skinOpen(s)){if(G.skin!==s.k){G.skin=s.k;save();tone(700,.08)}}else tone(220,.1,'square',.04)}})
 pushSC({n:'skin',roll,area:[43,60,130,245],draw:drawSkin,back:closeSkin,res:()=>{busy=was;tone(540);save();if(S)hud();res()},
  b:[{id:'kUp',r:[4,222,38,31],l:'Skin précédent',f:()=>roll.move(-1)},{id:'kDown',r:[4,253,38,31],l:'Skin suivant',f:()=>roll.move(1)},shipBtn(closeSkin),gearBtn()]})})}
function closeSkin(){if(SC?.n!=='skin'||$('modal').open)return;SC.roll.finish();popSC()}
function drawSkin(now){
 const c=ux,ink='#2d2623',K=n=>SP['skin/'+n],R=SC.roll,s=SKINS[R.i],ok=skinOpen(s),n=SKINS.length
 headPod()
 if(ok){const sh=robotSheet(s.k);if(sh){let q=now%ROBOT_T[0],i=0;while(i<ROBOT_D[0].length-1&&q>=ROBOT_D[0][i])q-=ROBOT_D[0][i++];c.drawImage(sh,i*SW,0,SW,SH,46,52,128,128)}}
 else{const r=K('robot-'+s.k+'-bloque');if(r?.width)c.drawImage(r,46,50,128,128);blit(K('cadre'),42,61);blit(K('cadenas'),99,101);txt('Débloqué au niveau '+s.lv,198,182,ink,9,1)}
 blit(K('titre-skin'),18,188);blit(K('fleche-haut'),lx(22,13),244);blit(K('fleche-bas'),lx(22,13),256)
 windowed(43,203,130,100,R.pos>.5,R.pos<n-1.5,()=>{const m=Math.round(R.pos)
  for(let k=m-2;k<=m+2;k++){if(k<0||k>=n)continue;const q=SKINS[k],y=30*(k-R.pos);if(k===m)blit(K('skin-'+q.k+(skinOpen(q)?'-choisi':'-bloque')),43,235+y);else blit(K('skin-'+q.k),54,237+y)}})
 blit(SP['vei/rail-skin'],lx(189,5),203);thumb(SP['vei/curseur-skin'],lx(189,5),203+76*Math.max(0,Math.min(1,R.pos/(n-1))),24)
 s.d.forEach((l,i)=>txt(l,108,307+12*i,ink,9,.5))
 if(ok&&S&&S.camp!==2&&s.k!==curSkin())txt('Équipé au prochain départ.',108,334,'#7a3813',9,.5)
 blit(UI('onglet-vaisseau'),lx(10,54),350);blit(UI('onglet-apparence-actif'),lx(66,78),348);blit(UI('onglet-verrouille'),lx(146,32),350);drawGear()}

/* ---------- title ---------- */
// the title picture alone: replace here when the animated logo is approved
function drawLogo(now){blit(UI('logo'),20,18)}
const hasGame=()=>!!(G.tuto||G.run)
function wipe(){save=()=>{};['podland-save','podland-inv','podland-dex'].forEach(k=>{try{localStorage.removeItem(k)}catch(e){}});location.reload()}
async function askWipe(){if(await panel('Nouvelle partie ?','Ta progression, tes crédits, ton équipe et ta base de données seront <b>effacés</b>. Le tutoriel recommencera.',[['Annuler'],['Tout effacer']],null,true,'parch')===1)wipe()}
// resolves 1 when the tutorial is skipped
function titleScreen(){return new Promise(res=>{const old=hasGame(),go=v=>{tone(540);SC.res=()=>res(v);popSC()}
 pushSC({n:'titre',sky:'fond-titre',b:[{id:'kGo',r:[14,270,188,30],l:old?'Continuer':'Commencer',f:()=>go(0)},{id:'kAlt',r:[49,306,118,30],l:old?'Nouvelle partie':'Passer le tutoriel',f:()=>old?askWipe():go(1)},gearBtn()],
  draw(now){const c=ux,sh=robotSheet(G.skin),g=G.left?'-gaucher':'',p=id=>held(id)?'-appui':'';drawLogo(now);blit(UI('ombre-pod'),70,228)
   if(sh){let q=now%ROBOT_T[0],i=0;while(i<ROBOT_D[0].length-1&&q>=ROBOT_D[0][i])q-=ROBOT_D[0][i++];c.drawImage(sh,i*SW,0,SW,SH,44,112,128,128)}
   blit(UI((old?'continuer':'commencer')+g+p('kGo')),14,270);blit(UI((old?'nouvelle-partie':'passer-tutoriel')+p('kAlt')),49,311);drawGear()}})})}

/* ---------- sleep mode ---------- */
const VC={w:'#d8f1ff',b:'#4db8ff',l:'#9adcff',d:'#1e5f94',k:'#050b14',o:'#ff9a3c'}
const TINT=new Map();function tinted(im,col,mode='source-in'){if(!im?.width)return im;let m=TINT.get(im);if(!m)TINT.set(im,m={});return m[col+mode]??=(()=>{const c=document.createElement('canvas');c.width=im.width;c.height=im.height;const g=c.getContext('2d');g.drawImage(im,0,0);g.globalCompositeOperation=mode;g.fillStyle=col;g.fillRect(0,0,c.width,c.height);return c})()}
// Pod asleep in the airlock. Provisional: everything about the upper scene is in this function,
// waiting for the approved images (« Mode veille/01 Pod » and « 02 Scene »).
function sleepScene(){const c=ux,sh=robotSheet();blit(UI('ombre-robot'),89,SY+GY);if(sh)c.drawImage(sh,0,0,SW,SH,76,72,64,64);c.fillStyle='rgba(16,30,58,.55)';c.fillRect(-OX,38,W0,111)}
function purse(){blit(V('entete-ressources'),111,4);const D=tinted(UI('chiffres-vie-bleu-planche-10'),'#fff4de'),put=(v,n,x)=>{const s=String(v);if(s.length>n)txt(s,x+12*n-1,25,'#fff4de',9,1);else[...s.padStart(n,'0')].forEach((d,i)=>strip(D,+d,10,x+12*i,24))};put(G.stars,2,126);put(G.gold,3,175)}
function cloud(now){headPod();purse();sleepScene();blit(V('ecran-cathodique'),0,154);const c=ux;c.fillStyle='#2d2623';c.fillRect(-OX,342,W0,1)
 if(!RM.matches){c.save();c.beginPath();c.rect(6,159,204,178);c.clip();for(let k=-1;k<3;k++)blit(V('bande-cathodique'),6,159+95*k+(now/28)%95);c.restore()}
 blit(UI('onglet-vaisseau'),lx(15,54),350);blit(UI('onglet-pirater-grise'),lx(78,54),350);blit(UI('onglet-verrouille'),lx(142,32),350);drawGear()}
const cloudSC=o=>pushSC({scene:1,...o,b:[...(o.b||[]),shipBtn(()=>$('oShip').onclick()),gearBtn()]})
const planReady=()=>G.incub.some(e=>e.until<=Date.now())
const VMENU=[['equipe','Équipe',()=>openTeam(),()=>'Tes unités, leurs PV et leur rôle.'],['marchand','Marchand',()=>openCall(),()=>'Appelle un marchand par radio.'],['imprimante-3d','Imprimante 3D',()=>openPrinter(),()=>planReady()?'Une impression est terminée !':'Imprime une unité à partir d’un plan.'],['reveil','Réveil',()=>wake(),()=>'Réveille Pod et monte au pont '+(S.p+1)+'.']]
let campRes=null
function campfire(){
 S.camp=1;S.hp=S.max;S.poison=0;S.gh=S.gh>0?S.gm:0;S.allies.forEach(a=>a.hp=a.max);foe=null;Object.assign(view,{a:0,ban:null});S.shop??=makeShop();hintMove=null
 busy=false;save();hud();tone(392,.3);tone(523,.4,'triangle',.1,.15)
 cloudSC({n:'veille',area:[8,172,200,143],back(){},roll:new Roll({n:()=>4,loop:1,step:34,at:1,hit(y){const d=Math.round((y-228)/34);return d>=-1&&d<=2?Math.round(this.pos)+d:null},name:i=>VMENU[i][1]+'. '+VMENU[i][3](),act:i=>{tone(540);VMENU[i][2]()}}),
  draw(now){cloud(now);blit(V('titre-veille'),12,162);const R=this.roll,m=Math.round(R.pos)
   windowed(8,174,200,139,false,false,()=>{for(let k=m-2;k<=m+3;k++){const q=VMENU[((k%4)+4)%4],d=k-R.pos,y=209+34*d+2*Math.max(0,Math.min(1,d)),im=V('bouton-'+q[0]+(k===m?R.drag&&!R.drag.far&&held('roll')?'-appui':'-choisi':''));if(im)blit(im,lx(k===m?12:20,im.width),y)
     if(q[0]==='imprimante-3d'&&planReady()&&Math.floor(now/400)%2){ux.fillStyle=VC.o;ux.fillRect(lx(k===m?6:14,4),Math.round(y)+15,4,4)}}})
   txt(VMENU[R.i][3](),108,325,VC.l,9,.5)}})
 setTimeout(()=>{if(SC?.n==='veille')tip('veille','Pod se connecte au <b>cloud</b> : ton équipe est réparée '+img(HEART_URL,14)+'<br>Fais glisser le menu, puis touche le choix actif.')},900)
 return new Promise(r=>campRes=r)
}
function wake(){if(!campRes)return;const r=campRes;campRes=null;S.camp=0;while(SC)popSC();tone(523,.2);tone(784,.3,'triangle',.1,.12);r()}
const backTo=()=>{if(!$('modal').open){tone(540);popSC()}}
// rail beside a list: only when the list is longer than its window
function cathRail(x,y,h,off,size){if(size<=h)return;const r=SP['vei/rail-cathodique'],H=Math.max(12,Math.round(h*h/size));if(r?.width)ux.drawImage(r,0,0,5,r.height,x,y,5,h);thumb(SP['vei/curseur-cathodique'],x,y+(h-H)*Math.max(0,Math.min(1,off/(size-h))),H)}
// line lists: the active line stays in the middle as long as the list can scroll
function lines(n,step,rows,y0,h,o){const size=()=>n()*step-(step-rows),max=()=>Math.max(0,size()-h)
 const R=new Roll({n,step,...o,off(){const p=this.pos,k=n()-1,e=p<0?p:p>k?p-k:0;return Math.max(0,Math.min(max(),(p-1)*step))+e*step},hit(y){if(y<y0||y>=y0+h)return null;const k=Math.floor((y-y0+this.off())/step);return k>=0&&k<n()?k:null}});R.size=size;R.max=max;return R}

/* team */
const MINI={Holospectre:[3,17]}
function miniFace(name){const m=byName(name);return FACE['mini '+name]??=(()=>{const c=document.createElement('canvas');c.width=27;c.height=25;const g=c.getContext('2d');g.fillStyle=VC.k;g.fillRect(0,0,27,25)
 if(FOE_TEST&&isCube(m)){g.drawImage(foeFace(m),0,-2);return c}
 const p=m.pic,q=document.createElement('canvas');q.width=p.width;q.height=p.height;const z=q.getContext('2d',{willReadFrequently:true});z.drawImage(p,0,0);const d=z.getImageData(0,0,p.width,p.height).data;let x0=p.width,y0=p.height
 for(let i=0;i<p.width*p.height;i++)if(d[i*4+3]>40){x0=Math.min(x0,i%p.width);y0=Math.min(y0,Math.floor(i/p.width))}
 const[a,b]=MINI[name]||[0,0];g.drawImage(p,1-x0-a,-y0-b);return c})()}
function teamRows(){const r=[];if(G.garou)r.push({name:'Cerbère',hp:Math.max(0,S.gh),max:S.gm,el:'ion',txt:'<b>Tirs +50 %</b> tant qu’il est debout.'})
 for(const a of S.allies){const R=roleOf(a.name);r.push({name:a.name,hp:a.hp,max:a.max,el:R==='healer'?'soin':R==='bag'?'soute':EL[a.power],txt:R?ROLE[R]:'<b>+15 %</b> aux tirs '+ELEM[a.power].name.toLowerCase()+'.'})}
 for(let i=S.allies.length;i<TEAM;i++)r.push({free:1})
 for(const s of G.stranded)for(const a of s.allies)r.push({name:a.name,wait:s.p})
 return r}
function openTeam(){let rows=teamRows();const Y=176,H=130
 const roll=lines(()=>rows.length,33,31,Y,H,{name:i=>{const r=rows[i];return r.free?'Emplacement libre':cubeTxt(r.name)+(r.wait?', en attente au pont '+r.wait:', '+r.hp+' sur '+r.max+' PV')},act(i){const r=rows[i];tone(540)
  if(r.free)return info('Emplacement libre','Pirate un ennemi affaibli, ou imprime un plan 3D, pour agrandir l’équipe.<p>Pod garde <b>'+TEAM+' unités</b> au plus.</p>')
  info(r.name,r.wait?'Cette unité attend Pod au <b>pont '+r.wait+'</b>.':'<p>'+(r.hp>0?r.hp+' / '+r.max+' PV':'<b>Détruit</b> pour cette ascension')+'</p><p>'+r.txt+'</p>',r.name==='Cerbère'?wolfPic:picOf(r.name))}})
 cloudSC({n:'equipe',roll,area:[8,Y,200,H],back:backTo,b:[{id:'v-retour-large',r:[12,306,192,32],l:'Retour',f:backTo}],
  draw(now){cloud(now);blit(V('titre-equipe'),12,156);const off=roll.off(),m=Math.round(roll.pos)
   windowed(8,Y,200,H,off>1,off<roll.max()-1,()=>rows.forEach((r,i)=>{const y=Math.round(Y+33*i-off),x=12;if(y>Y+H||y<Y-33)return;blit(V('ligne-equipe'+(i===m?'-choisie':'')),x,y)
    if(r.free){blit(V('plus'),x+10,y+9);txt('Emplacement libre',x+37,y+12,VC.b);return}
    blit(miniFace(r.name),x+3,y+3);txt(cubeTxt(r.name).toUpperCase(),x+37,y+7,VC.w)
    if(r.wait){txt('En attente au pont '+r.wait,x+37,y+19,VC.o);return}
    const f=r.hp/r.max;txt(r.hp+' / '+r.max,x+142,y+7,VC.l,9,1);ux.fillStyle=VC.k;ux.fillRect(x+37,y+20,104,5);ux.fillStyle=f<=.3?VC.o:VC.b;{const w=r.hp>0?Math.max(1,Math.floor(102*f)):0;ux.fillRect(x+38,y+21,w,3);ux.fillStyle=VC.w;ux.fillRect(x+38,y+21,w,1)}
    if(r.el==='soute')blit(V('carte-credit'),x+162,y+7);else blit(V('element-'+r.el),x+160,y+5)}))
   cathRail(205,Y,H,off,roll.size());vbut('v-retour-large',12,302)}})}

/* radio call, then the shop */
const MER=[['ferrailleur','07'],['mecano','12'],['xenobiologiste','23']]
function openCall(){const m=S.shop.m,[id,ch]=MER[m],T=['« '+MERCHANTS[m].say+' »','Tu veux voir le stock ?'],N=T.join('').length;let end=0
 const on=now=>RM.matches?1e9:now-SC.t0-400,typed=now=>Math.max(0,Math.min(N,Math.floor(on(now)/32))),bye=()=>{if(end||$('modal').open)return;tone(300,.15,'square',.04);if(RM.matches)return popSC();const me=SC;end=performance.now();setTimeout(()=>{if(SC===me)popSC()},300)}
 tone(1200,.08,'square',.04);tone(1500,.08,'square',.04,.12)
 let beep=0
 cloudSC({n:'appel',back:bye,b:[{id:'kText',r:[8,174,200,118],l:T.join(' '),f(){SC.t0=-1e6}},{id:'v-acheter',r:[12,294,99,40],l:'Acheter',f(){if(!end){tone(540);openShop()}}},{id:'v-quitter',r:[112,294,92,40],l:'Quitter l’appel',f:bye}],
  draw(now){cloud(now);const o=on(now),k=typed(now),talk=k<N&&o>=0,step=Math.floor(now/100)
   if(talk&&Math.floor(k/3)!==beep){beep=Math.floor(k/3);tone(260+60*m+rnd(60),.03,'square',.02)}
   blit(V('titre-appel'),12,162);blit(V('cadre-portrait'),12,178);blit(V('pod-ecoute'),14,180);blit(V('cadre-portrait-actif'),136,178)
   strip(V(id+'-planche-3'),talk?step%2:!RM.matches&&now%5200<110?2:0,3,138,180)
   if(o<0)strip(V('parasites-ouverture-planche-8'),Math.min(7,Math.floor((o+400)/50)),8,138,180);if(end)strip(V('parasites-fermeture-planche-6'),Math.min(5,Math.floor((now-end)/50)),6,138,180)
   txt('Canal',108,180,VC.b,5,.5);strip(V(talk?'onde-planche-8':'onde-silence-planche-8'),RM.matches?0:Math.floor(now/80)%8,8,84,190);txt(ch,108.6,233,VC.l,10,.5)
   txt('POD',46,249,VC.b,9,.5);txt(MERCHANTS[m].name.toUpperCase(),170,249,VC.l,9,.5)
   blit(V('cadre-texte'),12,261);const a=T[0].slice(0,k),b=T[1].slice(0,Math.max(0,k-T[0].length));txt(a,20,267,VC.w);txt(b,20,279,VC.w)
   if(Math.floor(now/400)%2||talk){const L=b||k>=T[0].length?b:a;ux.fillStyle=VC.b;ux.fillRect(20+(L?glyphs(L,VC.w,9).tw:0)+3,(L===a&&!b?267:279),4,7)}
   vbut('v-acheter',12,296,'-choisi');vbut('v-quitter',112,296)}})}
const soldOut=im=>{let m=TINT.get(im);if(!m)TINT.set(im,m={});return m.out??=(()=>{const c=document.createElement('canvas');c.width=im.width;c.height=im.height;const g=c.getContext('2d');g.drawImage(im,0,0);const d=g.getImageData(0,0,c.width,c.height),a=d.data;for(let i=0;i<a.length;i+=4){const l=(.3*a[i]+.59*a[i+1]+.11*a[i+2])/255;a[i]=5+25*l;a[i+1]=14+81*l;a[i+2]=26+122*l}g.putImageData(d,0,0);return c})()}
const SHOP={torch:['Cellule d’énergie','Pour une veille'],potion:['Kit de réparation','Pod : +40 PV en combat'],elixir:['Nano-gel','Répare une unité'],stars:['Puces de piratage','Pour pirater'],egg:['Plan 3D','Imprimé en 1 h'],rare:['Plan 3D rare','Imprimé en 3 h']}
function shopRows(){const L=G.dyn||0
 return[...S.shop.offers.map(o=>({pic:ITEMS[o.k].pic16||ITEMS[o.k].pic,n:SHOP[o.k][0],d:SHOP[o.k][1],price:o.price,left:'× '+o.qty,out:!o.qty&&'Épuisé',buy(){o.qty--;G[o.k]++}})),
  {pic:UI('dynamo'),n:'Dynamo niv. '+Math.min(3,L+1),d:'1 cran en '+DYN_S[Math.min(3,L+1)]+' s',price:DYN_PRICE[L],left:'niv. '+L+' / 3',out:L>=3&&'Installée',buy(){G.dyn=L+1}}]}
function openShop(){let rows=shopRows(),note=null;const m=S.shop.m,[id]=MER[m],Y=209,H=99
 const say=s=>{note={s,t:performance.now()}}
 const roll=lines(()=>rows.length,31,29,Y,H,{name:i=>{const r=rows[i];return r.n+', '+r.d+', '+(r.out||r.price+' crédits, '+r.left)},act(i){const r=rows[i]
  if(r.out||G.gold<r.price){tone(220,.12,'square',.04);say(r.out?'« Il n’y en a plus. »':'« Pas assez de crédits. »');return}
  G.gold-=r.price;r.buy();tone(880,.1);tone(1320,.15,'triangle',.08,.08);buzz(15);save();hud();rows=shopRows();say('« Marché conclu ! »');roll.label()}})
 cloudSC({n:'achats',roll,area:[8,205,200,97],back:backTo,b:[{id:'v-quitter-large',r:[12,306,192,32],l:'Quitter',f:backTo}],
  draw(now){cloud(now);const X=(x,w)=>lx(x,w),tx=G.left?14:50,L=G.left;blit(V('titre-achats'),12,160);blit(V('portrait-petit-'+id),X(12,32),175);txt(MERCHANTS[m].name.toUpperCase(),tx,179,VC.l);txt(note&&now-note.t<2200?note.s:'« '+MERCHANTS[m].say+' »',tx,192,VC.w)
   const off=roll.off(),a=Math.round(roll.pos),x=X(12,182)
   windowed(x,Y,182,H,off>1,off<roll.max()-1,()=>rows.forEach((r,i)=>{const y=Math.round(Y+31*i-off);if(y>Y+H||y<Y-31)return
    blit(V('ligne-achat'+(r.out?'-epuisee':i===a?'-choisie':'')),x,y);if(r.out&&i===a){ux.strokeStyle=VC.b;ux.strokeRect(x+.5,y+.5,181,28)}
    const p=r.pic,px=x+(L?160:6),qx=x+(L?1:138),nx=x+(L?50:31);if(p?.width)blit(r.out?soldOut(p):p,px+8-p.width/2,y+14-p.height/2)
    txt(r.n,nx,y+5,r.out?VC.d:VC.w);txt(r.d,nx,y+16,r.out?VC.d:i===a?VC.l:VC.b)
    if(r.out)return txt(r.out,qx+21.5,y+11,VC.d,9,.5)
    const poor=G.gold<r.price,g=glyphs(String(r.price),poor?'#ff7a6b':VC.w,9),w=15+g.tw,q=Math.round(qx+21.5-w/2);blit(V('carte-credit-petite'),q,y+4);txt(r.price,q+15,y+5,poor?'#ff7a6b':VC.w);if(poor){ux.fillStyle='#ff7a6b';ux.fillRect(q+14,y+8,g.tw+1,1)}
    txt(r.left,qx+21.5,y+16,i===a?VC.l:VC.b,9,.5)}))
   cathRail(X(199,5),Y,H,off,roll.size());vbut('v-quitter-large',12,304)}})}

/* 3D printer: G.incub keeps its name and end times from the incubator */
function openPrinter(){let rev=null
 const free=()=>G.incub.length<2,kind=()=>G.rare?'rare':G.egg?'egg':null,can=()=>!rev&&free()&&kind()
 const start=()=>{const k=can()&&kind();if(!k){tone(220,.12,'square',.04);return}G[k]--;G.incub.push({kind:k,until:Date.now()+HATCH[k]});tone(520,.2);tone(300,.3,'square',.03,.1);save();hud()}
 const slot=i=>{if(rev)return;const e=G.incub[i];if(!e)return start();if(e.until>Date.now())return tone(440,.06,'square',.03)
  rev={i,e,a:hatchling(e.kind),t:performance.now()};tone(300,.08);[784,988,1318].forEach((f,j)=>tone(f,.2,'triangle',.1,.2+j*.1));buzz([30,40,30]);setTimeout(reveal,RM.matches?700:1300)}
 const reveal=async()=>{const{i,e,a}=rev,me=SC;G.incub.splice(G.incub.indexOf(e),1);S.dex.push(a.name);const isNew=!dex.includes(a.name);if(isNew){dex.push(a.name);saveDex()}
  const kept=await addAlly(a);save();hud();rev=null
  await panel(a.name,(isNew?'<b class="new">Nouveau !</b> ':'')+'Impression terminée.<p>'+(kept?'Rejoint l’équipe · <b>'+a.max+' PV</b>':'Relâché dans la station.')+'</p>',[['Continuer']],picOf(a.name))}
 cloudSC({n:'imprimante',back:()=>{if(!rev)backTo()},b:[0,1].map(i=>({id:'kSlot'+i,r:[12+98*i,177,94,112],l:'Emplacement '+(i+1),f:()=>slot(G.left?1-i:i)})).concat([{id:'v-imprimer',r:[12,291,100,42],l:'Imprimer',f:start},{id:'v-retour',r:[113,291,92,42],l:'Retour',f:()=>SC.back()}]),
  draw(now){cloud(now);const c=ux;blit(V('titre-imprimante-3d'),12,162)
   for(let i=0;i<2;i++){const x=12+98*i,y=177,mid=x+47,e=G.incub[i];blit(V('imprimante-case'),x,y)
    if(!e){blit(V('imprimante-tete-repos'),x+8,y+10);blit(V('plus'),x+41,y+40);txt('Emplacement libre',mid,y+83,VC.b,9,.5);const n=G.egg+G.rare;txt(n?n+(n>1?' plans':' plan')+' en stock':'Aucun plan',mid,y+101,VC.b,9,.5);continue}
    const R=e.kind==='rare'?'-rare':'',left=e.until-Date.now(),av=Math.max(0,Math.min(1,1-left/HATCH[e.kind])),k=Math.round(56*(1-av)),f=V('forme'+R),d=V('forme'+R+'-pointilles')
    txt('Plan 3D'+(R?' rare':''),mid,y+83,VC.w,9,.5);blit(V('imprimante-barre-fond'),x+8,y+94);const b=V('imprimante-barre-pleine'),bw=b?.width?Math.round(b.width*av):0;if(bw)c.drawImage(b,0,0,bw,b.height,x+8,y+94,bw,b.height)
    if(rev?.e===e){const fr=Math.floor((now-rev.t)/70),p=picOf(rev.a.name),h=Math.min(1,60/Math.max(p.width,p.height));if(fr>=3){const q=fr===3?tinted(p,'#ffffff'):p,w=Math.round(p.width*h),z=Math.round(p.height*h);c.drawImage(q,mid-(w>>1),y+72-z,w,z)}
     if(fr<8&&!RM.matches)strip(V('revelation'+R+'-planche-8'),fr,8,x+15,y+12);continue}
    if(f?.width&&d?.width){if(k)c.drawImage(d,0,0,48,k,x+23,y+16,48,k);if(k<56){c.drawImage(f,0,k,48,56-k,x+23,y+16+k,48,56-k);if(k)c.drawImage(tinted(f,'#ffffff'),0,k,48,1,x+23,y+16+k,48,1)}}
    if(left>0)blit(V('imprimante-tete'),x+8,y+5+k);else blit(V('imprimante-tete-repos'),x+8,y+10)
    txt(left>0?fmt(left)+(left>36e5-6e4?' min':''):'Terminé : touche',mid,y+101,left>0?VC.l:Math.floor(now/400)%2?VC.w:VC.o,9,.5)}
   vbut('v-imprimer',12,293,can()?'-choisi':'-desactive');vbut('v-retour',113,293)}})}
""")
rep("const SY=37,ui=$('ui'),ux=ui.getContext('2d')","const SY=37,ui=$('ui');let ux=ui.getContext('2d')\nconst skies={k:'',c:null}")
rep(",RACK=[['oVie'","\nconst RACK=[['oVie'")
rep(",KRACK=[['kUp',4,222,38,31],['kDown',4,253,38,31],['kPrev',50,204,116,29],['kNext',50,267,116,30],['kShip',0,342,65,42],['kGear',179,342,37,42]]","")
rep("of[...RACK,...KRACK])put","of RACK)put");rep("uiBack=null,skinBack=null","uiBack=null");rep("uiBack=skinBack=null}","uiBack=null;skies.k=''}")
cut(" // recharge station: the old square frame\n"," fx.width=innerWidth*dpr"," placeSC()\n")
rep("function backdrop(scene=1){\n const f=UI('fond-metal')","function backdrop(scene=1,base='fond-metal'){\n const f=UI(base)")
i=t.index('<div id="sov">');j=t.index('</div>',i);t=t[:i]+'<div id="sov">'+t[j:]
rep("body.camp #ui,body.camp #ov,body.skin #ov,body:not(.skin) #sov{display:none}","body.sc #ov,body:not(.sc) #sov{display:none}#roll{position:absolute;pointer-events:auto;touch-action:none;cursor:grab;outline:0;-webkit-touch-callout:none;user-select:none;-webkit-user-select:none}#roll:active{cursor:grabbing}")
rep("body.camp #app{visibility:visible}","");rep("body.camp{background:#1a1d26}","")
cut("if(S){const cp=S.camp===1;","drawFx(now);requestAnimationFrame(loop)","if(SC)drawSC(now);else if(S){drawArena(now);drawBoard(now)}")
rep(" if(S.camp===1){drawCamp(now);return}\n","");cut("function campArt(c,x,now){","function drawBoard(now){")
rep("const idleUi=()=>(!busy||SK)&&!$('modal').open&&S&&S.camp!==2","const idleUi=()=>(!busy||SC)&&!$('modal').open&&S&&(S.camp!==2||SC)")
rep("if(busy&&!SK||","if(busy&&!SC||")
cut("$('kUp').onclick=$('kPrev')","$('oFoe').onclick=","")
rep(" if(SK&&!$('modal').open){if(e.key==='ArrowUp')moveSkin(-1);if(e.key==='ArrowDown')moveSkin(1);if(e.key==='Escape')closeSkin();return}\n"," if(SC){if($('modal').open||$('coach').classList.contains('show'))return;const R=SC.roll;if(R&&(e.key==='ArrowUp'||e.key==='ArrowDown')){e.preventDefault();R.move(e.key==='ArrowUp'?-1:1)}if(R&&(e.key==='Enter'||e.key===' ')&&!$('sov').querySelector('button:focus')){e.preventDefault();if(!e.repeat){R.finish();R.act?.(R.i)}}if(e.key==='Escape')SC.back?.();return}\n")
# saved run kept while the title is on screen
rep("function save(){G.run=S&&S.p","function save(){if(SC?.n!=='titre')G.run=S&&S.p")

# ---------- the old station goes away
i=t.index("const merchantS=sprite(");j=t.index("\n",i);t=t[:i]+t[j+1:]
i=t.index("let campRes=null,campT0=0");j=t.index("function drawMon(g,name",i);t=t[:i]+t[j:]
i=t.index("function drawFire(g,x,yb,s,now){");j=t.index("/* ---------- input ---------- */",i);t=t[:i]+t[j:]
rep("$('capture').onclick=()=>S.camp?openShop():throwStar()","$('capture').onclick=()=>throwStar()")
rep("if(S.camp)return leaveCamp();if(!busy)bestiary(true)","if(!busy)bestiary(true)");rep("$('weak').onclick=()=>S.camp?openNest():$('tip').onclick()","$('weak').onclick=()=>$('tip').onclick()")
rep(" if(S.camp===1){if(e.isPrimary&&!$('modal').open)campTap(e);return}\n"," if(SC)return\n")
rep("if(camp&&S.camp!==1){","if(camp){");cut(" if(camp){\n  $('ename').textContent='Borne de recharge'"," $('weak').querySelector('.badge')?.remove()\n")
i=t.index("const eggFrame=(e,now)=>");j=t.index("function hatchAnim(",i);t=t[:i]+t[j:]
i=t.index("function hatchAnim(");j=re.compile(r"\n(?=(?:async )?(?:function|const|let|/\*|//))").search(t,i).start();t=t[:i]+t[j+1:]
rep("if(S.camp!==1)m.append(sk)","m.append(sk)")

# ---------- words and pictures: plans, cards, sleep
rep("(S.camp?'Borne de recharge':ROOMS[k].name)","(S.camp?'Mode veille':ROOMS[k].name)")
cut("  const c0=await panel('La borne de recharge'","\n","  const c0=await panel('Le mode veille','Entre deux ponts,<br>Pod peut se mettre en <b>veille</b><br>avec une '+img(ITEMS.torch.url,18)+' cellule d’énergie&nbsp;:<p>· l’équipe récupère <b style=\"white-space:nowrap\">'+img(HEART_URL,15)+' tous ses PV</b><br>· un <b>marchand</b> répond par radio<br>· l’<b>imprimante 3D</b> fabrique tes plans</p>Sinon, tu montes directement…<br>sans réparation.',[['Se mettre en veille · 1 '+img(ITEMS.torch.url,18)],['Monter sans réparer']],null,false,'parch')")
rep("['Borne de recharge · 1 '","['Se mettre en veille · 1 '")
rep("<p><b>Borne de recharge</b> · une cellule d’énergie : réparation, marchand, incubateur à œufs.</p>","<p><b>Mode veille</b> · une cellule d’énergie : équipe réparée, marchand par radio, imprimante 3D.</p>")
rep("desc:'Active une borne de recharge'","desc:'Pour une veille'")
rep("egg:{name:'Œuf xéno',short:'œufs xéno',desc:'Éclot en 1 h dans l’incubateur'","egg:{name:'Plan 3D',short:'plans 3D',desc:'Imprimé en 1 h'")
rep("rare:{name:'Œuf xéno rare',short:'œufs xéno rares',desc:'Éclot en 3 h · unité puissante'","rare:{name:'Plan 3D rare',short:'plans 3D rares',desc:'Imprimé en 3 h · unité puissante'")
rep("say:'Un œuf xéno ?'","say:'Un plan de créature ?'")
rep(" if(SP.campfire?.width)FIRE_URL=frameOf(SP.campfire,2,6).toDataURL()\n","");rep(",FIRE_URL=''","")
rep(",F=img(FIRE_URL||'',14)","");rep("'Active une<br>'+F+' borne de recharge'","'Pour une veille'")
rep("ITEMS.egg.desc='Éclot en 1 h<br>dans l’incubateur';ITEMS.rare.desc='Éclot en 3 h<br>unité puissante'","ITEMS.egg.desc='Imprimé en 1 h';ITEMS.rare.desc='Imprimé en 3 h<br>unité puissante'")
rep("if(SP.torch_32?.width)ITEMS.torch.pic=","if(SP.torch?.width)ITEMS.torch.pic16=frameOf(SP.torch,0,4)\n if(SP.torch_32?.width)ITEMS.torch.pic=")
rep("if(SP.egg_common?.width)ITEMS.egg.pic=can(SP.egg_common)","if(SP['vei/plan-3d']?.width)ITEMS.egg.pic=can(SP['vei/plan-3d'])")
rep("if(SP.egg_rare?.width)ITEMS.rare.pic=can(SP.egg_rare)","if(SP['vei/plan-3d-rare']?.width)ITEMS.rare.pic=can(SP['vei/plan-3d-rare'])")
rep("if(SP.coin?.width){COIN_FR=[...Array(8)].map((_,i)=>frameOf(SP.coin,i,8))","if(SP['vei/carte-credit-planche-8']?.width){COIN_FR=[...Array(8)].map((_,i)=>frameOf(SP['vei/carte-credit-planche-8'],i,8))")
rep("<span>Incubateur : '","<span>Imprimante 3D : '");rep("(left>0?'éclot dans '+fmt(left)","(left>0?'encore '+fmt(left)");rep("prêt à éclore à la prochaine borne","terminé, à ouvrir en mode veille")
rep("[['Apparence'],['Escouade'],['Inventaire']","[['Apparence'],['Équipe'],['Inventaire']")

# ---------- start: always through the title
cut(" if(G.run&&G.run.p!=null){S=G.run;S.coach??={}","\n S={aff:1,skin:G.skin,p:1,"," const run=G.run&&G.run.p!=null?G.run:null")
cut(" ;(G.tuto?prepare():intro()","\n"," titleScreen().then(skip=>{if(run){S=run;S.coach??={};S.hp=Math.max(1,S.hp);fillFresh();return S.camp?goCamp():enterRoom()}\n  if(skip){G.tuto=1;G.garou=1;G.skip=1;save()}\n  return(G.tuto?prepare():Promise.resolve()).then(()=>newRun())})")
i=t.index("const POD_LOGO=true");j=t.index("async function pouch(){",i);t=t[:i]+t[j:]
i=t.index(" if(c===1&&await panel('Nouvelle partie ?'");j=t.index("\n",i);t=t[:i]+" if(c===1)askWipe()}"+t[j:]
t=t.replace('Escouade','Équipe').replace('escouade','équipe')
open('template.html','w').write(t);print('ok31')
