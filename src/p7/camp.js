/* ---------- campfire (scene) ---------- */
const MERCHANTS=[
 {key:'wanderer',name:'Marchand ambulant',say:'Des affaires ?',stock:[['torch',14],['potion',12],['stars',8],['elixir',32],['egg',30]]},
 {key:'alchemist',name:'Alchimiste',say:'Une fiole ?',stock:[['potion',8],['potion',8],['elixir',22],['torch',18]]},
 {key:'breeder',name:'Éleveuse',say:'Un bel œuf ?',stock:[['egg',22],['rare',55],['stars',10],['torch',16]]}]
const merchantS=sprite('......0000......../.....011110......./....01222210....../...0122222210...../...0123333210.000./...0133433310.06650/...0133333310.06650/....01333310.066650/...011111111006565 0/..0122222222106656 50/..0128888882106566 50/..0128878882106656 50/..01288888821066665 0/..0128888882100000 0/..012888888210....../..012888888210....../..011888888110....../...0888888880......./...0880000880......./...000....000.......'.replace(/ /g,''),['#1a1024','#5b3a7a','#7d58a6','#2a1a30','#ffd970','#7a4a20','#a8703a','#ffcf5a','#3e2858'])
const HATCH={egg:3600e3,rare:3*3600e3}
const fmt=ms=>{const m=Math.ceil(ms/60e3);return m>=60?Math.floor(m/60)+' h '+String(m%60).padStart(2,'0'):m+' min'}
function makeShop(){
 const m=MERCHANTS[rnd(MERCHANTS.length)],seen=new Set(),offers=[]
 for(const[k,pr]of[...m.stock].sort(()=>Math.random()-.5)){if(seen.has(k)||offers.length>=3)continue;seen.add(k);offers.push({k,price:Math.max(3,Math.round(pr*(.8+Math.random()*.4))),qty:1+rnd(3)})}
 return{m:MERCHANTS.indexOf(m),offers}
}
function hatchling(kind){
 const pool=kind==='rare'?[...TIERS[2],'Drake écarlate']:poolOf(Math.min(3,Math.max(1,S.p))),m=byName(pool[rnd(pool.length)])
 return mkAlly(m.name,Math.max(14,Math.round(m.life*.6*scaleOf(S.p).life)))
}
let campRes=null,campT0=0
function campfire(){
 S.camp=1;S.hp=S.max;S.poison=0;S.allies.forEach(a=>a.hp=a.max);foe=null;Object.assign(view,{a:0})
 if(!S.shop)S.shop=makeShop()
 campT0=performance.now();sel=null;hintMove=null
 busy=false;save();hud();tone(392,.3);tone(523,.4,'triangle',.1,.15)
 burst(...cellPt(5.3,3),'#ffb43a',18)
 setTimeout(()=>tip('camp1','Ton équipe est soignée '+img(HEART_URL,14)+'<br>Touche la <b>marchande</b> pour voir ses objets.'),900)
 return new Promise(r=>campRes=r)
}
async function leaveCamp(){
 if(!campRes)return
 const c=await panel('Éteindre le feu ?','Slim repart vers le <b>palier '+(S.p+1)+'</b>.',[['↑ Repartir'],['Rester au chaud']])
 if(c!==0)return
 const r=campRes;campRes=null;S.camp=0;r()
}
// scene layout in a 160×160 logical grid
const CAMP={fire:[160,270],merchant:[262,272],slim:[78,274]}
function nine(g,im,x,y,w,h,c,sc=1){const W=im.width,H=im.height,a=[0,c,W-c,W],b=[0,c,H-c,H],d=c*sc,X=[x,x+d,x+w-d,x+w],Y=[y,y+d,y+h-d,y+h]
 for(let i=0;i<3;i++)for(let j=0;j<3;j++)g.drawImage(im,a[i],b[j],a[i+1]-a[i],b[j+1]-b[j],X[i],Y[j],X[i+1]-X[i],Y[j+1]-Y[j])}
function drawMon(g,name,x,yb,h,now,flip,alpha=1){
 const m=name==='Braise'?null:byName(name),src=m&&m.sheet,p=picOf(name),fw=src?m.fw:p.width,fh=src?m.fh:p.height,w=fw*h/fh
 g.save();g.globalAlpha*=alpha;g.translate(Math.round(x),Math.round(yb));if(flip)g.scale(-1,1)
 if(src){const i=Math.floor(now/160+x*.37)%6;g.drawImage(src,i*fw,0,fw,fh,-w/2,-h,w,h)}else g.drawImage(p,-w/2,-h,w,h)
 g.restore()
}
function drawFire(g,x,yb,s,now){
 if(SP.campfire_glow){g.save();g.globalCompositeOperation='lighter';g.globalAlpha=.5+.12*Math.sin(now/110)+.06*Math.sin(now/37);g.drawImage(SP.campfire_glow,x-64*s*1.4,yb-20*s-64*s*1.4,128*s*1.4,128*s*1.4);g.restore()}
 if(SP.campfire){const i=Math.floor(now/110)%6;g.drawImage(SP.campfire,i*48,0,48,48,x-24*s,yb-46*s,48*s,48*s)}
}
function drawIncubator(g,x,yb,s,now){
 for(let i=0;i<G.incub.length&&i<2;i++){const e=G.incub[i],px=x+(26+i*17)*s,ready=e.until<=Date.now(),ang=ready?Math.sin(now/70+i)*.22:Math.sin(now/1100+i*1.3)*.04,w=16*s
  g.save();g.translate(px,yb);g.rotate(ang)
  const ef=eggFrame(e,now);if(ef!=null){const W=w*1.35;g.drawImage(SP.egg_hatch,ef*32,0,32,32,-W/2,-W*.9,W,W)}else g.drawImage(ITEMS[e.kind].pic,-w/2,-w,w,w)
  g.restore()
  if(ready&&SP.coin_sparkle){const f=Math.floor(now/90)%4;g.drawImage(SP.coin_sparkle,f*16,0,16,16,px-8*s,yb-18*s,16*s,16*s)}}
}
function drawCamp(now){
 const g=bx,k=bc.width/320,t=now
 g.setTransform(k,0,0,k,0,0);g.imageSmoothingEnabled=false
 if(SP.camp_bg?.width)g.drawImage(SP.camp_bg,0,0,320,320);else{g.fillStyle='#1b1534';g.fillRect(0,0,320,320)}
 const[fx,fy]=CAMP.fire,[mx,my]=CAMP.merchant,mer=MERCHANTS[S.shop.m]
 if(G.garou&&SP.garou_sleep){const i=Math.floor(t/520)%4;g.drawImage(SP.garou_sleep,i*128,0,128,96,-10,my-150,160,120)}
 const spots=[[60,214,1],[128,206,1],[194,206,0],[262,214,0]],ah=n=>{const m=n==='Braise'?null:byName(n);return m&&m.sheet?m.fh*m.s*1.2:52}
 S.allies.slice(-4).forEach((a,i)=>{const[x,y,f]=spots[i];drawMon(g,a.name,x,y,ah(a.name),t,!!f)})
 drawFire(g,fx,fy,1.5,t)
 drawIncubator(g,fx,fy+2,1.2,t)
 const ms=SP['merchant_'+mer.key];if(ms){const i=Math.floor(t/240)%4;g.drawImage(ms,i*48,0,48,64,mx-26,my-70,53,70)}
 if(SP.slim_campfire){const i=Math.floor(t/190)%6;g.drawImage(SP.slim_campfire,i*64,0,64,64,CAMP.slim[0]-48,CAMP.slim[1]-90,96,96)}
 // speech bubble
 const talk=now-campT0<4200
 g.setTransform(1,0,0,1,0,0);g.imageSmoothingEnabled=false
 const K=k,by=(my-74+Math.sin(t/260)*1.5)*K
 if(talk){g.font=16*dpr+'px SlimSerif,serif';const tw=g.measureText(mer.say).width,pw=tw+20*dpr,ph=30*dpr,bxp=Math.min(bc.width-pw-4,Math.max(4,mx*K-pw/2))
  if(SP.bubble)nine(g,SP.bubble,bxp,by-ph,pw,ph,8,dpr*1.2);g.fillStyle='#3a2414';g.textBaseline='middle';g.fillText(mer.say,bxp+10*dpr,by-ph/2-2*dpr);g.textBaseline='alphabetic'}
 else if(SP.bubble){const pw=40*dpr,ph=30*dpr,bxp=mx*K-pw/2;nine(g,SP.bubble,bxp,by-ph,pw,ph,8,dpr*1.2);if(SP.bubble_dots){const f=Math.floor(t/300)%3;g.drawImage(SP.bubble_dots,f*16,0,16,8,bxp+pw/2-12*dpr,by-ph/2-8*dpr,24*dpr,12*dpr)}}
 if(G.incub.some(e=>e.until<=Date.now())){g.font=16*dpr+'px SlimSerif,serif';const s='Prêt !',w2=g.measureText(s).width+12*dpr,x2=(fx+40)*K-w2/2,y2=(fy-68)*K;g.fillStyle='#7dffc6';rr(g,x2,y2,w2,22*dpr,6*dpr);g.fill();g.fillStyle='#10283a';g.textBaseline='middle';g.fillText(s,x2+6*dpr,y2+12*dpr);g.textBaseline='alphabetic'}
}
function campTap(e){
 const b=bc.getBoundingClientRect(),x=(e.clientX-b.left)/b.width*320,y=(e.clientY-b.top)/b.height*320
 const near=(p,rx,ry)=>Math.abs(x-p[0])<rx&&y>p[1]-ry&&y<p[1]+12
 if(near(CAMP.merchant,34,80))return openShop()
 if(near(CAMP.fire,46,140))return openNest()
 if(near(CAMP.slim,44,90)){tone(660,.08);return}
}
function win(title,cls){const m=$('modal');m.className=cls||'frame';m.innerHTML='';const h=document.createElement('h2');h.textContent=title;m.append(h);return m}
function openShop(){
 if(!S.camp||$('modal').open)return
 const shop=S.shop,mer=MERCHANTS[shop.m]
 const draw=note=>{const m=win(mer.name)
  m.prepend(portrait(SP['merchant_'+mer.key+'_portrait']||merchantS))
  const d=document.createElement('div');d.className='body';d.innerHTML='<div class="say">« '+mer.say+' »</div><div class="purse">'+img(COIN_URL,16)+' <b>'+G.gold+'</b> or</div>'+(note?'<div class="note">'+note+'</div>':'')
  const sh=document.createElement('div');sh.className='shop'
  shop.offers.forEach(o=>{const b=document.createElement('button'),it=ITEMS[o.k]
   b.disabled=!o.qty||G.gold<o.price
   b.innerHTML=img(it.url,22)+'<span><b>'+it.name+'</b><small>'+it.desc+'</small></span><em class="pr">'+(o.qty?img(COIN_URL,12)+' '+o.price:'épuisé')+'</em>'
   b.onclick=()=>{if(G.gold<o.price||!o.qty)return;G.gold-=o.price;o.qty--;G[o.k]++;tone(880,.1);tone(1320,.15,'triangle',.08,.08);save();hud();draw('Acheté : '+it.name+' !')}
   sh.append(b)})
  const go=document.createElement('button');go.className='primary';go.textContent='Retour au feu';go.onclick=()=>{m.close();tone(540);setTimeout(()=>tip('camp2','Touche le '+img(FIRE_URL,18)+' <b>feu</b> pour la <b>couveuse</b> : un œuf y éclot en temps réel, même jeu fermé.'),300)}
  m.append(d,sh,go);m.oncancel=null;if(!m.open)m.showModal()}
 draw();tone(500,.08)
}
function openNest(){
 if(!S.camp||$('modal').open)return
 let iv
 const draw=note=>{const m=win('Couveuse')
  const d=document.createElement('div');d.className='body';d.innerHTML=note||'Place un œuf au-dessus du feu. Il couve même quand tu n’es pas là.'
  const nest=document.createElement('div');nest.className='nest'
  for(let i=0;i<2;i++){const e=G.incub[i],b=document.createElement('button')
   if(e){const left=e.until-Date.now()
    if(left<=0){b.className='ready';b.innerHTML=img(ITEMS[e.kind].url,26)+'<b>Faire éclore !</b>'
     b.onclick=()=>{if(SP.egg_hatch?.width&&!b.dataset.go){b.dataset.go=1;const cv=document.createElement('canvas');cv.width=cv.height=96;cv.className='hatch';b.replaceWith(cv);tone(300,.08);buzz(20);hatchAnim(cv,()=>b.onclick());return}
      G.incub.splice(i,1);const a=hatchling(e.kind);S.allies.push(a);S.dex.push(a.name);const isNew=!dex.includes(a.name);if(isNew){dex.push(a.name);saveDex()}
      tone(784,.18);tone(988,.18,'triangle',.11,.12);tone(1318,.35,'triangle',.11,.24);buzz([30,40,30]);burst(...cellPt(2.4,3),'#ffe9a0',24,1.2)
      save();hud();draw(img(byName(a.name).url,48)+'<br><b>'+a.name+'</b> est né !'+(isNew?' <b class="new">Nouveau</b>':''))}}
    else{b.disabled=true;b.innerHTML=img(ITEMS[e.kind].url,26)+'<span>'+ITEMS[e.kind].name+'</span><small class="tm" data-i="'+i+'">'+fmt(left)+'</small>'}}
   else{const k=G.rare?'rare':G.egg?'egg':null;b.disabled=!k
    b.innerHTML=k?img(ITEMS[k].url,26)+'<span>Placer '+(k==='rare'?'l’œuf rare':'un œuf')+'</span><small>'+fmt(HATCH[k])+'</small>':'<span>Vide</span><small>Achète un œuf</small>'
    if(k)b.onclick=()=>{G[k]--;G.incub.push({kind:k,until:Date.now()+HATCH[k]});tone(520,.2);save();hud();draw()}}
   nest.append(b)}
  const go=document.createElement('button');go.className='primary';go.textContent='Retour au feu';go.onclick=()=>{clearInterval(iv);m.close();tone(540);setTimeout(()=>tip('camp3','Quand tu es prêt, touche <b>Repartir</b> pour monter au palier suivant.'),300)}
  m.append(d,nest,go);m.oncancel=()=>clearInterval(iv);if(!m.open)m.showModal()}
 iv=setInterval(()=>{const m=$('modal');if(!m.open){clearInterval(iv);return}for(const s of m.querySelectorAll('.tm')){const e=G.incub[+s.dataset.i],left=e?e.until-Date.now():0;if(left<=0){draw();break}s.textContent=fmt(left)}},5000)
 draw();tone(500,.08)
}

